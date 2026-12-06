#!/usr/bin/env python3
"""Deepen CSS, JavaScript, Node.js, API (Express/Hapi), MySQL, and MongoDB chapters with production depth."""

import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHAPTERS_DIR = os.path.join(ROOT, "chapters")

DEEP_SECTIONS = {
    "02-modern-css3-responsive-design.md": """## 2.8 CSS Custom Properties for Dynamic Theming and Responsive Architecture

CSS custom properties (`--var`) inherit down the DOM tree and can be updated at runtime by toggling a single `data-theme` attribute on `<html>`, eliminating duplicate stylesheet bundles:

```css
:root {
  --surface-bg: #ffffff;
  --surface-card: #f8fafc;
  --ink-primary: #0f172a;
  --ink-muted: #475569;
  --brand: #0284c7;
}

:root[data-theme="dark"] {
  --surface-bg: #0f172a;
  --surface-card: #1e293b;
  --ink-primary: #f8fafc;
  --ink-muted: #94a3b8;
  --brand: #38bdf8;
}

.layout-shell {
  display: grid;
  grid-template-columns: minmax(220px, 280px) minmax(0, 1fr);
  min-height: 100dvh;
  background: var(--surface-bg);
  color: var(--ink-primary);
}

@media (max-width: 820px) {
  .layout-shell {
    grid-template-columns: 1fr;
  }
}
```

Notice `minmax(0, 1fr)` on the main track: without `0` as the minimum track size, wide `<pre>` code blocks or tables inside CSS Grid expand the column beyond `100vw` and break mobile responsiveness.
""",
    "03-javascript-es6-dom-client-storage.md": """## 3.8 Prototypes, `this` Binding, and Defensive Error Handling

Every JavaScript object links to a prototype chain (`Object.getPrototypeOf(obj)`). ES6 `class` syntax is clean syntactic sugar over prototype delegation. Unlike regular `function` declarations whose `this` value depends on the call site, **arrow functions** (`() => {}`) lexically capture `this` from their surrounding scope—preventing lost-context bugs inside event listeners and timers.

Define domain-specific `Error` subclasses so callers can distinguish validation faults from transient network errors cleanly:

```javascript
export class ValidationError extends Error {
  constructor(message, field) {
    super(message);
    this.name = "ValidationError";
    this.field = field;
  }
}

export function parsePositivePrice(raw) {
  const value = Number(raw);
  if (!Number.isFinite(value) || value <= 0) {
    throw new ValidationError("Price must be a positive number", "price");
  }
  return Math.round(value * 100);
}
```
""",
    "04-asynchronous-js-json-fetch.md": """## 4.7 Structured API Client Wrapper with Interceptors and Error Normalization

Rather than repeating `fetch()`, JSON headers, `response.ok` checks, and timeout logic across dozens of UI components, centralize HTTP transport in a dedicated `apiClient.js` module:

```javascript
export class HttpError extends Error {
  constructor(status, message, details = null) {
    super(message);
    this.name = "HttpError";
    this.status = status;
    this.details = details;
  }
}

export async function apiRequest(path, { method = "GET", body, token, timeoutMs = 8000 } = {}) {
  const headers = { Accept: "application/json" };
  if (body !== undefined) headers["Content-Type"] = "application/json";
  if (token) headers.Authorization = `Bearer ${token}`;

  const res = await fetch(path, {
    method,
    headers,
    body: body !== undefined ? JSON.stringify(body) : undefined,
    signal: AbortSignal.timeout(timeoutMs),
  });

  if (res.status === 204) return null;
  const payload = await res.json().catch(() => ({}));
  if (!res.ok) {
    throw new HttpError(res.status, payload.message || `HTTP ${res.status}`, payload.details);
  }
  return payload;
}
```
""",
    "08-nodejs-runtime-modules-http.md": """## 8.6 Concurrency Scaling: `worker_threads` vs. Cluster Mode

Because Node.js runs JavaScript on a single event-loop thread per process, engineers use two complementary patterns when scaling beyond I/O-bound workloads on multi-core Ubuntu servers:

- **`node:worker_threads`:** Offload CPU-heavy tasks (PDF rendering, image resizing, bcrypt/Argon2 hashing bursts, cryptographic signing) to worker threads sharing the same process so the main HTTP event loop never stalls.
- **Process Clustering (`pm2 start -i max` or `node:cluster`):** Run one independent Node.js worker process per CPU core behind Nginx or the OS load balancer, multiplying request throughput linearly while isolating process crashes.

```javascript
import { Worker, isMainThread, parentPort, workerData } from "node:worker_threads";

if (isMainThread) {
  export function runHeavyHash(input) {
    return new Promise((resolve, reject) => {
      const worker = new Worker(new URL(import.meta.url), { workerData: input });
      worker.on("message", resolve);
      worker.on("error", reject);
    });
  }
} else {
  const result = String(workerData).toUpperCase();
  parentPort.postMessage(result);
}
```
""",
    "09-restful-apis-expressjs-and-hapijs.md": """## 9.6 API Versioning, Idempotency, and OpenAPI Documentation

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
""",
    "10-api-validation-security-cors.md": """## 10.6 Complete Authentication Flow: Register, Hash, Login, and Guard Middleware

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
""",
    "11-relational-databases-mysql-mariadb.md": """## 11.7 Relational Joins, Aggregations, and Connection Pool Tuning

Multi-table reporting relies on `INNER JOIN`, `LEFT JOIN`, `GROUP BY`, and `HAVING`. Use `LEFT JOIN` whenever parent records with zero matching child rows (such as products with zero orders) must still appear in the output:

```sql
SELECT
  p.sku,
  p.name,
  COALESCE(SUM(oi.qty), 0) AS units_sold,
  COALESCE(SUM(oi.qty * p.price_cents), 0) AS revenue_cents
FROM products p
LEFT JOIN order_items oi ON oi.product_id = p.id
GROUP BY p.id, p.sku, p.name
HAVING units_sold >= 0
ORDER BY revenue_cents DESC
LIMIT 25;
```

In production Node.js deployments, size `connectionLimit` conservatively (typically `10–20` per Node worker process) so clustered PM2 workers never exhaust MySQL's `max_connections` limit, and enable `enableKeepAlive: true` to prevent idle TCP timeouts across cloud firewalls.
""",
    "12-nosql-databases-mongodb-mongoose.md": """## 12.6 Multi-Document Transactions, Pagination, and Schema Validation

MongoDB 8/9 supports multi-document ACID transactions across replica sets (including MongoDB Atlas clusters) using `mongoose.startSession()`:

```javascript
export async function transferInventory(fromId, toId, qty) {
  const session = await mongoose.startSession();
  try {
    await session.withTransaction(async () => {
      const src = await Product.findOneAndUpdate(
        { _id: fromId, stock: { $gte: qty } },
        { $inc: { stock: -qty } },
        { new: true, session }
      );
      if (!src) throw new Error("Insufficient source inventory");
      await Product.updateOne({ _id: toId }, { $inc: { stock: qty } }, { session });
    });
  } finally {
    await session.endSession();
  }
}
```

### 12.6.1 Cursor-Based Pagination vs. `skip()`

On collections exceeding tens of thousands of documents, `Product.find().skip(50000).limit(20)` degrades linearly because MongoDB must scan and discard 50,000 index entries. Switch to **cursor-based (keyset) pagination** using an indexed `_id` or `createdAt` cursor (`Product.find({ _id: { $lt: lastSeenId } }).sort({ _id: -1 }).limit(20).lean()`) for constant-time `O(log N)` page loads at any depth.
""",
}


def apply_deepening():
    count = 0
    for fname, extra in DEEP_SECTIONS.items():
        path = os.path.join(CHAPTERS_DIR, fname)
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        first_heading = extra.splitlines()[0].strip()
        if first_heading in content:
            print(f"Skipping {fname} (already deepened)")
            continue
        marker = "\n## Review Questions"
        content = content.replace(marker, "\n" + extra.strip() + "\n" + marker, 1)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        count += 1
    print(f"Deepened {count} core technical chapters (CSS, JS, Node.js, API, MySQL, MongoDB).")


if __name__ == "__main__":
    apply_deepening()
