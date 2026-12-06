#!/usr/bin/env python3
"""Generate 14 additional original XML-validated SVG diagrams (Figure X.2 per chapter)
and embed them with rich descriptions and architectural explanations into all 14 chapters."""

import os
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHARTS_DIR = os.path.join(ROOT, "diagrams", "charts")
DOCS_CHARTS_DIR = os.path.join(ROOT, "docs", "diagrams", "charts")
CHAPTERS_DIR = os.path.join(ROOT, "chapters")


def svg_wrap(title, subtitle, body, width=960, height=520):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{title}">\n'
        '  <defs>\n'
        '    <linearGradient id="bgGrad" x1="0" y1="0" x2="1" y2="1">\n'
        '      <stop offset="0%" stop-color="#0b132b"/>\n'
        '      <stop offset="100%" stop-color="#1e293b"/>\n'
        '    </linearGradient>\n'
        '    <marker id="arrowCyan" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#38bdf8"/></marker>\n'
        '    <marker id="arrowAmber" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#f59e0b"/></marker>\n'
        '    <marker id="arrowGreen" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#34d399"/></marker>\n'
        '    <marker id="arrowPurple" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#a78bfa"/></marker>\n'
        '  </defs>\n'
        f'  <rect width="{width}" height="{height}" rx="12" fill="url(#bgGrad)"/>\n'
        f'  <text x="36" y="42" fill="#f8fafc" font-family="system-ui, -apple-system, sans-serif" font-size="21" font-weight="700">{title}</text>\n'
        f'  <text x="36" y="66" fill="#94a3b8" font-family="system-ui, -apple-system, sans-serif" font-size="13">{subtitle}</text>\n'
        f'  <line x1="36" y1="80" x2="{width - 36}" y2="80" stroke="#334155" stroke-width="1"/>\n'
        f'  {body}\n'
        '</svg>\n'
    )


def box(x, y, w, h, title, lines, stroke="#38bdf8", fill="#1e293b", title_color="#e2e8f0"):
    parts = [
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="2"/>',
        f'<text x="{x + 14}" y="{y + 26}" fill="{title_color}" font-family="system-ui, -apple-system, sans-serif" font-size="14" font-weight="700">{title}</text>',
    ]
    for i, line in enumerate(lines):
        parts.append(
            f'<text x="{x + 14}" y="{y + 48 + i * 20}" fill="#cbd5e1" font-family="ui-monospace, Menlo, monospace" font-size="12">{line}</text>'
        )
    return "\n  ".join(parts)


