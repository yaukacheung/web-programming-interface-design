#!/usr/bin/env python3
"""Deepen all 14 canonical book chapters with worked code, edge-case debugging, and production patterns."""

import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHAPTERS_DIR = os.path.join(ROOT, "chapters")

EXPANSIONS = {
    "01-web-architecture-and-semantic-html5.md": """## 1.3 HTTP Caching, Compression, and Content Negotiation

Production web performance depends heavily on avoiding redundant bytes over the wire. Browsers and reverse proxies coordinate caching using HTTP response headers:

- **`Cache-Control: public, max-age=31536000, immutable`:** Ideal for fingerprinted Vite build assets (`app-9f3a2c.js`) whose filenames change on every build.
- **`Cache-Control: no-cache` + `ETag`:** Forces the browser to revalidate with `If-None-Match`; if the resource is unchanged, the server returns `304 Not Modified` with an empty body.
- **Compression (`Content-Encoding`):** Modern servers negotiate `br` (Brotli) or `gzip` based on the client's `Accept-Encoding` header, reducing HTML, CSS, and JSON payloads by 65–80%.

### 1.3.1 Inspecting Live HTTP Transactions with `curl`

Before debugging a frontend bug, verify the raw HTTP contract directly from the terminal:

```bash
curl -i -H "Accept: application/json" http://localhost:4000/api/v1/products
```

Inspect the status line, `Content-Type`, `Cache-Control`, and `ETag` headers to isolate server misconfigurations from browser rendering issues.

## 1.4 Accessible Tables, Media, and Form Validation

Beyond landmarks, semantic HTML5 provides native form constraints (`required`, `minlength`, `pattern`, `type="email"`, `type="number"`) and accessible data tables (`<caption>`, `<thead>`, `<th scope="col">`). Always supply descriptive `alt` text on informative images and `alt=""` on purely decorative graphics so screen readers skip noise.

```html
<table>
  <caption>Weekly API Latency Benchmarks</caption>
  <thead>
    <tr>
      <th scope="col">Endpoint</th>
      <th scope="col">p50 Latency</th>
      <th scope="col">p95 Latency</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>GET /api/v1/products</td>
      <td>12 ms</td>
      <td>28 ms</td>
    </tr>
  </tbody>
</table>
```
""",
    "02-modern-css3-responsive-design.md": """## 2.4 Modern CSS Architecture: Cascade Layers, Subgrid, and Fluid Typography

Large stylesheets often suffer from specificity wars where overrides escalate to `!important`. CSS **Cascade Layers (`@layer`)** establish explicit priority tiers regardless of selector specificity inside lower layers:

```css
@layer reset, tokens, layout, components, utilities;

@layer reset {
  *, *::before, *::after { box-sizing: border-box; }
}

@layer utilities {
  .sr-only {
    position: absolute;
    width: 1px;
    height: 1px;
    overflow: hidden;
    clip-path: inset(50%);
  }
}
```

### 2.4.1 Fluid Typography with `clamp()` and Logical Properties

Instead of jumping font sizes abruptly across three breakpoints, `clamp(min, preferred, max)` scales typography smoothly with viewport width while respecting user browser zoom:

```css
h1 {
  font-size: clamp(1.75rem, 2.5vw + 1rem, 3rem);
  margin-block-end: 1rem;
  padding-inline: 0.5rem;
}
```

Using CSS logical properties (`margin-block`, `padding-inline`, `inset-inline-start`) also ensures layouts mirror gracefully for right-to-left (RTL) languages.

## 2.5 Debugging Layout Overflow and Contrast

When an interface exhibits unexpected horizontal scrollbars on mobile viewports, inspect computed box widths in DevTools and check for fixed-width `px` containers, long unbroken `<code>` strings (`overflow-wrap: anywhere`), or missing `min-width: 0` on Grid/Flex children. Validate theme pairs (light and dark modes) with the DevTools contrast ratio inspector to guarantee WCAG 2.2 AA compliance across every interactive state (`:hover`, `:focus-visible`, `:disabled`).
""",
    "03-javascript-es6-dom-client-storage.md": """## 3.4 Closures, Lexical Scope, and Module Encapsulation

JavaScript functions retain lexical access to variables declared in their enclosing scope even after the outer function returns. Closures power private state factories, debounced search handlers, and memoization caches without polluting the global `window` namespace:

```javascript
export function createDebounce(fn, delayMs = 250) {
  let timerId = null;
  return (...args) => {
    clearTimeout(timerId);
    timerId = setTimeout(() => fn(...args), delayMs);
  };
}
```

### 3.4.1 ES Modules in the Browser

Loading scripts with `<script type="module" src="./app.js"></script>` enables strict mode automatically, defers execution until HTML parsing completes, and isolates top-level variables to the module scope instead of leaking globals onto `window`.

## 3.5 Structured Storage Helpers and Quota Resilience

Wrapping `localStorage` in a typed helper module centralizes JSON parsing, schema versioning, and fallback recovery when users browse in restricted privacy modes or exceed origin storage quotas:

```javascript
const STORAGE_KEY = "wpid:tasks:v1";

export function loadTasks() {
  try {
    const raw = window.localStorage.getItem(STORAGE_KEY);
    if (!raw) return [];
    const parsed = JSON.parse(raw);
    return Array.isArray(parsed) ? parsed : [];
  } catch {
    return [];
  }
}

export function saveTasks(tasks) {
  try {
    window.localStorage.setItem(STORAGE_KEY, JSON.stringify(tasks));
    return true;
  } catch {
    return false;
  }
}
```
""",
    "04-asynchronous-js-json-fetch.md": """## 4.4 Retry Strategies, Timeouts, and `AbortSignal.timeout()`

Real-world networks experience transient packet loss and upstream timeouts. Modern browsers and Node.js 26 LTS support `AbortSignal.timeout(ms)` natively, allowing clean per-request deadlines combined with exponential backoff for idempotent `GET` requests:

```javascript
export async function fetchJsonWithRetry(url, { retries = 2, timeoutMs = 4000 } = {}) {
  let attempt = 0;
  while (true) {
    try {
      const res = await fetch(url, {
        headers: { Accept: "application/json" },
        signal: AbortSignal.timeout(timeoutMs),
      });
      if (!res.ok) {
        const err = new Error(`HTTP ${res.status}`);
        err.status = res.status;
        throw err;
      }
      return await res.json();
    } catch (err) {
      const retryable = !err.status || err.status >= 500;
      if (!retryable || attempt >= retries) throw err;
      attempt += 1;
      await new Promise((r) => setTimeout(r, 250 * 2 ** attempt));
    }
  }
}
```

## 4.5 Debugging CORS Preflight Failures

When browser DevTools logs a CORS error, open the **Network** tab and inspect both the `OPTIONS` preflight request and the server response headers:

| Symptom | Root Cause | Fix |
|---|---|---|
| Preflight `OPTIONS` returns `404` or `405` | Server lacks CORS handler for `OPTIONS` | Enable Express `cors()` or Hapi `routes.cors` |
| `Credentials mode is 'include'` error | Wildcard `*` origin combined with cookies/auth | Return explicit `Access-Control-Allow-Origin: https://app.example.com` + `Access-Control-Allow-Credentials: true` |
| Missing custom header (`X-Request-Id`) | Header not listed in `Access-Control-Allow-Headers` | Add custom header to server CORS `additionalHeaders` / `allowedHeaders` |
""",
    "05-react-fundamentals-vite-components.md": """## 5.3 Composition Patterns: `children`, Slots, and Derived State

Rather than building monolithic components with twenty boolean props, compose interfaces with `children` and named JSX slot props (`header`, `footer`, `emptyState`). Equally important, compute derived values (filtered lists, totals, formatted counts) directly during render instead of duplicating them in separate state variables:

```jsx
export function Panel({ title, actions, children }) {
  return (
    <section className="panel">
      <header className="panel-header">
        <h2>{title}</h2>
        <div>{actions}</div>
      </header>
      <div className="panel-body">{children}</div>
    </section>
  );
}
```

### 5.3.1 Pure Rendering and Strict Mode Verification

During development, `<StrictMode>` intentionally invokes component functions and effects twice to surface impure side effects (such as mutating props, pushing into outer arrays during render, or forgetting effect cleanups). Fixing Strict Mode warnings early prevents subtle concurrency bugs under React 19 transitions.

## 5.4 React 19 `ref` as a Prop and Document Metadata

In React 19, functional components accept `ref` directly as a standard prop without `React.forwardRef`, and can render `<title>` and `<meta>` tags directly inside page components—React automatically hoists them into `<head>`:

```jsx
export function SearchInput({ label, ref, ...props }) {
  return (
    <label>
      <span>{label}</span>
      <input ref={ref} {...props} />
    </label>
  );
}
```
""",
    "06-react-hooks-routing-styling.md": """## 6.4 Data Fetching Patterns and Race-Condition Prevention

A classic React bug occurs when a user types `"react"` then `"hapi"` quickly, and the slower `"react"` response resolves *after* `"hapi"`, overwriting the screen with stale results. Always tie `useEffect` fetches to an `AbortController` and handle loading, error, and empty states explicitly:

```jsx
import { useEffect, useState } from "react";

export function ProductList({ category }) {
  const [items, setItems] = useState([]);
  const [status, setStatus] = useState("loading");
  const [error, setError] = useState("");

  useEffect(() => {
    const controller = new AbortController();
    setStatus("loading");
    setError("");

    fetch(`/api/v1/products?category=${encodeURIComponent(category)}`, {
      signal: controller.signal,
    })
      .then((res) => {
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        return res.json();
      })
      .then((body) => {
        setItems(body.data);
        setStatus("ready");
      })
      .catch((err) => {
        if (err.name !== "AbortError") {
          setError(err.message);
          setStatus("error");
        }
      });

    return () => controller.abort();
  }, [category]);

  if (status === "loading") return <p role="status">Loading catalog...</p>;
  if (status === "error") return <p role="alert">Error: {error}</p>;
  return (
    <ul>
      {items.map((p) => (
        <li key={p.id}>{p.name} — ${(p.priceCents / 100).toFixed(2)}</li>
      ))}
    </ul>
  );
}
```

## 6.5 Optimistic Updates with `useOptimistic`

For high-responsiveness interactions such as toggling a bookmark or adding a comment, React 19's `useOptimistic` displays the expected next state immediately while the `POST`/`PATCH` Action completes in the background, automatically rolling back if the server rejects the request.
""",
    "07-advanced-react-ux-accessibility.md": """## 7.4 Error Boundaries and Code Splitting with `React.lazy`

Runtime rendering errors in a single widget (such as a chart or third-party embed) should never blank the entire application. Wrap route subtrees in an **Error Boundary** paired with `<Suspense>` and `React.lazy()` so heavy routes download only when navigated to:

```jsx
import { lazy, Suspense } from "react";

const AnalyticsDashboard = lazy(() => import("./pages/AnalyticsDashboard"));

export function AppRoutes() {
  return (
    <Suspense fallback={<p role="status">Loading view...</p>}>
      <AnalyticsDashboard />
    </Suspense>
  );
}
```

## 7.5 Accessibility Audit Workflow

Before shipping any interface milestone, run a four-step accessibility pass:

1. **Keyboard-Only Traversal:** Unplug the mouse and navigate every link, form control, tab panel, and modal using `Tab`, `Shift+Tab`, `Enter`, `Space`, and `Escape`.
2. **Heading Hierarchy:** Verify a single `<h1>` per view followed by sequential `<h2>` and `<h3>` headings with no skipped levels.
3. **Color & Zoom:** Confirm readability at 200% browser zoom and check all text/control contrasts against WCAG 2.2 AA thresholds.
4. **Automated Baseline:** Run Lighthouse Accessibility and `axe` DevTools, recognizing that automated tools catch ~35–45% of issues and must be paired with manual keyboard testing.
""",
    "08-nodejs-runtime-modules-http.md": """## 8.3 Streams, Backpressure, and Graceful Shutdown

Reading a 500 MB log or CSV export into memory with `readFile()` spikes heap usage and can crash a containerized API process. Node.js **Streams** (`node:stream/promises` `pipeline`) process chunks incrementally while automatically propagating backpressure between fast readers and slower network sockets:

```javascript
import { createReadStream } from "node:fs";
import { createGzip } from "node:zlib";
import { pipeline } from "node:stream/promises";

export async function streamCompressedFile(filePath, res) {
  res.writeHead(200, {
    "Content-Type": "text/csv",
    "Content-Encoding": "gzip",
  });
  await pipeline(createReadStream(filePath), createGzip(), res);
}
```

### 8.3.1 Handling `SIGINT` and `SIGTERM` Cleanly

In production (PM2, systemd, Docker), servers receive `SIGTERM` during rolling restarts. Register signal handlers that stop accepting new connections, finish in-flight requests, and close database pools cleanly:

```javascript
async function shutdown(signal, server, closeDb) {
  console.log(`Received ${signal}; draining active connections...`);
  server.close(async () => {
    await closeDb();
    process.exit(0);
  });
}
```
""",
    "09-restful-apis-expressjs-and-hapijs.md": """## 9.5 Modular Route Organization, Pagination, and Filtering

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
""",
    "10-api-validation-security-cors.md": """## 10.4 Structured Error Envelopes and Rate Limiting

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
""",
    "11-relational-databases-mysql-mariadb.md": """## 11.4 Analyzing Query Plans with `EXPLAIN` and Avoiding N+1 Queries

Slow relational endpoints almost always trace back to missing indexes or **N+1 query loops** (running one query to fetch 50 orders, followed by 50 separate queries inside a `for` loop to load each order's line items). Replace N+1 loops with a single `JOIN` or `WHERE order_id IN (...)` query, and verify index usage with `EXPLAIN`:

```sql
EXPLAIN SELECT o.id, o.total_cents, u.email
FROM orders o
INNER JOIN users u ON u.id = o.user_id
WHERE o.user_id = 42
ORDER BY o.created_at DESC
LIMIT 20;
```

Confirm the `type` column reports `ref` or `range` (never `ALL` full table scan on large tables) and `key` matches your composite index `idx_orders_user_created`.

## 11.5 Schema Migrations and Operational Safety

Never modify production MySQL/MariaDB tables by running ad-hoc `ALTER TABLE` statements manually. Track every schema change in versioned SQL migration files (`001_init_users.sql`, `002_add_orders_index.sql`), test rollbacks in staging, and configure separate least-privilege database users (`app_rw` for API queries without `DROP`/`GRANT` privileges; `migrator` solely for schema deployments).
""",
    "12-nosql-databases-mongodb-mongoose.md": """## 12.3 Aggregation Pipelines for Real-Time Analytics

When an API needs summary metrics—such as average price and inventory count per product category—execute a MongoDB Aggregation Pipeline inside the database engine rather than streaming thousands of documents into Node.js memory:

```javascript
export async function getCategorySummary() {
  return Product.aggregate([
    { $match: { priceCents: { $gt: 0 } } },
    {
      $group: {
        _id: "$category",
        productCount: { $sum: 1 },
        avgPriceCents: { $avg: "$priceCents" },
      },
    },
    { $sort: { productCount: -1 } },
  ]);
}
```

## 12.4 Connection Lifecycle, Timeouts, and Atlas vs. Self-Managed Hosting

Always configure explicit `serverSelectionTimeoutMS` and `maxPoolSize` options in `mongoose.connect(uri, options)` so failed database connections surface rapidly during startup rather than hanging requests for 30+ seconds. Whether hosting on managed **MongoDB Atlas** (with IP allowlists and SCRAM-SHA-256 credentials) or self-managed **MongoDB 8.0/9.0 on Ubuntu LTS**, enable authentication (`security.authorization: enabled` in `/etc/mongod.conf`) and restrict `net.bindIp` to loopback (`127.0.0.1`) unless peered over a private VPC.
""",
    "13-fullstack-integration-testing-typescript.md": """## 13.3 React Component Testing with Vitest and React Testing Library

Testing implementation details (internal state names or CSS classes) makes tests brittle during refactors. Instead, query elements the same way users and screen readers do (`getByRole`, `getByLabelText`, `findByText`) and mock network boundaries cleanly:

```tsx
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, it, expect, vi } from "vitest";
import { FeedbackForm } from "./FeedbackForm";

describe("FeedbackForm", () => {
  it("validates short input before posting", async () => {
    const user = userEvent.setup();
    const fetchSpy = vi.spyOn(globalThis, "fetch");

    render(<FeedbackForm />);
    await user.type(screen.getByLabelText(/feedback/i), "hi");
    await user.click(screen.getByRole("button", { name: /submit/i }));

    expect(await screen.findByRole("status")).toHaveTextContent(/at least 5 characters/i);
    expect(fetchSpy).not.toHaveBeenCalled();
  });
});
```

## 13.4 Continuous Integration (CI) Quality Gate

Automate a four-stage CI pipeline (for example, GitHub Actions) on every push and pull request:

1. **Static Analysis:** `npm run lint` and `npx tsc --noEmit` across both `client/` and `server/`.
2. **Backend Tests:** `node --test` executing Hapi `server.inject()` / Express Supertest suites against an ephemeral test database.
3. **Frontend Tests & Build:** `npx vitest run` followed by `npm run build` to verify Vite bundle generation with zero unresolved imports.
4. **Dependency Audit:** `npm audit --audit-level=high --omit=dev`.
""",
    "14-production-hosting-lemp-nginx-cloud.md": """## 14.4 Hybrid LEMP + Node.js Troubleshooting and Observability

When deploying a unified Nginx reverse proxy serving a React SPA, a PM2-managed Node.js API, and optional PHP-FPM endpoints on the same Ubuntu LTS host, diagnose production faults systematically:

| HTTP Symptom | Most Likely Cause | Diagnostic Command |
|---|---|---|
| `502 Bad Gateway` on `/api/` | Express/Hapi crashed or listening on wrong port | `pm2 status && pm2 logs api-server --lines 40` |
| `502 Bad Gateway` on `*.php` | PHP-FPM service stopped or mismatched socket version | `ls -la /run/php/ && sudo systemctl status php*-fpm` |
| `404 Not Found` on React route refresh | Missing SPA fallback in `location /` | Verify `try_files $uri $uri/ /index.html;` + `sudo nginx -t` |
| `403 Forbidden` on static assets | Incorrect `/srv/www` directory permissions | `namei -l /srv/www/example.com/client/dist/index.html` |
| TLS certificate expiry warning | Certbot systemd timer inactive or port 80 blocked | `sudo certbot renew --dry-run && sudo ufw status` |

### 14.4.1 Zero-Downtime Deployments and Automated Backups

Automate releases with a repeatable deployment script (`git pull`, `npm ci`, `npm run build`, `pm2 reload api-server`) and schedule nightly cron jobs that compress `mysqldump` or `mongodump` archives to encrypted off-host object storage (such as AWS S3) while verifying restore drills periodically.
""",
}


def expand_all():
    updated = 0
    for fname, extra in EXPANSIONS.items():
        path = os.path.join(CHAPTERS_DIR, fname)
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()

        # Idempotent check: skip if already expanded
        first_heading = extra.splitlines()[0].strip()
        if first_heading in content:
            print(f"Skipping {fname} (already expanded)")
            continue

        marker = "\n## Review Questions"
        if marker not in content:
            raise RuntimeError(f"Missing Review Questions marker in {fname}")

        new_content = content.replace(marker, "\n" + extra.strip() + "\n" + marker, 1)
        with open(path, "w", encoding="utf-8") as f:
            f.write(new_content)
        updated += 1
    print(f"Expanded {updated} chapters with deeper architecture, code, and production sections.")


if __name__ == "__main__":
    expand_all()
