#!/usr/bin/env python3
"""Integrate comprehensive W3Schools CSS, JavaScript, and Node.js topics into canonical chapters."""

import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHAPTERS_DIR = os.path.join(ROOT, "chapters")

ADDITIONS = {
    "02-modern-css3-responsive-design.md": """## 2.6 Selectors, Combinators, Pseudo-Classes, and CSS Nesting

Mastering CSS selectors eliminates redundant utility classes and keeps HTML clean. Modern CSS supports six core selector families:

| Selector Type | Example | Matches |
|---|---|---|
| Attribute | `input[type="email"]`, `[data-status^="err"]` | Elements by attribute value or prefix |
| Combinators | `nav > a`, `h2 + p`, `h2 ~ p` | Direct child, adjacent sibling, general sibling |
| Structural Pseudo-Class | `li:nth-child(2n)`, `tr:last-child` | Elements by tree position |
| State Pseudo-Class | `button:hover`, `input:focus-visible`, `:disabled` | Interactive user states |
| Relational `:has()` | `.card:has(.badge-sale)` | Parent container matching a descendant condition |
| Pseudo-Elements | `.quote::before`, `p::first-line` | Virtual sub-elements for decorative styling |

Native **CSS Nesting** also allows grouping child and state rules inside their parent selector without a Sass preprocessor:

```css
.card {
  background: var(--color-surface);
  border-radius: var(--radius-md);
  &:hover {
    border-color: var(--color-accent);
  }
  &:has(.badge-alert) {
    border-left: 4px solid #fb7185;
  }
}
```

## 2.7 Positioning, Gradients, Transforms, and Keyframe Animations

CSS positioning controls how elements participate in or break out of normal document flow:

- **`relative`:** Offsets an element relative to itself while establishing a positioning anchor for `absolute` children.
- **`absolute`:** Removes an element from normal flow and anchors it to the nearest positioned ancestor (useful for badges and tooltips).
- **`fixed` & `sticky`:** Pins headers, navigation bars, or table headings relative to the viewport or scrolling container (`z-index` governs stacking order within a stacking context).

Combine `linear-gradient()`, hardware-accelerated `transform` (`translateY`, `scale`, `rotate`), `transition`, and `@keyframes` for smooth micro-interactions—always respecting `@media (prefers-reduced-motion: reduce)`:

```css
.hero-banner {
  background: linear-gradient(135deg, #0f172a 0%, #1e3a5f 60%, #0e7490 100%);
}

.action-btn {
  transition: transform 180ms ease, box-shadow 180ms ease;
}

.action-btn:hover {
  transform: translateY(-2px);
}

@keyframes pulseGlow {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.65; }
}

@media (prefers-reduced-motion: no-preference) {
  .status-dot { animation: pulseGlow 2s infinite; }
}
```
""",
    "03-javascript-es6-dom-client-storage.md": """## 3.6 ES2025+ Collections, Classes, and Utility Methods

Beyond plain objects and arrays, modern JavaScript provides specialized data structures and utilities that simplify state management:

- **`Map` and `Set`:** `Map` preserves insertion order and accepts any key type with `O(1)` lookup; `Set` enforces uniqueness and supports ES2025 set algebra (`.union()`, `.intersection()`, `.difference()`).
- **`Object.groupBy()` and `structuredClone()`:** Group arrays by a key callback cleanly without manual `reduce()` boilerplate, and perform deep clones of nested objects without `JSON.parse(JSON.stringify(...))` data loss.
- **Nullish Coalescing (`??`) and Optional Chaining (`?.`):** Safely access nested properties (`user?.profile?.email ?? "unknown"`) without treating `0` or `""` as falsy.
- **ES Classes with `#private` Fields:** Encapsulate internal state and define custom `Error` subclasses for structured exception handling.

```javascript
const byCategory = Object.groupBy(products, (p) => p.category);

const requiredScopes = new Set(["read", "write"]);
const grantedScopes = new Set(["read", "audit"]);
const missingScopes = requiredScopes.difference(grantedScopes); // Set { "write" }

class InventoryStore {
  #items = new Map();
  add(sku, qty) {
    this.#items.set(sku, (this.#items.get(sku) ?? 0) + qty);
  }
  count(sku) {
    return this.#items.get(sku) ?? 0;
  }
}
```

## 3.7 Browser Object Model (BOM), `Intl`, and Web APIs

Alongside the DOM, browsers expose the **Browser Object Model (BOM)** and rich Web APIs:

- **`window.location` & `history.pushState()`:** Inspect query parameters via `new URLSearchParams(window.location.search)` and update URLs without page reloads (the foundation of React Router).
- **`Intl.NumberFormat` & `Intl.DateTimeFormat`:** Format currency and localized dates accurately without external libraries.
- **`navigator.clipboard` & `IntersectionObserver`:** Copy code snippets asynchronously (`await navigator.clipboard.writeText(code)`) and lazy-load images or trigger scroll reveals without expensive `scroll` event listeners.
""",
    "04-asynchronous-js-json-fetch.md": """## 4.6 Async Iteration, `Promise.race`, and Real-Time Transport Patterns

When consuming paginated endpoints or streaming responses, **async generators** (`async function*`) paired with `for await...of` and `Array.fromAsync()` process chunks sequentially without buffering an entire dataset in memory:

```javascript
async function* fetchPages(baseUrl, maxPages = 3) {
  for (let page = 1; page <= maxPages; page++) {
    const res = await fetch(`${baseUrl}?page=${page}`);
    if (!res.ok) throw new Error(`HTTP ${res.status}`);
    const body = await res.json();
    yield body.data;
  }
}

const pages = await Array.fromAsync(fetchPages("/api/v1/products", 2));
```

### 4.6.1 Choosing Between Fetch, SSE, and WebSockets

- **Fetch (`GET`/`POST`):** Standard request-response CRUD operations and cacheable reads.
- **Server-Sent Events (`EventSource` / SSE):** Lightweight, unidirectional server-to-client streams over HTTP (live build logs, stock tickers, AI token streaming).
- **WebSockets (`new WebSocket()`):** Full-duplex bidirectional messaging for collaborative editors, multiplayer games, and real-time chat.
""",
    "08-nodejs-runtime-modules-http.md": """## 8.4 Core Built-In Modules: `node:url`, `node:path`, `node:os`, `node:events`, and `node:crypto`

Node.js ships with a rich standard library—prefixing imports with `node:` ensures you always load the trusted core module rather than a similarly named npm package:

| Module | Primary Role | Key APIs |
|---|---|---|
| `node:url` | WHATWG URL & query string parsing | `new URL(req.url, base)`, `url.searchParams.get()` |
| `node:path` | Cross-platform filesystem paths | `path.join()`, `path.resolve()`, `path.extname()` |
| `node:os` | Host telemetry and CPU/memory diagnostics | `os.platform()`, `os.cpus().length`, `os.freemem()` |
| `node:events` | Observer / Pub-Sub event architecture | `EventEmitter`, `.on()`, `.once()`, `.emit()` |
| `node:crypto` | Cryptographic tokens, hashes, and key derivation | `randomUUID()`, `randomBytes()`, `scrypt()` |

```javascript
import { EventEmitter } from "node:events";
import { randomUUID } from "node:crypto";
import path from "node:path";

const bus = new EventEmitter();
bus.on("order:created", ({ orderId, totalCents }) => {
  console.log(`[EVENT] Order ${orderId} confirmed ($${(totalCents / 100).toFixed(2)})`);
});

bus.emit("order:created", { orderId: randomUUID(), totalCents: 12900 });
const safeUploadPath = path.join(process.cwd(), "uploads", `${randomUUID()}.png`);
```

## 8.5 File Uploads, Embedded `node:sqlite`, and the Node.js Permission Model

1. **Safe File Uploads:** Validate maximum byte size, inspect MIME type allowlists, store files outside the public web root or in object storage (S3), and replace user-supplied filenames with `crypto.randomUUID()` to prevent path traversal (`../../etc/passwd`).
2. **Built-In `node:sqlite`:** Modern Node.js includes a zero-dependency SQLite module (`DatabaseSync`) ideal for CLI tools, local caches, and rapid unit-test fixtures before deploying to MySQL or PostgreSQL.
3. **Node.js Permission Model:** Restrict filesystem reads/writes and child-process spawning at runtime (`node --permission --allow-fs-read=./data server.js`) to enforce least privilege on server processes.
""",
    "11-relational-databases-mysql-mariadb.md": """## 11.6 Complete Node.js MySQL CRUD Reference (`mysql2/promise`)

Every core SQL operation maps cleanly onto parameterized `pool.execute()` calls in Node.js:

```javascript
// CREATE (INSERT)
const [ins] = await pool.execute(
  "INSERT INTO products (sku, name, price_cents, stock_qty) VALUES (?, ?, ?, ?)",
  ["KB-2026", "Ergonomic Split Keyboard", 15900, 25]
);

// READ with WHERE, ORDER BY, and LIMIT/OFFSET
const [rows] = await pool.execute(
  "SELECT id, sku, name, price_cents FROM products WHERE price_cents >= ? ORDER BY price_cents ASC LIMIT ? OFFSET ?",
  [5000, 20, 0]
);

// UPDATE
const [upd] = await pool.execute(
  "UPDATE products SET price_cents = ? WHERE id = ?",
  [14900, ins.insertId]
);

// DELETE
const [del] = await pool.execute("DELETE FROM products WHERE id = ?", [ins.insertId]);
```

Always check `upd.affectedRows` and `del.affectedRows` to return HTTP `404 Not Found` when no matching row exists.
""",
    "12-nosql-databases-mongodb-mongoose.md": """## 12.5 Complete Node.js MongoDB & Mongoose CRUD Reference

Comparing native MongoDB query operators with Mongoose 9 model methods clarifies how filters, projections, updates, and deletions execute:

| Operation | Mongoose 9 Pattern | Notes |
|---|---|---|
| Create | `await Product.create({ sku, name, priceCents })` | Runs schema validators automatically |
| Read + Filter | `await Product.find({ priceCents: { $gte: 5000 } }).select("sku name priceCents").sort({ priceCents: 1 }).limit(20).lean()` | Uses projection and `.lean()` for speed |
| Update | `await Product.findByIdAndUpdate(id, { $set: { priceCents: 14900 } }, { new: true, runValidators: true })` | Always pass `runValidators: true` on updates |
| Delete | `await Product.findByIdAndDelete(id)` | Returns deleted doc or `null` (map `null` to HTTP `404`) |
| Index | `productSchema.index({ category: 1, priceCents: 1 })` | Eliminates collection scans (`COLLSCAN`) |
""",
}


def apply_additions():
    count = 0
    for fname, extra in ADDITIONS.items():
        path = os.path.join(CHAPTERS_DIR, fname)
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()
        first_heading = extra.splitlines()[0].strip()
        if first_heading in content:
            print(f"Skipping {fname} (already integrated)")
            continue
        marker = "\n## Review Questions"
        if marker not in content:
            raise RuntimeError(f"Missing Review Questions marker in {fname}")
        content = content.replace(marker, "\n" + extra.strip() + "\n" + marker, 1)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        count += 1
    print(f"Integrated W3Schools CSS, JS, and Node.js topics into {count} chapters.")


if __name__ == "__main__":
    apply_additions()