NEW_FIGURES = [
    (
        "01-web-architecture-and-semantic-html5.md",
        "1.2",
        "fig-01-02-http-caching-etag-compression.svg",
        "HTTP Caching, ETag Revalidation, and Compression Flow",
        "How Cache-Control, If-None-Match (304), and Brotli/Gzip reduce network payload overhead",
        "\n  ".join([
            box(40, 110, 250, 175, "1. Browser Cache", ["Checks Cache-Control", "Fresh? Use local copy", "Stale? Send ETag in", "If-None-Match header", "Accept-Encoding: br, gzip"], "#38bdf8"),
            box(355, 110, 250, 175, "2. Origin / Nginx", ["Compare ETag hash", "Match -&gt; 304 Empty", "Changed -&gt; 200 OK", "Compress body (br/gzip)", "Emit Cache-Control"], "#34d399"),
            box(670, 110, 250, 175, "3. Asset Policies", ["Hashed JS/CSS bundles:", "  max-age=31536000,", "  immutable", "index.html / API JSON:", "  no-cache + ETag"], "#f59e0b"),
            '<line x1="290" y1="165" x2="355" y2="165" stroke="#38bdf8" stroke-width="2.5" marker-end="url(#arrowCyan)"/>',
            '<line x1="355" y1="225" x2="290" y2="225" stroke="#34d399" stroke-width="2.5" marker-end="url(#arrowGreen)"/>',
            '<line x1="605" y1="195" x2="670" y2="195" stroke="#f59e0b" stroke-width="2.5" marker-end="url(#arrowAmber)"/>',
            box(40, 325, 880, 155, "Bandwidth &amp; Latency Impact", [
                "304 Not Modified skips transferring unchanged HTML/JSON bodies while guaranteeing freshness",
                "Brotli (br) typically cuts text/CSS/JS payload sizes by 65-80% over uncompressed HTTP responses",
                "Immutable fingerprinted Vite assets avoid network round-trips entirely on repeat page loads"
            ], "#a78bfa", "#172033"),
        ]),
        "Figure 1.2 illustrates how modern browsers and web servers avoid redundant network transfers. On a repeat visit, the browser checks `Cache-Control` first: fingerprinted static assets marked `immutable` load directly from disk with zero network round-trips, whereas `index.html` and dynamic JSON responses send an `If-None-Match` ETag header so the server can reply with a lightweight `304 Not Modified` when nothing changed. Whenever a fresh body is required, content negotiation (`Accept-Encoding: br, gzip`) compresses the payload before transmission.",
    ),
    (
        "02-modern-css3-responsive-design.md",
        "2.2",
        "fig-02-02-css-cascade-layers-selectors-positioning.svg",
        "CSS Cascade Layers, Specificity, and Positioning Contexts",
        "Deterministic rule resolution from @layer priority through specificity tuples and stacking contexts",
        "\n  ".join([
            box(40, 105, 275, 220, "1. @layer Priority Order", ["@layer reset (lowest)", "@layer tokens", "@layer layout", "@layer components", "@layer utilities (highest)", "Unlayered author CSS", "wins over layered CSS"], "#38bdf8"),
            box(345, 105, 275, 220, "2. Specificity Tuple", ["(ID, Class/Attr, Element)", "#nav .link  -&gt; (1,1,0)", ".card:has(.hot) -&gt; (0,2,0)", "nav &gt; a:hover -&gt; (0,1,2)", "Tie-breaker: Last rule", "in source order wins"], "#34d399"),
            box(650, 105, 270, 220, "3. Positioning &amp; Motion", ["relative: anchor parent", "absolute: pinned badge", "sticky: pinned header", "fixed: viewport bar", "z-index stacking context", "prefers-reduced-motion"], "#f59e0b"),
            '<line x1="315" y1="210" x2="345" y2="210" stroke="#38bdf8" stroke-width="2.5" marker-end="url(#arrowCyan)"/>',
            '<line x1="620" y1="210" x2="650" y2="210" stroke="#34d399" stroke-width="2.5" marker-end="url(#arrowGreen)"/>',
            box(40, 355, 880, 130, "Why Cascade Layers Eliminate !important Wars", [
                "Declaring @layer order once at the top of a stylesheet guarantees utility classes override component",
                "styles cleanly without inflating selector specificity or scattering fragile !important overrides."
            ], "#a78bfa", "#172033"),
        ]),
        "Figure 2.2 maps the two-stage decision pipeline the browser CSS engine evaluates for every element. First, `@layer` order establishes broad architectural precedence (reset → tokens → layout → components → utilities) regardless of individual selector length. Within the winning layer, the `(ID, Class/Attribute, Element)` specificity tuple resolves conflicts, while positioning contexts (`relative`, `absolute`, `sticky`, `fixed`) and `z-index` determine visual layering on screen.",
    ),
    (
        "03-javascript-es6-dom-client-storage.md",
        "3.2",
        "fig-03-02-js-closures-collections-bom-apis.svg",
        "ES2025+ Lexical Closures, Collections, and BOM Web APIs",
        "How closures encapsulate private state alongside Map/Set algebra and browser-native Web APIs",
        "\n  ".join([
            box(40, 105, 275, 215, "1. Lexical Closures", ["Outer fn creates state", "Inner fn retains ref", "Powers debounce(),", "memoize(), and", "ES class #private fields", "Zero window globals"], "#38bdf8"),
            box(345, 105, 275, 215, "2. ES2025+ Collections", ["Map: O(1) any-type keys", "Set: unique values +", "  .union / .intersection", "  .difference()", "Object.groupBy(arr, fn)", "structuredClone(obj)"], "#34d399"),
            box(650, 105, 270, 215, "3. BOM &amp; Browser APIs", ["window.location +", "  URLSearchParams", "history.pushState()", "Intl.NumberFormat", "navigator.clipboard", "IntersectionObserver"], "#f59e0b"),
            '<line x1="315" y1="210" x2="345" y2="210" stroke="#38bdf8" stroke-width="2.5" marker-end="url(#arrowCyan)"/>',
            '<line x1="620" y1="210" x2="650" y2="210" stroke="#34d399" stroke-width="2.5" marker-end="url(#arrowGreen)"/>',
            box(40, 350, 880, 135, "Defensive Engineering in Browser JavaScript", [
                "Use custom Error subclasses (ValidationError) + optional chaining (?.) + nullish coalescing (??)",
                "Load scripts with &lt;script type='module'&gt; for automatic strict mode and isolated module scope."
            ], "#a78bfa", "#172033"),
        ]),
        "Figure 3.2 connects JavaScript's lexical scope model with the standard collections and Browser Object Model (BOM) APIs used in modern web applications. Closures and `#private` class fields protect internal state from accidental global mutation; `Map`, `Set` (with ES2025 set algebra), and `Object.groupBy()` replace error-prone manual loops; and native BOM APIs (`URLSearchParams`, `Intl`, `IntersectionObserver`, `navigator.clipboard`) eliminate heavy third-party utility libraries.",
    ),
    (
        "04-asynchronous-js-json-fetch.md",
        "4.2",
        "fig-04-02-cors-preflight-retry-realtime-transports.svg",
        "CORS Preflight Handshake &amp; Real-Time Transport Selection",
        "How browsers authorize cross-origin JSON requests and when to choose Fetch, SSE, or WebSockets",
        "\n  ".join([
            box(40, 105, 420, 225, "CORS Preflight (Cross-Origin POST/PUT)", [
                "1. Browser -&gt; Server: OPTIONS /api/v1/products",
                "   Origin: http://localhost:5173",
                "   Access-Control-Request-Method: POST",
                "2. Server -&gt; Browser: 204 No Content",
                "   Access-Control-Allow-Origin: http://localhost:5173",
                "   Access-Control-Allow-Methods: GET, POST, PUT",
                "3. Browser sends actual POST JSON request"
            ], "#38bdf8"),
            box(500, 105, 420, 225, "Transport Pattern Comparison", [
                "Fetch API (HTTP):",
                "  Request-response CRUD + AbortSignal.timeout()",
                "Server-Sent Events (SSE / EventSource):",
                "  One-way server push (logs, tickers, AI streams)",
                "WebSockets (ws:// / wss://):",
                "  Full-duplex bidirectional (chat, collab docs)",
                "Async Generators: for await...of pagination"
            ], "#34d399"),
            box(40, 355, 880, 130, "Resilient Retry &amp; Error Normalization Rule", [
                "Retry only network failures or 5xx responses with exponential backoff; never auto-retry 400/401/404",
                "Centralize Fetch calls in an apiRequest() wrapper that normalizes non-2xx JSON into HttpError."
            ], "#f59e0b", "#172033"),
        ]),
        "Figure 4.2 breaks down two essential asynchronous networking mechanics. On the left, the CORS preflight handshake shows why cross-origin `POST`/`PUT`/`DELETE` requests trigger an automatic `OPTIONS` probe that the API server must answer with an explicit origin allowlist before the browser transmits the payload. On the right, the transport comparison clarifies when to use standard Fetch CRUD, unidirectional Server-Sent Events (SSE), or full-duplex WebSockets.",
    ),
    (
        "05-react-fundamentals-vite-components.md",
        "5.2",
        "fig-05-02-react-lifting-state-reconciliation-keys.svg",
        "Lifting State Up &amp; React Fiber Key Reconciliation",
        "Keeping sibling components synchronized through a single source of truth and stable entity keys",
        "\n  ".join([
            box(310, 100, 340, 115, "CourseCatalog (Single Source of Truth)", ["state: query = 'react'", "derived: visible = courses.filter(...)", "Passes query down + setQuery callback"], "#38bdf8"),
            box(50, 255, 390, 110, "SearchInput (Controlled Child)", ["value={query}", "onChange={e =&gt; setQuery(e.target.value)}", "Never duplicates filter state locally"], "#f59e0b"),
            box(520, 255, 390, 110, "CourseGrid (Derived Render Child)", ["visible.map(c =&gt; &lt;CourseCard key={c.id}/&gt;)", "Stable DB id preserves DOM focus/state", "Never uses array index as key!"], "#34d399"),
            '<line x1="420" y1="215" x2="245" y2="255" stroke="#38bdf8" stroke-width="2.5" marker-end="url(#arrowCyan)"/>',
            '<line x1="540" y1="215" x2="715" y2="255" stroke="#38bdf8" stroke-width="2.5" marker-end="url(#arrowCyan)"/>',
            '<line x1="280" y1="255" x2="450" y2="215" stroke="#f59e0b" stroke-width="2" stroke-dasharray="4,3" marker-end="url(#arrowAmber)"/>',
            box(40, 395, 880, 95, "React 19 Composition &amp; StrictMode Discipline", [
                "Use children &amp; slot props instead of boolean-flag explosion; keep render pure so StrictMode double-invokes cleanly."
            ], "#a78bfa", "#172033"),
        ]),
        "Figure 5.2 demonstrates the canonical React state architecture for sibling coordination. Rather than storing duplicate copies of the filtered catalog in both `SearchInput` and `CourseGrid`, the parent `CourseCatalog` owns only the minimal `query` string and computes `visible` during render. Stable entity IDs (`key={c.id}`) allow React Fiber to reconcile filtered lists without losing input focus or scrambling child state.",
    ),
    (
        "06-react-hooks-routing-styling.md",
        "6.2",
        "fig-06-02-react-router-outlet-actionstate-flow.svg",
        "React Router Nested Layouts &amp; React 19 Action Lifecycle",
        "Sharing persistent chrome with Outlet routes while coordinating form transitions via useActionState",
        "\n  ".join([
            box(40, 105, 420, 225, "React Router Nested &lt;Outlet /&gt; Tree", [
                "&lt;AppLayout&gt; (Persistent Navbar + Footer)",
                "  |-- /            -&gt; &lt;CatalogPage /&gt;",
                "  |-- /items/:id   -&gt; &lt;ItemDetail /&gt; (useParams)",
                "  |-- /feedback    -&gt; &lt;FeedbackForm /&gt;",
                "  +-- *            -&gt; &lt;NotFoundPage /&gt;",
                "CSS Modules scope Layout.module.css hashes"
            ], "#38bdf8"),
            box(500, 105, 420, 225, "React 19 Action &amp; Optimistic Flow", [
                "1. User submits &lt;form action={formAction}&gt;",
                "2. isPending = true (button disables cleanly)",
                "3. useOptimistic renders expected item now",
                "4. Async fetch POST /api/v1/feedback runs",
                "5. Success -&gt; commit state; Error -&gt; rollback",
                "6. &lt;ViewTransition&gt; animates layout update"
            ], "#34d399"),
            box(40, 355, 880, 130, "Preventing Async Race Conditions in useEffect", [
                "Always pair useEffect fetches with AbortController so rapid route or filter changes abort stale requests",
                "before they can resolve out of order and overwrite current view state."
            ], "#f59e0b", "#172033"),
        ]),
        "Figure 6.2 pairs client-side routing architecture with React 19's modern form Action lifecycle. Using a shared `<AppLayout>` route with `<Outlet />` keeps navigation chrome mounted across page transitions while `useParams()` extracts dynamic route IDs. On the right, `useActionState` and `useOptimistic` automate pending flags, optimistic updates, and error rollbacks without manual boolean boilerplate.",
    ),
    (
        "07-advanced-react-ux-accessibility.md",
        "7.2",
        "fig-07-02-react-lazy-error-boundary-wcag-audit.svg",
        "Code Splitting, Error Boundaries, and Core Web Vitals",
        "Isolating runtime faults, lazy-loading secondary routes, and meeting WCAG 2.2 + Web Vitals targets",
        "\n  ".join([
            box(40, 105, 275, 215, "1. Route Code Splitting", ["Initial Bundle: Core UI", "React.lazy(() =&gt; import", "  ('./Analytics'))", "&lt;Suspense fallback={...}&gt;", "Downloads chunk only", "when user navigates"], "#38bdf8"),
            box(345, 105, 275, 215, "2. Error Boundaries", ["Wraps route / widget", "Catches render throw", "Displays safe fallback", "Prevents white-screen", "crash of entire app", "Logs error telemetry"], "#f59e0b"),
            box(650, 105, 270, 215, "3. Core Web Vitals", ["LCP &lt; 2.5s (Loading)", "INP &lt; 200ms (Input)", "CLS &lt; 0.1 (Stability)", "Explicit img dimensions", "Native &lt;dialog&gt; focus", "Keyboard Tab/Escape"], "#34d399"),
            '<line x1="315" y1="210" x2="345" y2="210" stroke="#38bdf8" stroke-width="2.5" marker-end="url(#arrowCyan)"/>',
            '<line x1="620" y1="210" x2="650" y2="210" stroke="#f59e0b" stroke-width="2.5" marker-end="url(#arrowAmber)"/>',
            box(40, 350, 880, 135, "Four-Step Interface Accessibility Audit", [
                "1. Keyboard-only traversal (Tab/Shift+Tab/Enter/Esc) | 2. Sequential H1-&gt;H2-&gt;H3 heading hierarchy",
                "3. 200% zoom &amp; WCAG 2.2 AA contrast (&gt;= 4.5:1)      | 4. Lighthouse + axe automated baseline checks"
            ], "#a78bfa", "#172033"),
        ]),
        "Figure 7.2 summarizes how production React applications protect both runtime stability and user experience. `React.lazy()` and `<Suspense>` keep the initial JavaScript bundle small for fast Largest Contentful Paint (`LCP < 2.5s`), Error Boundaries isolate crashes to individual widgets instead of blanking the whole screen, and native `<dialog>` plus keyboard-first WCAG 2.2 audits ensure every user can operate the interface reliably.",
    ),
    (
        "08-nodejs-runtime-modules-http.md",
        "8.2",
        "fig-08-02-nodejs-streams-events-worker-threads.svg",
        "Node.js Streams Backpressure, EventEmitter &amp; Multi-Core Scaling",
        "Processing large files with constant memory and scaling CPU workloads via worker_threads &amp; PM2",
        "\n  ".join([
            box(40, 105, 275, 215, "1. Streams Pipeline", ["createReadStream(csv)", "  -&gt; createGzip()", "  -&gt; HTTP res socket", "pipeline() enforces", "automatic backpressure", "Constant low RAM"], "#38bdf8"),
            box(345, 105, 275, 215, "2. Core Built-Ins", ["node:url (new URL())", "node:path (join/ext)", "node:events (Pub/Sub)", "node:crypto (UUID/scrypt)", "node:sqlite (embedded)", "--permission sandbox"], "#34d399"),
            box(650, 105, 270, 215, "3. Multi-Core Scaling", ["worker_threads:", "  Offload CPU bursts", "PM2 Cluster (-i max):", "  1 Node process/core", "SIGTERM graceful drain", "Close DB pools cleanly"], "#f59e0b"),
            '<line x1="315" y1="210" x2="345" y2="210" stroke="#38bdf8" stroke-width="2.5" marker-end="url(#arrowCyan)"/>',
            '<line x1="620" y1="210" x2="650" y2="210" stroke="#34d399" stroke-width="2.5" marker-end="url(#arrowGreen)"/>',
            box(40, 350, 880, 135, "Why Graceful Shutdown &amp; Streams Prevent Production Outages", [
                "Streaming large exports avoids Out-Of-Memory (OOM) crashes, while handling SIGTERM ensures rolling",
                "deployments finish in-flight HTTP requests before terminating worker processes."
            ], "#a78bfa", "#172033"),
        ]),
        "Figure 8.2 highlights the three architectural tools that take a Node.js 26 LTS server from prototype to production resilience. Streaming `pipeline()` transfers large files with bounded memory via automatic backpressure; `node:` core modules provide zero-dependency URL parsing, pub/sub events, cryptography, and embedded SQLite; and `worker_threads` plus PM2 multi-core clustering prevent CPU spikes from stalling the main event loop.",
    ),
    (
        "09-restful-apis-expressjs-and-hapijs.md",
        "9.2",
        "fig-09-02-rest-versioning-idempotency-plugin-architecture.svg",
        "API Versioning, Idempotency Keys &amp; Modular Routing",
        "Structuring scalable Express 5 routers and Hapi 21 plugins with safe retry semantics",
        "\n  ".join([
            box(40, 105, 275, 215, "1. Versioned Gateway", ["/api/v1/products", "/api/v1/users", "/api/v2/orders", "Pagination helper:", "?page=1&amp;limit=20", "OpenAPI 3.1 contract"], "#38bdf8"),
            box(345, 105, 275, 215, "2. Idempotency Guard", ["Client sends header:", "Idempotency-Key: uuid", "Duplicate POST retry?", "Return cached 200/201", "Prevents double-charge", "on flaky mobile nets"], "#f59e0b"),
            box(650, 105, 270, 215, "3. Modular Structure", ["Express 5:", "  express.Router()", "  app.all('/{*splat}')", "Hapi 21:", "  server.register(plugin)", "  onPostStop cleanup"], "#34d399"),
            '<line x1="315" y1="210" x2="345" y2="210" stroke="#38bdf8" stroke-width="2.5" marker-end="url(#arrowCyan)"/>',
            '<line x1="620" y1="210" x2="650" y2="210" stroke="#f59e0b" stroke-width="2.5" marker-end="url(#arrowAmber)"/>',
            box(40, 350, 880, 135, "Contract Stability Across Mobile &amp; Web Clients", [
                "Combining URI versioning (/api/v1), idempotent POST guards, and modular domain routers lets teams",
                "evolve backend services safely without breaking older deployed frontends."
            ], "#a78bfa", "#172033"),
        ]),
        "Figure 9.2 illustrates how production REST APIs stay maintainable as endpoints multiply. Versioned prefixes (`/api/v1`) decouple breaking schema updates from existing clients, `Idempotency-Key` middleware ensures retried `POST` requests never create duplicate orders, and domain-isolated Express 5 routers or Hapi 21 plugins keep database lifecycle hooks and route handlers cleanly testable.",
    ),
    (
        "10-api-validation-security-cors.md",
        "10.2",
        "fig-10-02-jwt-bcrypt-rbac-auth-lifecycle.svg",
        "Authentication, Salted Hashing, JWT &amp; RBAC Lifecycle",
        "End-to-end credential registration, login verification, stateless JWT claims, and object ownership checks",
        "\n  ".join([
            box(40, 105, 275, 215, "1. Register &amp; Hash", ["Joi validates email +", "strong password rules", "bcrypt(cost=12) or", "Argon2id random salt", "Store digest only", "(never plaintext)"], "#38bdf8"),
            box(345, 105, 275, 215, "2. Login &amp; Sign JWT", ["Rate limit (429 guard)", "bcrypt.compare(pw, h)", "Uniform 401 on fail", "Sign HS256 JWT (15m)", "HttpOnly Secure cookie", "or Bearer header"], "#a78bfa"),
            box(650, 105, 270, 215, "3. RBAC &amp; Ownership", ["Verify JWT signature", "Check role allowlist", "Check record.userId", "  === claims.sub", "Blocks BOLA / IDOR", "403 Forbidden on deny"], "#34d399"),
            '<line x1="315" y1="210" x2="345" y2="210" stroke="#38bdf8" stroke-width="2.5" marker-end="url(#arrowCyan)"/>',
            '<line x1="620" y1="210" x2="650" y2="210" stroke="#a78bfa" stroke-width="2.5" marker-end="url(#arrowPurple)"/>',
            box(40, 350, 880, 135, "Defense-in-Depth Response Envelope", [
                "Standardize error JSON ({ statusCode, error, message, requestId }) via @hapi/boom or Express error",
                "middleware so internal SQL/stack details stay in server logs while clients receive clean 4xx/5xx codes."
            ], "#f59e0b", "#172033"),
        ]),
        "Figure 10.2 traces the complete authentication and authorization lifecycle. During registration, Joi validates input before `bcrypt`/Argon2id generates a salted digest. At login, rate limiting protects against brute-force attacks and a uniform `401` prevents account enumeration before issuing a short-lived signed JWT. On every protected route, middleware verifies both the token signature and record ownership (`record.userId === claims.sub`) to block Broken Object Level Authorization (BOLA/IDOR).",
    ),
    (
        "11-relational-databases-mysql-mariadb.md",
        "11.2",
        "fig-11-02-mysql-explain-btree-index-vs-n-plus-1.svg",
        "MySQL/MariaDB B-Tree Indexing &amp; Eliminating N+1 Queries",
        "Why composite indexes (EXPLAIN type=ref) and single JOIN queries outperform unindexed loops",
        "\n  ".join([
            box(40, 105, 420, 225, "Anti-Pattern: N+1 Loop &amp; Full Table Scan", [
                "1. SELECT * FROM orders LIMIT 50;  (1 query)",
                "2. for (const o of orders) {",
                "     SELECT * FROM items WHERE order_id = o.id;",
                "   }  -&gt; 50 extra DB round-trips!",
                "3. Without index: EXPLAIN shows type = ALL",
                "   Scans 100% of rows linearly -&gt; high latency"
            ], "#ef4444"),
            box(500, 105, 420, 225, "Optimized: Composite Index + Single JOIN", [
                "INDEX idx_orders_user_created (user_id, created_at)",
                "SELECT o.id, o.total_cents, u.email",
                "FROM orders o INNER JOIN users u ON u.id = o.user_id",
                "WHERE o.user_id = ? ORDER BY o.created_at DESC",
                "EXPLAIN confirms: type = ref, key = idx_orders...",
                "1 round-trip | O(log N) B-Tree lookup"
            ], "#34d399"),
            box(40, 355, 880, 130, "Pool Sizing &amp; Versioned SQL Migrations", [
                "Size mysql2 connectionLimit (10-20/worker) below MySQL max_connections; enable enableKeepAlive: true",
                "Track every ALTER TABLE in numbered SQL migration files using a dedicated least-privilege DB account."
            ], "#38bdf8", "#172033"),
        ]),
        "Figure 11.2 contrasts the two most common relational performance bottlenecks against their production fixes. Replacing per-row N+1 query loops with a single parameterized `JOIN` cuts network round-trips from 51 to 1, while adding a composite B-Tree index on `(user_id, created_at)` turns an `O(N)` full table scan (`EXPLAIN type = ALL`) into an `O(log N)` indexed seek (`type = ref`).",
    ),
    (
        "12-nosql-databases-mongodb-mongoose.md",
        "12.2",
        "fig-12-02-mongodb-aggregation-pipeline-cursor-pagination.svg",
        "MongoDB Aggregation Pipeline &amp; Cursor-Based Pagination",
        "In-database analytics stages ($match/$group/$sort) and constant-time keyset pagination",
        "\n  ".join([
            box(35, 110, 190, 185, "Stage 1: $match", ["Filter early using", "indexed fields:", "{ priceCents:", "  { $gt: 0 } }", "Shrinks working set"], "#38bdf8"),
            box(260, 110, 200, 185, "Stage 2: $group", ["Aggregate in DB:", "_id: '$category'", "count: { $sum: 1 }", "avg: { $avg:", "  '$priceCents' }"], "#34d399"),
            box(495, 110, 185, 185, "Stage 3: $sort", ["Order results:", "{ productCount:", "  -1 }", "Returns compact", "summary JSON"], "#f59e0b"),
            box(715, 110, 210, 185, "Cursor Pagination", ["Avoid .skip(50000)!", "Use indexed cursor:", "{ _id: { $lt:", "  lastSeenId } }", "O(log N) at any page"], "#a78bfa"),
            '<line x1="225" y1="200" x2="260" y2="200" stroke="#38bdf8" stroke-width="2.5" marker-end="url(#arrowCyan)"/>',
            '<line x1="460" y1="200" x2="495" y2="200" stroke="#34d399" stroke-width="2.5" marker-end="url(#arrowGreen)"/>',
            '<line x1="680" y1="200" x2="715" y2="200" stroke="#f59e0b" stroke-width="2.5" marker-end="url(#arrowAmber)"/>',
            box(35, 330, 890, 150, "Multi-Document ACID Transactions &amp; Production Security", [
                "Use mongoose.startSession() + session.withTransaction() on replica sets/Atlas for atomic transfers",
                "Enable security.authorization: enabled, bindIp: loopback, and mongoose.set('sanitizeFilter', true)."
            ], "#34d399", "#172033"),
        ]),
        "Figure 12.2 shows how MongoDB executes server-side analytics and deep pagination efficiently. Placing `$match` at the front of an Aggregation Pipeline leverages indexes to discard irrelevant documents before `$group` and `$sort` compute summary metrics inside the database engine. For paginated feeds, cursor-based filtering (`_id < lastSeenId`) maintains `O(log N)` performance even on page 1,000, avoiding the linear degradation of `.skip()`.",
    ),
    (
        "13-fullstack-integration-testing-typescript.md",
        "13.2",
        "fig-13-02-ci-quality-gate-dev-ci-prod-environments.svg",
        "Four-Stage CI Quality Gate &amp; Environment Parity",
        "Automated static analysis, API/UI tests, and bundle verification across Dev, CI, and Production",
        "\n  ".join([
            box(35, 110, 200, 185, "1. Static Analysis", ["npm run lint", "npx tsc --noEmit", "Shared Client/Server", "TypeScript DTOs", "Catch drift early"], "#38bdf8"),
            box(265, 110, 205, 185, "2. API Integration", ["node --test", "Hapi server.inject()", "or Express Supertest", "Isolated Test DB", "Check 200/400/401/404"], "#34d399"),
            box(500, 110, 205, 185, "3. React UI Tests", ["npx vitest run", "React Testing Lib", "getByRole() queries", "userEvent flows", "Mock network boundary"], "#f59e0b"),
            box(735, 110, 190, 185, "4. Build &amp; Audit", ["npm run build (Vite)", "Zero broken imports", "npm audit --omit=dev", "Publish immutable", "dist/ to Nginx"], "#a78bfa"),
            '<line x1="235" y1="200" x2="265" y2="200" stroke="#38bdf8" stroke-width="2.5" marker-end="url(#arrowCyan)"/>',
            '<line x1="470" y1="200" x2="500" y2="200" stroke="#34d399" stroke-width="2.5" marker-end="url(#arrowGreen)"/>',
            '<line x1="705" y1="200" x2="735" y2="200" stroke="#f59e0b" stroke-width="2.5" marker-end="url(#arrowAmber)"/>',
            box(35, 330, 890, 150, "Consistent Routing Across Environments", [
                "Local Dev: Vite :5173 proxies /api -&gt; :4000 | CI: In-memory server.inject() + ephemeral test DB",
                "Production: Nginx serves static React dist/ and proxies /api/ to PM2 Node server on localhost"
            ], "#38bdf8", "#172033"),
        ]),
        "Figure 13.2 outlines the four automated quality gates that run on every pull request before production deployment. Static TypeScript checking (`tsc --noEmit`) catches client-server DTO mismatches immediately, `server.inject()` / Supertest verifies backend HTTP contracts against an isolated database, Vitest + React Testing Library validates user-visible accessibility behavior, and `npm run build` + `npm audit` confirm a clean production bundle.",
    ),
    (
        "14-production-hosting-lemp-nginx-cloud.md",
        "14.2",
        "fig-14-02-lemp-troubleshooting-zero-downtime-backups.svg",
        "LEMP Fault Triage, Zero-Downtime Reload &amp; Backup Pipeline",
        "Diagnosing 502/404/403 edge errors and automating safe rolling reloads and encrypted DB backups",
        "\n  ".join([
            box(40, 105, 420, 225, "Production Fault Triage Matrix", [
                "502 Bad Gateway (/api/) -&gt; pm2 logs api-server",
                "502 Bad Gateway (*.php) -&gt; systemctl status php*-fpm",
                "404 on SPA Refresh      -&gt; try_files $uri /index.html",
                "403 Forbidden Static    -&gt; namei -l /srv/www/.../dist",
                "TLS Renewal Warning     -&gt; certbot renew --dry-run",
                "Always validate config  -&gt; sudo nginx -t"
            ], "#f59e0b"),
            box(500, 105, 420, 225, "Zero-Downtime Release &amp; Backups", [
                "1. git pull &amp;&amp; npm ci &amp;&amp; npm run build",
                "2. pm2 reload api-server (graceful rolling)",
                "3. sudo nginx -t &amp;&amp; sudo systemctl reload nginx",
                "4. Nightly cron: mysqldump | gzip -&gt; S3",
                "5. Nightly cron: mongodump --gzip -&gt; S3",
                "6. Periodic restore drill on staging instance"
            ], "#34d399"),
            box(40, 355, 880, 130, "Why Reload Beats Restart in Production", [
                "Both `systemctl reload nginx` and `pm2 reload` spin up new workers before draining old connections,",
                "preventing dropped user requests during live code releases or TLS certificate renewals."
            ], "#38bdf8", "#172033"),
        ]),
        "Figure 14.2 provides an operational runbook for running hybrid LEMP + Node.js/React servers reliably after initial launch. The left panel maps the four most common production HTTP errors (`502`, `404`, `403`, TLS warnings) directly to their diagnostic commands, while the right panel shows the zero-downtime deployment sequence (`pm2 reload`, `nginx -t`, `systemctl reload nginx`) paired with automated nightly `mysqldump` / `mongodump` off-host backups.",
    ),
]


