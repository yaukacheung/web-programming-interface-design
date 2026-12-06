# Chapter 10: API Validation, Authentication, Security Hardening, and CORS

## Learning Objectives

- Enforce strict schema validation on route parameters, query strings, and JSON payloads using **Joi** in both Hapi.js and Express.js.
- Return consistent, non-leaking HTTP error responses using `@hapi/boom` and centralized Express error middleware.
- Configure production-safe CORS origin allowlists, security headers (Helmet), and request rate limiting.
- Implement credential hashing with Argon2id/bcrypt and stateless JWT authentication with role-based access control (RBAC).

## 10.1 Schema Validation with Joi

Never trust client-supplied JSON, URL parameters, or query strings—even when the frontend performs form validation. **Joi** defines declarative schemas that coerce, trim, strip unknown properties, and reject malformed input with HTTP `400 Bad Request` before controller or database code ever runs.

### 10.1.1 Native Joi Validation in Hapi.js 21

```javascript
import Joi from "joi";
import Boom from "@hapi/boom";

const createProductSchema = Joi.object({
  sku: Joi.string().alphanum().min(4).max(24).required(),
  name: Joi.string().trim().min(2).max(160).required(),
  priceCents: Joi.number().integer().min(1).required(),
});

export const createProductRoute = {
  method: "POST",
  path: "/api/v1/products",
  options: {
    validate: {
      payload: createProductSchema,
      options: { stripUnknown: true, abortEarly: false },
      failAction: (_request, _h, err) => {
        throw Boom.badRequest(err.message);
      },
    },
  },
  handler: async (request, h) => {
    const record = await saveProduct(request.payload);
    return h.response({ data: record }).code(201);
  },
};
```

### 10.1.2 Reusable Joi Middleware in Express.js 5

```javascript
export function validateBody(schema) {
  return (req, res, next) => {
    const { error, value } = schema.validate(req.body, {
      stripUnknown: true,
      abortEarly: false,
    });
    if (error) {
      return res.status(400).json({
        error: "Validation Error",
        details: error.details.map((d) => d.message),
      });
    }
    req.body = value;
    next();
  };
}
```

![Figure 10.1: API Validation, Authentication, and Defense-in-Depth](../diagrams/charts/fig-10-01-api-security-validation-pipeline.svg)

*Figure 10.1: API Validation, Authentication, and Defense-in-Depth*

## 10.2 Authentication, Credential Hashing, and Authorization

1. **Password Storage:** Never store plaintext or fast-hashed (MD5/SHA-256) passwords. Hash credentials with **Argon2id** or **bcrypt** (cost factor `>= 12`), which apply unique random salts and memory/CPU work factors.
2. **JWT Authentication:** Issue short-lived signed JSON Web Tokens (`exp: "15m"`) verified via middleware or Hapi auth strategies (`@hapi/jwt`). For browser SPAs, prefer `HttpOnly; Secure; SameSite=Lax` cookies over `localStorage`.
3. **Object-Level Authorization (Preventing BOLA/IDOR):** Authenticating a user only proves identity. Every route operating on a specific resource (`/api/v1/orders/:id`) must verify that the authenticated `userId` owns the record or holds an `admin` role.

## 10.3 CORS Allowlists, Headers, and Error Masking

Production APIs must replace wildcard CORS (`origin: "*"`) with an explicit allowlist drawn from environment configuration (`process.env.ALLOWED_ORIGINS.split(",")`). Combine CORS with **Helmet** security headers (in Express) or Hapi's `routes.security: true`, apply rate limiting on authentication endpoints, and log full error stacks server-side while returning generic `500 Internal Server Error` payloads to clients.

## 10.4 Structured Error Envelopes and Rate Limiting

Consistent error responses simplify frontend error handling and prevent information disclosure. Standardize every `4xx`/`5xx` payload into a predictable JSON shape (`statusCode`, `error`, `message`, `requestId`):

