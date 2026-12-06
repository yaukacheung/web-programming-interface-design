# Chapter 9: RESTful API Architecture with Express.js 5 and Hapi.js 21

## Learning Objectives

- Design clean, resource-oriented RESTful APIs using plural noun URIs, standard HTTP verbs, and accurate status codes.
- Build modular API servers with **Express.js 5**, taking advantage of automatic async error forwarding and named wildcard path matching.
- Build configuration-centric API servers with **Hapi.js (`@hapi/hapi` 21.4+)** using the `h` response toolkit and deterministic request lifecycles.
- Compare architectural trade-offs between Express.js 5 and Hapi.js 21 to choose the right framework for a team or service.

## 9.1 RESTful Architectural Constraints and URI Design

Representational State Transfer (REST) structures web services around stateless client-server interactions over HTTP. Unlike RPC-style SOAP envelopes, REST treats data entities as **resources** addressed by plural nouns and manipulated with standard HTTP verbs:

| Method | URI | Semantics | Success Code |
|---|---|---|---|
| `GET` | `/api/v1/products` | Retrieve paginated collection | `200 OK` |
| `GET` | `/api/v1/products/:id` | Retrieve single resource | `200 OK` |
| `POST` | `/api/v1/products` | Create new resource | `201 Created` |
| `PUT` / `PATCH` | `/api/v1/products/:id` | Replace or partially update resource | `200 OK` |
| `DELETE` | `/api/v1/products/:id` | Delete resource | `204 No Content` |

![Figure 9.1: REST API Architecture: Express.js 5 vs. Hapi.js 21](../diagrams/charts/fig-09-01-express-vs-hapi-request-lifecycle.svg)

*Figure 9.1: REST API Architecture: Express.js 5 vs. Hapi.js 21*

## 9.2 Building REST APIs with Express.js 5

**Express.js 5** modernizes the most widely deployed Node.js web framework while keeping its minimalist middleware pipeline. Key Express 5 upgrades include:

1. **Native Async Error Forwarding:** Rejected Promises inside `async (req, res)` handlers automatically forward to Express error middleware without manual `try/catch(next)` wrappers.
2. **Hardened Path Matching (`path-to-regexp` v8):** Sub-expression regular expressions in route strings were removed to prevent ReDoS vulnerabilities; wildcards must be named (`/*splat` or `/{*splat}`), and optional segments use braces (`/:file{.:ext}`).
3. **Removed Deprecated Signatures:** Use `res.sendStatus(404)` instead of `res.send(404)`, and pass explicit status codes via `res.status(201).json(data)`.

```javascript
import express from "express";

const app = express();
app.use(express.json());

const products = [{ id: 1, name: "Mechanical Keyboard", priceCents: 12900 }];

app.get("/api/v1/products", async (_req, res) => {
  res.json({ data: products });
});

app.get("/api/v1/products/:id", async (req, res) => {
  const item = products.find((p) => p.id === Number(req.params.id));
  if (!item) return res.status(404).json({ error: "Product not found" });
  res.json({ data: item });
});

app.post("/api/v1/products", async (req, res) => {
  const next = { id: products.length + 1, ...req.body };
  products.push(next);
  res.status(201).json({ data: next });
});

app.use((err, _req, res, _next) => {
  console.error(err);
  res.status(500).json({ error: "Internal Server Error" });
});

app.listen(4000, () => console.log("Express 5 API listening on :4000"));
```

## 9.3 Building REST APIs with Hapi.js 21 (`@hapi/hapi`)

**Hapi.js (`@hapi/hapi` 21.4+)** takes a **configuration-over-code** philosophy originally engineered for large enterprise teams. Rather than ordering global middleware chains, Hapi defines a deterministic request lifecycle (`onRequest`, routing, authentication, Joi validation, pre-handlers, route handler, `onPreResponse`) and provides built-in `server.inject()` testing without opening a TCP port.

```javascript
import Hapi from "@hapi/hapi";

const products = [{ id: 1, name: "Mechanical Keyboard", priceCents: 12900 }];

export async function createServer() {
  const server = Hapi.server({
    port: Number(process.env.PORT || 4000),
    host: "127.0.0.1",
    routes: { cors: { origin: ["http://localhost:5173"] } },
  });

  server.route([
    {
      method: "GET",
      path: "/api/v1/products",
      handler: () => ({ data: products }),
    },
    {
      method: "GET",
      path: "/api/v1/products/{id}",
      handler: (request, h) => {
        const item = products.find((p) => p.id === Number(request.params.id));
        if (!item) return h.response({ error: "Product not found" }).code(404);
        return { data: item };
      },
    },
    {
      method: "POST",
      path: "/api/v1/products",
      handler: (request, h) => {
        const next = { id: products.length + 1, ...request.payload };
        products.push(next);
        return h.response({ data: next }).code(201);
      },
    },
  ]);

  return server;
}
```