def run():
    # 1. Generate and XML-validate all 14 new Figure X.2 SVGs
    for ch_file, fig_num, svg_name, title, subtitle, body, explanation in NEW_FIGURES:
        svg = svg_wrap(f"Figure {fig_num}: {title}", subtitle, body)
        ET.fromstring(svg)
        for out_dir in (CHARTS_DIR, DOCS_CHARTS_DIR):
            with open(os.path.join(out_dir, svg_name), "w", encoding="utf-8") as f:
                f.write(svg)

        # 2. Embed Figure X.2 + rich description & explanation into the chapter before ## Review Questions
        ch_path = os.path.join(CHAPTERS_DIR, ch_file)
        with open(ch_path, "r", encoding="utf-8") as f:
            txt = f.read()
        clean_title = title.replace("&amp;", "&")
        if svg_name not in txt:
            block = (
                f"\n![Figure {fig_num}: {clean_title}](../diagrams/charts/{svg_name})\n\n"
                f"*Figure {fig_num}: {clean_title}*\n\n"
                f"{explanation}\n"
            )
            txt = txt.replace("\n## Review Questions", block + "\n## Review Questions", 1)
            with open(ch_path, "w", encoding="utf-8") as f:
                f.write(txt)

    # 3. Rebuild diagrams/README.md with all 28 figures in strict sequential order (1.1, 1.2 ... 14.1, 14.2)
    readme_path = os.path.join(ROOT, "diagrams", "README.md")
    with open(readme_path, "r", encoding="utf-8") as f:
        existing_lines = f.read().splitlines()

    fig1_rows = {}
    for ln in existing_lines:
        if ln.startswith("| Figure ") and ".1 |" in ln:
            ch_num = int(ln.split("Figure ")[1].split(".")[0])
            fig1_rows[ch_num] = ln

    new_readme = [
        "# Diagrams and Figures Index",
        "",
        "All 28 architectural diagrams are original vector SVGs validated with `xml.etree.ElementTree` and synchronized 1-to-1 with chapter figure references (`Figure X.1` and `Figure X.2` per chapter).",
        "",
        "| Figure | Chapter | Title | File |",
        "|---|---|---|---|",
    ]
    for ch_file, fig_num, svg_name, title, _sub, _body, _exp in NEW_FIGURES:
        ch_num = int(fig_num.split(".")[0])
        if ch_num in fig1_rows:
            new_readme.append(fig1_rows[ch_num])
        clean_title = title.replace("&amp;", "&")
        new_readme.append(f"| Figure {fig_num} | Chapter {ch_num} | {clean_title} | `charts/{svg_name}` |")

    with open(readme_path, "w", encoding="utf-8") as f:
        f.write("\n".join(new_readme) + "\n")

    print(f"Generated and embedded {len(NEW_FIGURES)} new Figure X.2 SVG diagrams with descriptions (28 unique figures total).")


if __name__ == "__main__":
    run()