```json
{
  "statusCode": 400,
  "error": "Bad Request",
  "message": "priceCents must be greater than or equal to 1",
  "requestId": "req_9a82f1c4"
}
```

### 10.4.1 Protecting Authentication Endpoints Against Brute Force

Apply stricter sliding-window rate limits on `/api/v1/auth/login` and `/api/v1/auth/register` (for example, 10 attempts per 15 minutes per IP/account) alongside general API throttling. Return `429 Too Many Requests` with a `Retry-After` header so well-behaved clients back off automatically.

## 10.5 Security Headers and Dependency Hygiene

Enforce baseline HTTP response hardening (`Strict-Transport-Security`, `X-Content-Type-Options: nosniff`, `Content-Security-Policy`, `Referrer-Policy`) via `helmet()` in Express 5 or `routes: { security: true }` in Hapi 21, and run `npm audit --omit=dev` in CI to catch vulnerable transitive dependencies before deployment.

## 10.6 Complete Authentication Flow: Register, Hash, Login, and Guard Middleware

Combining Joi validation, Argon2id/bcrypt password hashing, and signed JWT verification creates a complete, defense-in-depth authentication lifecycle:

```javascript
import bcrypt from "bcrypt";
import jwt from "jsonwebtoken";

const SALT_ROUNDS = 12;

export async function registerUser({ email, password }) {
  const passwordHash = await bcrypt.hash(password, SALT_ROUNDS);
  return saveUserRecord({ email: email.toLowerCase(), passwordHash, role: "user" });
}

export async function authenticateUser({ email, password }) {
  const user = await findUserByEmail(email.toLowerCase());
  if (!user) return null;
  const valid = await bcrypt.compare(password, user.passwordHash);
  if (!valid) return null;
  return jwt.sign({ sub: user.id, role: user.role }, process.env.JWT_SECRET, {
    expiresIn: "15m",
    algorithm: "HS256",
  });
}

export function requireRole(allowedRoles) {
  return (req, res, next) => {
    const auth = req.get("Authorization") || "";
    const token = auth.startsWith("Bearer ") ? auth.slice(7) : "";
    if (!token) return res.status(401).json({ error: "Missing bearer token" });
    try {
      const claims = jwt.verify(token, process.env.JWT_SECRET, { algorithms: ["HS256"] });
      if (!allowedRoles.includes(claims.role)) {
        return res.status(403).json({ error: "Insufficient permissions" });
      }
      req.user = claims;
      next();
    } catch {
      return res.status(401).json({ error: "Invalid or expired token" });
    }
  };
}
```

Always return the exact same `401 Invalid email or password` message whether the email is unknown or the password is wrong so attackers cannot enumerate registered accounts.

![Figure 10.2: Authentication, Salted Hashing, JWT & RBAC Lifecycle](../diagrams/charts/fig-10-02-jwt-bcrypt-rbac-auth-lifecycle.svg)

*Figure 10.2: Authentication, Salted Hashing, JWT & RBAC Lifecycle*

Figure 10.2 traces the complete authentication and authorization lifecycle. During registration, Joi validates input before `bcrypt`/Argon2id generates a salted digest. At login, rate limiting protects against brute-force attacks and a uniform `401` prevents account enumeration before issuing a short-lived signed JWT. On every protected route, middleware verifies both the token signature and record ownership (`record.userId === claims.sub`) to block Broken Object Level Authorization (BOLA/IDOR).

## Review Questions

1. Why is server-side Joi validation mandatory even when a React frontend validates all form fields?
2. What does `stripUnknown: true` protect against in REST API `POST` and `PATCH` endpoints?
3. Why are Argon2id and bcrypt preferred over SHA-256 for storing user passwords?
4. What is Broken Object Level Authorization (BOLA/IDOR), and how do API handlers prevent it?
5. Why do browsers reject a CORS response that combines `Access-Control-Allow-Origin: *` with `credentials: true`?