## 9.4 Express.js 5 vs. Hapi.js 21 Architectural Comparison

| Dimension | Express.js 5 | Hapi.js 21 (`@hapi/hapi`) |
|---|---|---|
| Architecture | Unopinionated middleware stack (`app.use`) | Configuration-driven request lifecycle & plugins |
| Input Validation | External middleware (Joi, Zod) | First-class route `options.validate` with Joi |
| Error Handling | 4-argument `(err, req, res, next)` middleware | Native `@hapi/boom` HTTP error objects |
| Testing | External Supertest + test runner | Built-in `server.inject()` in-memory dispatch |
| Best Fit | Lightweight APIs, huge middleware ecosystem | Enterprise APIs requiring strict route contracts |

## 9.5 Modular Route Organization, Pagination, and Filtering

Real APIs quickly outgrow a single `server.js` file. Both Express 5 (`express.Router()`) and Hapi 21 (`server.register(plugin)` and exported route arrays) organize endpoints by domain resource (`routes/products.js`, `routes/users.js`) and enforce consistent pagination query parameters (`?page=1&limit=20&category=hardware`):

```javascript
// Shared pagination helper for Express 5 or Hapi 21
export function parsePagination(query) {
  const page = Math.max(1, Number(query.page) || 1);
  const limit = Math.min(100, Math.max(1, Number(query.limit) || 20));
  return { page, limit, offset: (page - 1) * limit };
}
```

### 9.5.1 Hapi.js Plugin Architecture for Database & Route Encapsulation

Hapi's plugin system isolates database initialization, lifecycle hooks, and routes into testable units that integrate with graceful shutdown:

```javascript
export const dbPlugin = {
  name: "app-database",
  version: "1.0.0",
  register: async (server, options) => {
    await connectDatabase(options.uri);
    server.ext("onPostStop", async () => {
      await disconnectDatabase();
    });
  },
};
```

### 9.5.2 Express.js 5 Router Mounting and 404 Catch-All

In Express 5, mount domain routers under versioned prefixes and finish with a named wildcard 404 handler (`/{*splat}`) followed by the 4-argument error handler:

```javascript
app.use("/api/v1/products", productRouter);
app.use("/api/v1/users", userRouter);

app.all("/{*splat}", (_req, res) => {
  res.status(404).json({ error: "Route not found" });
});
```

## 9.6 API Versioning, Idempotency, and OpenAPI Documentation

Production REST APIs evolve while mobile clients and partner integrations continue calling older endpoints. Three practices prevent breaking changes:

1. **URI Versioning (`/api/v1/...`):** Keep breaking payload changes isolated to `/api/v2/` while maintaining `/api/v1/` until clients migrate.
2. **HTTP Idempotency:** `GET`, `PUT`, and `DELETE` must be idempotent—repeating the exact same request produces the same server state. For non-idempotent `POST /api/v1/orders` requests, accept an `Idempotency-Key` header so network retries never charge a customer twice.
3. **Machine-Readable Contracts (OpenAPI 3.1):** Generate interactive Swagger/OpenAPI specifications directly from route schemas (`hapi-swagger` in Hapi 21 or OpenAPI middleware in Express 5) so frontend and QA teams always test against live, accurate contracts.

```javascript
// Express 5 idempotent order guard (simplified in-memory illustration)
const processedKeys = new Map();

export function idempotencyMiddleware(req, res, next) {
  const key = req.get("Idempotency-Key");
  if (!key) return next();
  if (processedKeys.has(key)) {
    return res.status(200).json(processedKeys.get(key));
  }
  const origJson = res.json.bind(res);
  res.json = (body) => {
    processedKeys.set(key, body);
    return origJson(body);
  };
  next();
}
```

![Figure 9.2: API Versioning, Idempotency Keys & Modular Routing](../diagrams/charts/fig-09-02-rest-versioning-idempotency-plugin-architecture.svg)

*Figure 9.2: API Versioning, Idempotency Keys & Modular Routing*

Figure 9.2 illustrates how production REST APIs stay maintainable as endpoints multiply. Versioned prefixes (`/api/v1`) decouple breaking schema updates from existing clients, `Idempotency-Key` middleware ensures retried `POST` requests never create duplicate orders, and domain-isolated Express 5 routers or Hapi 21 plugins keep database lifecycle hooks and route handlers cleanly testable.

## Review Questions

1. Why should RESTful URIs use plural nouns (`/api/v1/orders`) instead of action verbs (`/getAllOrders`)?
2. How does Express.js 5 simplify error handling in `async` route handlers compared to Express 4?
3. Why did Express 5 replace unnamed `/*` wildcards and inline route regexes with named splats (`/*splat`)?
4. Explain the role of the `h` response toolkit in a Hapi.js route handler.
5. Under what team and project conditions would you select Hapi.js 21 over Express.js 5, and vice versa?
