#!/usr/bin/env python3
"""Generate 14 original XML-validated vector SVG diagrams and cover SVG."""

import os
import xml.etree.ElementTree as ET

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHARTS_DIR = os.path.join(ROOT, "diagrams", "charts")
DOCS_CHARTS_DIR = os.path.join(ROOT, "docs", "diagrams", "charts")
LEANPUB_DIR = os.path.join(ROOT, "leanpub")
LEANPUB_RES_DIR = os.path.join(LEANPUB_DIR, "manuscript", "resources")

for d in (CHARTS_DIR, DOCS_CHARTS_DIR, LEANPUB_DIR, LEANPUB_RES_DIR):
    os.makedirs(d, exist_ok=True)


def svg_wrap(title, subtitle, body, width=960, height=520):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}" role="img" aria-label="{title}">\n'
        '  <defs>\n'
        '    <linearGradient id="bgGrad" x1="0" y1="0" x2="1" y2="1">\n'
        '      <stop offset="0%" stop-color="#0f172a"/>\n'
        '      <stop offset="100%" stop-color="#1e293b"/>\n'
        '    </linearGradient>\n'
        '    <marker id="arrowCyan" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#38bdf8"/></marker>\n'
        '    <marker id="arrowAmber" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#f59e0b"/></marker>\n'
        '    <marker id="arrowGreen" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#34d399"/></marker>\n'
        '    <marker id="arrowPurple" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M 0 1 L 10 5 L 0 9 z" fill="#a78bfa"/></marker>\n'
        '  </defs>\n'
        f'  <rect width="{width}" height="{height}" rx="12" fill="url(#bgGrad)"/>\n'
        f'  <text x="36" y="42" fill="#f8fafc" font-family="system-ui, -apple-system, sans-serif" font-size="22" font-weight="700">{title}</text>\n'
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


DIAGRAMS = [
    ("fig-01-01-http-request-response-lifecycle.svg", "1.1", "HTTP Request-Response Lifecycle &amp; Web Architecture",
     "DNS resolution, TCP/TLS handshake, HTTP request/response framing, and browser DOM rendering",
     "\n  ".join([
         box(40, 110, 210, 140, "1. Browser Client", ["URL -&gt; DNS Lookup", "TCP 3-Way + TLS 1.3", "Send HTTP/2 GET", "Parse HTML5 DOM"], "#38bdf8"),
         box(375, 110, 210, 140, "2. DNS &amp; Network", ["A / AAAA Records", "TCP (Reliable)", "UDP / QUIC (HTTP/3)", "IP Routing"], "#a78bfa"),
         box(710, 110, 210, 140, "3. Web Server", ["Nginx / Node.js", "Route &amp; Controller", "Status 200 OK", "Headers + Body"], "#34d399"),
         '<line x1="250" y1="150" x2="375" y2="150" stroke="#38bdf8" stroke-width="2.5" marker-end="url(#arrowCyan)"/>',
         '<text x="275" y="140" fill="#38bdf8" font-family="sans-serif" font-size="11">DNS Query</text>',
         '<line x1="375" y1="210" x2="250" y2="210" stroke="#a78bfa" stroke-width="2.5" marker-end="url(#arrowPurple)"/>',
         '<text x="272" y="200" fill="#a78bfa" font-family="sans-serif" font-size="11">IP Address</text>',
         '<line x1="585" y1="150" x2="710" y2="150" stroke="#38bdf8" stroke-width="2.5" marker-end="url(#arrowCyan)"/>',
         '<text x="605" y="140" fill="#38bdf8" font-family="sans-serif" font-size="11">HTTP Request</text>',
         '<line x1="710" y1="210" x2="585" y2="210" stroke="#34d399" stroke-width="2.5" marker-end="url(#arrowGreen)"/>',
         '<text x="600" y="200" fill="#34d399" font-family="sans-serif" font-size="11">HTML/JSON Resp</text>',
         box(40, 300, 880, 180, "4. Semantic HTML5 Document Structure", [
             "&lt;header&gt; + &lt;nav&gt;   -&gt; Site branding and keyboard-accessible primary navigation",
             "&lt;main&gt;            -&gt; Primary landmark (&lt;article&gt;, &lt;section&gt;, &lt;form&gt;)",
             "&lt;aside&gt;           -&gt; Complementary sidebar, metadata, or related references",
             "&lt;footer&gt;          -&gt; Legal notice, contact metadata, and secondary links",
             "Validation        -&gt; W3C HTML Validator + ARIA landmarks for screen readers"
         ], "#f59e0b", "#172033")
     ])),
    ("fig-02-01-css-box-flexbox-grid-layout.svg", "2.1", "CSS Box Model, Flexbox, and CSS Grid Architecture",
     "Comparing content/padding/border/margin sizing with 1D Flexbox and 2D CSS Grid layout engines",
     "\n  ".join([
         box(40, 105, 280, 260, "CSS Box Model (border-box)", ["", "", "", ""], "#f59e0b"),
         '<rect x="65" y="148" width="230" height="195" rx="6" fill="#334155" stroke="#f59e0b" stroke-dasharray="5,4"/>',
         '<text x="75" y="166" fill="#fcd34d" font-family="monospace" font-size="11">margin</text>',
         '<rect x="90" y="176" width="180" height="145" rx="6" fill="#1e3a5f" stroke="#38bdf8" stroke-width="2"/>',
         '<text x="100" y="194" fill="#7dd3fc" font-family="monospace" font-size="11">border</text>',
         '<rect x="115" y="204" width="130" height="95" rx="6" fill="#064e3b" stroke="#34d399"/>',
         '<text x="125" y="222" fill="#6ee7b7" font-family="monospace" font-size="11">padding</text>',
         '<rect x="135" y="232" width="90" height="48" rx="4" fill="#0f172a" stroke="#e2e8f0"/>',
         '<text x="150" y="261" fill="#f8fafc" font-family="monospace" font-size="12">content</text>',
         box(350, 105, 275, 260, "Flexbox (1D Axis)", ["display: flex;", "flex-direction: row;", "justify-content: space-between;", "align-items: center;", "gap: 1rem;", "Ideal: Navbars, toolbars,", "cards in a single axis"], "#38bdf8"),
         box(650, 105, 270, 260, "CSS Grid (2D Tracks)", ["display: grid;", "grid-template-columns:", "  repeat(auto-fit,", "  minmax(240px, 1fr));", "gap: 1.5rem;", "Ideal: Page shells,", "dashboards, catalogs"], "#34d399"),
         box(40, 390, 880, 95, "Responsive Breakpoints &amp; WCAG 2.2 Accessibility", [
             "Mobile-first @media (min-width: 768px / 1024px) + @container queries for modular components",
             "WCAG 2.2 AA contrast &gt;= 4.5:1 (normal text), &gt;= 3:1 (large text), visible :focus-visible rings"
         ], "#a78bfa", "#172033")
     ])),
    ("fig-03-01-dom-tree-event-bubbling.svg", "3.1", "DOM Tree, Event Delegation, and Client Storage",
     "Capture/bubble event propagation, safe textContent updates, and Web Storage persistence",
     "\n  ".join([
         box(40, 110, 420, 370, "DOM Tree &amp; Event Delegation", [
             "document", "  +-- &lt;main id='app'&gt;", "        +-- &lt;ul id='task-list'&gt;  &lt;-- Single Listener",
             "              |-- &lt;li data-id='1'&gt; [Delete]", "              |-- &lt;li data-id='2'&gt; [Delete]",
             "              +-- &lt;li data-id='3'&gt; [Delete]", "",
             "1. Capture Phase: document -&gt; ul -&gt; button", "2. Target Phase : button receives click",
             "3. Bubble Phase : button -&gt; ul handles e.target", "",
             "Safe DOM Rule: Use element.textContent instead", "of raw innerHTML for user-supplied strings."
         ], "#38bdf8"),
         box(500, 110, 420, 175, "ES2025+ Data Pipeline", [
             "const active = tasks", "  .filter(t =&gt; !t.done)", "  .map(({ id, title }) =&gt; ({ id, title }));",
             "", "Immutability: spread [...tasks, newTask]", "Strict equality: === and !== everywhere"
         ], "#34d399"),
         box(500, 305, 420, 175, "Browser Web Storage", [
             "localStorage   : Persists across browser restarts", "sessionStorage : Cleared when tab closes",
             "JSON.stringify / JSON.parse serialization", "Limit ~5 MB per origin; keep sensitive session",
             "tokens in HttpOnly cookies when possible."
         ], "#f59e0b")
     ])),
    ("fig-04-01-js-event-loop-async-fetch.svg", "4.1", "JavaScript Event Loop, Promises, and Fetch API",
     "Single-threaded call stack, Web APIs, microtask priority, and CORS-aware async/await requests",
     "\n  ".join([
         box(40, 110, 220, 170, "Call Stack (LIFO)", ["main()", "loadUsers()", "fetch('/api/users')", "Synchronous frames"], "#38bdf8"),
         box(340, 110, 260, 170, "Browser Web APIs", ["Fetch / Network I/O", "setTimeout / Timers", "DOM Event Listeners", "Runs off main thread"], "#a78bfa"),
         box(680, 110, 240, 170, "Queues (Priority)", ["1. Microtask Queue:", "   Promise.then / await", "2. Macrotask Queue:", "   setTimeout / I/O"], "#f59e0b"),
         '<line x1="260" y1="185" x2="340" y2="185" stroke="#38bdf8" stroke-width="2.5" marker-end="url(#arrowCyan)"/>',
         '<line x1="600" y1="185" x2="680" y2="185" stroke="#a78bfa" stroke-width="2.5" marker-end="url(#arrowPurple)"/>',
         '<path d="M 800 280 L 800 320 L 150 320 L 150 280" fill="none" stroke="#34d399" stroke-width="2.5" marker-end="url(#arrowGreen)"/>',
         '<text x="360" y="312" fill="#34d399" font-family="sans-serif" font-size="12" font-weight="700">Event Loop: Drain Microtasks first when Call Stack is empty</text>',
         box(40, 345, 880, 140, "Resilient Fetch Pattern (Always Check response.ok)", [
             "const res = await fetch(url, { signal: controller.signal });",
             "if (!res.ok) throw new Error(`HTTP ${res.status}`);",
             "const data = await res.json(); // CORS headers required for cross-origin APIs"
         ], "#34d399", "#172033")
     ])),
    ("fig-05-01-react-component-tree-data-flow.svg", "5.1", "React 19 Component Tree &amp; Unidirectional Data Flow",
     "Vite 8 dev pipeline, declarative JSX composition, top-down props, and bottom-up callback events",
     "\n  ".join([
         box(340, 100, 280, 95, "App (Root Component)", ["State: courses[], query", "Passes props down -&gt;"], "#38bdf8"),
         box(60, 245, 250, 105, "Navbar", ["props: { title, count }", "Pure presentation", "Semantic &lt;nav&gt;"], "#34d399"),
         box(355, 245, 250, 105, "SearchBar", ["props: { query, onChange }", "Calls onChange(val) up", "Controlled input"], "#f59e0b"),
         box(650, 245, 250, 105, "CourseGrid", ["props: { items }", "items.map(c =&gt;", "  &lt;CourseCard key={c.id}/&gt;)"], "#a78bfa"),
         '<line x1="420" y1="195" x2="185" y2="245" stroke="#38bdf8" stroke-width="2" marker-end="url(#arrowCyan)"/>',
         '<line x1="480" y1="195" x2="480" y2="245" stroke="#38bdf8" stroke-width="2" marker-end="url(#arrowCyan)"/>',
         '<line x1="540" y1="195" x2="775" y2="245" stroke="#38bdf8" stroke-width="2" marker-end="url(#arrowCyan)"/>',
         '<line x1="510" y1="245" x2="510" y2="195" stroke="#f59e0b" stroke-width="2" stroke-dasharray="4,3" marker-end="url(#arrowAmber)"/>',
         box(40, 385, 880, 100, "React 19.3 + Vite 8 Build Pipeline", [
             "JSX / TSX -&gt; Vite ESM HMR (&lt;50ms dev updates) -&gt; React Fiber Reconciliation -&gt; Minimal DOM Commits",
             "React 19.3 highlights: Actions, use() API, ref as prop, stable &lt;ViewTransition&gt;, Fragment Refs"
         ], "#38bdf8", "#172033")
     ])),
    ("fig-06-01-react-hooks-lifecycle-router.svg", "6.1", "React Hooks Lifecycle, Actions, and Client-Side Routing",
     "State updates, effect synchronization with cleanup, React 19 form Actions, and React Router",
     "\n  ".join([
         box(40, 105, 270, 210, "1. Render &amp; State", ["useState(initialValue)", "Immutable updates only:", "setItems(prev =&gt; [...prev, x])", "", "React 19 Actions:", "useActionState(fn, init)", "useOptimistic(state)"], "#38bdf8"),
         box(345, 105, 270, 210, "2. Effects &amp; Cleanup", ["useEffect(() =&gt; {", "  const ctrl = new AbortController();", "  fetchData(ctrl.signal);", "  return () =&gt; ctrl.abort();", "}, [dependency]);", "", "Prevents race conditions"], "#34d399"),
         box(650, 105, 270, 210, "3. Routing &amp; Styling", ["&lt;BrowserRouter&gt;", "  &lt;Routes&gt;", "    &lt;Route path='/' /&gt;", "    &lt;Route path='/items/:id' /&gt;", "  &lt;/Routes&gt;", "&lt;/BrowserRouter&gt;", "CSS Modules: scoped hashes"], "#f59e0b"),
         '<line x1="310" y1="210" x2="345" y2="210" stroke="#38bdf8" stroke-width="2.5" marker-end="url(#arrowCyan)"/>',
         '<line x1="615" y1="210" x2="650" y2="210" stroke="#34d399" stroke-width="2.5" marker-end="url(#arrowGreen)"/>',
         box(40, 345, 880, 140, "React 19.3 View Transitions &amp; Data Reading", [
             "&lt;ViewTransition&gt; animates route/layout updates wrapped in startTransition or &lt;Suspense&gt;",
             "use(promiseOrContext) suspends cleanly with &lt;Suspense fallback={...}&gt; and Error Boundaries",
             "SPA Fallback Requirement: Nginx try_files $uri /index.html; for direct deep-link reloads"
         ], "#a78bfa", "#172033")
     ])),
    ("fig-07-01-react-context-reducer-architecture.svg", "7.1", "Context API, useReducer, and Custom Hook Architecture",
     "Avoiding prop drilling with centralized state reducers, reusable hooks, and WCAG 2.2 controls",
     "\n  ".join([
         box(40, 110, 260, 195, "Provider Layer", ["&lt;AppProvider&gt;", "  useReducer(reducer, init)", "  useLocalStorage('prefs')", "  Exposes { state, dispatch }", "&lt;/AppProvider&gt;"], "#a78bfa"),
         box(350, 110, 260, 195, "Pure Reducer", ["(state, action) =&gt; nextState", "switch (action.type):", "  case 'ADD_ITEM': ...", "  case 'TOGGLE_THEME': ...", "Deterministic &amp; testable"], "#38bdf8"),
         box(660, 110, 260, 195, "Consumer Components", ["const { state, dispatch }", "  = useAppContext();", "No intermediate prop", "drilling across 4+ levels", "ARIA live announcements"], "#34d399"),
         '<line x1="300" y1="185" x2="350" y2="185" stroke="#a78bfa" stroke-width="2.5" marker-end="url(#arrowPurple)"/>',
         '<line x1="610" y1="185" x2="660" y2="185" stroke="#38bdf8" stroke-width="2.5" marker-end="url(#arrowCyan)"/>',
         '<path d="M 790 305 L 790 340 L 170 340 L 170 305" fill="none" stroke="#f59e0b" stroke-width="2.5" marker-end="url(#arrowAmber)"/>',
         '<text x="385" y="332" fill="#f59e0b" font-family="sans-serif" font-size="12" font-weight="700">dispatch({ type, payload }) triggers state transition</text>',
         box(40, 365, 880, 120, "Interface Quality &amp; Performance Checklist", [
             "Keyboard operability (Tab, Enter, Escape, focus trap in modals) + semantic ARIA roles",
             "Core Web Vitals: LCP &lt; 2.5s, INP &lt; 200ms, CLS &lt; 0.1; code-split routes via React.lazy"
         ], "#34d399", "#172033")
     ])),
    ("fig-08-01-nodejs-libuv-architecture.svg", "8.1", "Node.js 26 LTS Runtime &amp; libuv Non-Blocking Architecture",
     "V8 JavaScript engine, single-threaded event loop, libuv thread pool, and async I/O",
     "\n  ".join([
         box(40, 110, 260, 185, "JS Application Layer", ["ESM ('type': 'module')", "node:http, node:fs/promises", "Built-in Temporal &amp; fetch()", "process.env configuration"], "#38bdf8"),
         box(350, 110, 260, 185, "V8 Engine + C++ Bindings", ["JIT Compilation (TurboFan)", "Memory Heap &amp; GC", "Node-API native bridge", "Executes JS callbacks"], "#a78bfa"),
         box(660, 110, 260, 185, "libuv Event Loop", ["OS Async Network I/O", "(epoll / kqueue / IOCP)", "Worker Thread Pool (4+)", "File I/O, DNS, Crypto"], "#34d399"),
         '<line x1="300" y1="200" x2="350" y2="200" stroke="#38bdf8" stroke-width="2.5" marker-end="url(#arrowCyan)"/>',
         '<line x1="610" y1="200" x2="660" y2="200" stroke="#a78bfa" stroke-width="2.5" marker-end="url(#arrowPurple)"/>',
         box(40, 330, 880, 155, "Why Non-Blocking I/O Scales for Web APIs", [
             "1. Client request arrives -&gt; Node registers async DB/file call -&gt; Event loop immediately serves next request",
             "2. Avoid blocking CPU-heavy loops on the main thread (offload to worker_threads or background queues)",
             "3. Node.js 26 LTS (Lithium): Undici 8 fetch(), native Temporal API, active security support through 2029"
         ], "#f59e0b", "#172033")
     ])),
    ("fig-09-01-express-vs-hapi-request-lifecycle.svg", "9.1", "REST API Architecture: Express.js 5 vs. Hapi.js 21",
     "Comparing Express middleware pipelines with Hapi configuration-centric request lifecycles",
     "\n  ".join([
         box(40, 105, 420, 240, "Express.js 5 (Middleware Pipeline)", [
             "Incoming HTTP Request", "  -&gt; helmet() / cors() / express.json()",
             "  -&gt; Router match: app.get('/api/*splat')", "  -&gt; async (req, res) =&gt; { ... }",
             "     (v5 auto-forwards rejected Promises!)", "  -&gt; Error Middleware (err, req, res, next)",
             "Strength: Minimalist, huge npm ecosystem"
         ], "#38bdf8"),
         box(500, 105, 420, 240, "Hapi.js 21 (Configuration Lifecycle)", [
             "Incoming HTTP Request", "  -&gt; onRequest -&gt; Route Match",
             "  -&gt; Auth -&gt; Joi Payload/Param Validation", "  -&gt; Pre-handlers -&gt; handler(request, h)",
             "  -&gt; h.response(data).code(201)", "  -&gt; onPreResponse (@hapi/boom errors)",
             "Strength: Batteries-included, strict contracts"
         ], "#34d399"),
         box(40, 370, 880, 115, "Shared RESTful API Design Principles", [
             "Noun-based plural URIs (/api/v1/products/:id) | Standard verbs (GET, POST, PUT/PATCH, DELETE)",
             "Accurate HTTP status codes: 200 OK, 201 Created, 204 No Content, 400 Bad Request, 401/403, 404, 409, 500"
         ], "#f59e0b", "#172033")
     ])),
    ("fig-10-01-api-security-validation-pipeline.svg", "10.1", "API Validation, Authentication, and Defense-in-Depth",
     "Request filtering from TLS termination through CORS, rate limiting, Joi validation, and RBAC",
     "\n  ".join([
         box(35, 115, 165, 165, "1. Edge / CORS", ["Origin Allowlist", "Rate Limiter", "Helmet Headers", "TLS 1.3 Only"], "#38bdf8"),
         box(225, 115, 175, 165, "2. AuthN / JWT", ["Bearer Token or", "HttpOnly Cookie", "Verify Signature", "Check Expiry"], "#a78bfa"),
         box(425, 115, 185, 165, "3. Joi Validation", ["params / query /", "payload schemas", "Strip unknown keys", "Reject 400 early"], "#f59e0b"),
         box(635, 115, 290, 165, "4. Controller &amp; Errors", ["Business Logic &amp; RBAC", "Parameterized SQL / Sanitized Mongo", "Argon2id / bcrypt salted digests", "@hapi/boom / centralized 500 mask"], "#34d399"),
         '<line x1="200" y1="195" x2="225" y2="195" stroke="#38bdf8" stroke-width="2.5" marker-end="url(#arrowCyan)"/>',
         '<line x1="400" y1="195" x2="425" y2="195" stroke="#a78bfa" stroke-width="2.5" marker-end="url(#arrowPurple)"/>',
         '<line x1="610" y1="195" x2="635" y2="195" stroke="#f59e0b" stroke-width="2.5" marker-end="url(#arrowAmber)"/>',
         box(35, 320, 890, 160, "API Hardening Checklist", [
             "Mask internal stack traces and database errors in production responses",
             "Pair explicit CORS origin allowlists with credentialed browser requests",
             "Verify resource ownership on every read, update, and delete handler"
         ], "#ef4444", "#172033")
     ])),
    ("fig-11-01-er-relational-schema-mysql.svg", "11.1", "Relational ER Schema &amp; MySQL 8.4 / MariaDB Integration",
     "Normalized 3NF tables with primary/foreign keys, junction table, and parameterized mysql2 pool",
     "\n  ".join([
         box(40, 105, 235, 175, "users (PK: id)", ["id INT AUTO_INCREMENT PK", "email VARCHAR(255) UNIQUE", "auth_digest VARCHAR(255)", "role ENUM('user','admin')", "created_at TIMESTAMP"], "#38bdf8"),
         box(360, 105, 240, 175, "orders (PK: id)", ["id INT AUTO_INCREMENT PK", "user_id INT FK -&gt; users.id", "status VARCHAR(32)", "total_cents INT NOT NULL", "created_at TIMESTAMP"], "#34d399"),
         box(685, 105, 235, 175, "products (PK: id)", ["id INT AUTO_INCREMENT PK", "sku VARCHAR(64) UNIQUE", "name VARCHAR(160)", "price_cents INT NOT NULL", "stock_qty INT DEFAULT 0"], "#f59e0b"),
         '<line x1="275" y1="180" x2="360" y2="180" stroke="#38bdf8" stroke-width="2.5" marker-end="url(#arrowCyan)"/>',
         '<text x="295" y="170" fill="#38bdf8" font-family="monospace" font-size="12">1 : N</text>',
         box(360, 315, 560, 165, "order_items (M:N Junction) + ACID Transaction Pattern", [
             "order_id INT FK -&gt; orders.id | product_id INT FK -&gt; products.id | qty INT",
             "Parameterized Query: pool.execute('SELECT * FROM users WHERE email = ?', [email])",
             "ACID Checkout: BEGIN -&gt; decrement stock -&gt; insert order + items -&gt; COMMIT (or ROLLBACK)"
         ], "#a78bfa", "#172033"),
         '<line x1="480" y1="280" x2="480" y2="315" stroke="#34d399" stroke-width="2" marker-end="url(#arrowGreen)"/>',
         '<line x1="800" y1="280" x2="800" y2="315" stroke="#f59e0b" stroke-width="2" marker-end="url(#arrowAmber)"/>'
     ])),
    ("fig-12-01-mongodb-embedding-vs-referencing.svg", "12.1", "MongoDB 8/9 Document Modeling: Embedding vs. Referencing",
     "Choosing denormalized subdocuments vs. ObjectId references with Mongoose 9 .populate()",
     "\n  ".join([
         box(40, 105, 420, 240, "Embedded Subdocuments (1:Few)", ["{", "  _id: ObjectId('67a...'),", "  name: 'Ada Lovelace',", "  addresses: [", "    { city: 'Commerce', state: 'TX' }", "  ]", "}", "Fast single-read locality; atomic doc updates"], "#34d399"),
         box(500, 105, 420, 240, "Referenced Documents (1:Many / M:N)", ["Order Document:", "{", "  _id: ObjectId('67b...'),", "  userId: ObjectId('67a...'), // ref: 'User'", "  items: [{ productId: ObjectId('67c...') }]", "}", "Query: Order.find().populate('userId')", "Avoids 16 MB BSON limit &amp; unbounded arrays"], "#38bdf8"),
         box(40, 370, 880, 115, "Mongoose 9 Security &amp; Performance Essentials", [
             "Create compound indexes on frequent filter + sort fields | Use lean() for read-only JSON responses",
             "Enable sanitizeFilter to strip untrusted operator keys from incoming query filters"
         ], "#f59e0b", "#172033")
     ])),
    ("fig-13-01-fullstack-react-api-db-dataflow.svg", "13.1", "Full-Stack React + API + Database &amp; Test Pyramid",
     "End-to-end TypeScript contracts, Vite proxy, automated server.inject() / Vitest verification",
     "\n  ".join([
         box(40, 110, 240, 175, "React 19 SPA (Vite 8)", ["TypeScript DTOs", "Fetch / Axios Client", "Optimistic UI Updates", "Vitest + RTL Tests"], "#38bdf8"),
         box(360, 110, 240, 175, "API Server (Node 26)", ["Express 5 or Hapi 21", "Joi Validation + JWT", "server.inject() /", "Supertest + node:test"], "#34d399"),
         box(680, 110, 240, 175, "Persistence Layer", ["MySQL 8.4 / MariaDB", "or MongoDB 8/9", "Isolated Test DB", "Automated Migrations"], "#f59e0b"),
         '<line x1="280" y1="175" x2="360" y2="175" stroke="#38bdf8" stroke-width="2.5" marker-end="url(#arrowCyan)"/>',
         '<line x1="360" y1="225" x2="280" y2="225" stroke="#34d399" stroke-width="2.5" marker-end="url(#arrowGreen)"/>',
         '<line x1="600" y1="175" x2="680" y2="175" stroke="#34d399" stroke-width="2.5" marker-end="url(#arrowGreen)"/>',
         '<line x1="680" y1="225" x2="600" y2="225" stroke="#f59e0b" stroke-width="2.5" marker-end="url(#arrowAmber)"/>',
         box(40, 325, 880, 155, "Development vs. Production Request Routing", [
             "Local Dev : Vite server.proxy forwards /api -&gt; http://localhost:4000 (eliminates dev CORS friction)",
             "Production: Nginx serves static React dist/ and reverse-proxies /api/ to Express/Hapi on localhost",
             "CI Gate   : Lint -&gt; TypeScript tsc --noEmit -&gt; API integration tests -&gt; Vite production build"
         ], "#a78bfa", "#172033")
     ])),
    ("fig-14-01-lemp-nginx-reverse-proxy-architecture.svg", "14.1", "Production LEMP + Node.js/React Hosting on Ubuntu LTS",
     "AWS EC2 + UFW + Nginx TLS/Certbot routing static React, PHP-FPM Unix sockets, and PM2 Node APIs",
     "\n  ".join([
         box(35, 115, 175, 195, "Internet &amp; TLS", ["HTTPS :443", "HTTP :80 -&gt; 301", "Certbot Let's", "Encrypt Auto-TLS", "EC2 Security Grp", "UFW Firewall"], "#38bdf8"),
         box(245, 115, 225, 195, "Nginx Web Server", ["/ -&gt; /srv/www/dist", "  try_files $uri", "  /index.html", "/api/ -&gt; proxy_pass", "  localhost:4000", "*.php -&gt; FastCGI sock"], "#34d399"),
         box(510, 100, 195, 100, "PM2 Node API", ["Express 5 / Hapi 21", "localhost:4000", "systemd auto-start"], "#f59e0b"),
         box(510, 220, 195, 100, "PHP 8.4/8.5 FPM", ["unix:/run/php/", "php8.4-fpm.sock", "Process Pool"], "#a78bfa"),
         box(740, 115, 190, 195, "Localhost DBs", ["Loopback Only!", "MySQL 8.4 /", "MariaDB 11.8 :3306", "MongoDB 8/9 :27017", "SSH Tunnel for", "Remote Admin"], "#ef4444"),
         '<line x1="210" y1="210" x2="245" y2="210" stroke="#38bdf8" stroke-width="2.5" marker-end="url(#arrowCyan)"/>',
         '<line x1="470" y1="160" x2="510" y2="150" stroke="#f59e0b" stroke-width="2.5" marker-end="url(#arrowAmber)"/>',
         '<line x1="470" y1="260" x2="510" y2="270" stroke="#a78bfa" stroke-width="2.5" marker-end="url(#arrowPurple)"/>',
         '<line x1="705" y1="155" x2="740" y2="175" stroke="#f59e0b" stroke-width="2.5" marker-end="url(#arrowAmber)"/>',
         '<line x1="705" y1="270" x2="740" y2="245" stroke="#a78bfa" stroke-width="2.5" marker-end="url(#arrowPurple)"/>',
         box(35, 345, 895, 135, "Ubuntu 24.04 / 26.04 LTS Server Hardening Rules", [
             "1. Keep database ports (3306, 27017) private to localhost; never expose them in cloud security groups",
             "2. Use SSH key-based authentication with 0400 key permissions and automated security updates",
             "3. Rotate Nginx access/error logs and schedule automated mysqldump / mongodump backups"
         ], "#38bdf8", "#172033")
     ])),
]


def generate_all():
    readme_lines = [
        "# Diagrams and Figures Index",
        "",
        "All architectural diagrams are original vector SVGs validated with `xml.etree.ElementTree` and synchronized 1-to-1 with chapter figure references.",
        "",
        "| Figure | Chapter | Title | File |",
        "|---|---|---|---|",
    ]
    for fname, fig_num, title, subtitle, body in DIAGRAMS:
        svg = svg_wrap(f"Figure {fig_num}: {title}", subtitle, body)
        ET.fromstring(svg)
        for out_dir in (CHARTS_DIR, DOCS_CHARTS_DIR):
            with open(os.path.join(out_dir, fname), "w", encoding="utf-8") as f:
                f.write(svg)
        clean_title = title.replace("&amp;", "&")
        ch = fig_num.split(".")[0]
        readme_lines.append(f"| Figure {fig_num} | Chapter {ch} | {clean_title} | `charts/{fname}` |")

    with open(os.path.join(ROOT, "diagrams", "README.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(readme_lines) + "\n")
    print(f"Generated and XML-validated {len(DIAGRAMS)} SVG diagrams.")


def write_cover_svg():
    cover_svg = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 2400" width="1600" height="2400">
  <defs>
    <linearGradient id="cbg" x1="0" y1="0" x2="0.8" y2="1">
      <stop offset="0%" stop-color="#0b132b"/>
      <stop offset="55%" stop-color="#132238"/>
      <stop offset="100%" stop-color="#090f1d"/>
    </linearGradient>
    <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#38bdf8"/>
      <stop offset="50%" stop-color="#34d399"/>
      <stop offset="100%" stop-color="#f59e0b"/>
    </linearGradient>
  </defs>
  <rect width="1600" height="2400" fill="url(#cbg)"/>
  <rect x="0" y="0" width="1600" height="22" fill="url(#accent)"/>
  <g opacity="0.14" stroke="#38bdf8" stroke-width="2" fill="none">
    <circle cx="800" cy="1380" r="460"/>
    <circle cx="800" cy="1380" r="340"/>
    <circle cx="800" cy="1380" r="220"/>
    <line x1="160" y1="1380" x2="1440" y2="1380"/>
    <line x1="800" y1="860" x2="800" y2="1900"/>
  </g>
  <text x="140" y="290" fill="#f8fafc" font-family="Helvetica Neue, Arial, sans-serif" font-size="112" font-weight="800">Web Programming</text>
  <text x="140" y="425" fill="#f8fafc" font-family="Helvetica Neue, Arial, sans-serif" font-size="112" font-weight="800">and Interface Design</text>
  <rect x="140" y="490" width="380" height="10" rx="5" fill="url(#accent)"/>
  <text x="140" y="575" fill="#7dd3fc" font-family="Helvetica Neue, Arial, sans-serif" font-size="44" font-weight="500">Full-Stack Architecture with React, Express,</text>
  <text x="140" y="635" fill="#7dd3fc" font-family="Helvetica Neue, Arial, sans-serif" font-size="44" font-weight="500">Hapi, MySQL, MongoDB, and LEMP</text>
  <g transform="translate(240, 860)">
    <rect x="0" y="0" width="1120" height="190" rx="22" fill="#162844" stroke="#38bdf8" stroke-width="5"/>
    <text x="60" y="82" fill="#38bdf8" font-family="Helvetica Neue, Arial, sans-serif" font-size="42" font-weight="700">FRONTEND &amp; INTERFACE LAYER</text>
    <text x="60" y="142" fill="#cbd5e1" font-family="Menlo, monospace" font-size="30">HTML5  |  CSS3 Grid/Flex  |  ES2025+  |  React 19.3 + Vite 8</text>
    <rect x="0" y="250" width="1120" height="190" rx="22" fill="#13303d" stroke="#34d399" stroke-width="5"/>
    <text x="60" y="332" fill="#34d399" font-family="Helvetica Neue, Arial, sans-serif" font-size="42" font-weight="700">API &amp; APPLICATION SERVERS</text>
    <text x="60" y="392" fill="#cbd5e1" font-family="Menlo, monospace" font-size="30">Node.js 26 LTS  |  Express.js 5  |  Hapi.js 21  |  Joi + JWT</text>
    <rect x="0" y="500" width="530" height="190" rx="22" fill="#2b2416" stroke="#f59e0b" stroke-width="5"/>
    <text x="50" y="582" fill="#f59e0b" font-family="Helvetica Neue, Arial, sans-serif" font-size="38" font-weight="700">RELATIONAL SQL</text>
    <text x="50" y="642" fill="#cbd5e1" font-family="Menlo, monospace" font-size="28">MySQL 8.4 / MariaDB</text>
    <rect x="590" y="500" width="530" height="190" rx="22" fill="#231c3a" stroke="#a78bfa" stroke-width="5"/>
    <text x="640" y="582" fill="#a78bfa" font-family="Helvetica Neue, Arial, sans-serif" font-size="38" font-weight="700">DOCUMENT NoSQL</text>
    <text x="640" y="642" fill="#cbd5e1" font-family="Menlo, monospace" font-size="28">MongoDB 8/9 + Mongoose</text>
    <rect x="0" y="750" width="1120" height="190" rx="22" fill="#1b263b" stroke="#94a3b8" stroke-width="5"/>
    <text x="60" y="832" fill="#f8fafc" font-family="Helvetica Neue, Arial, sans-serif" font-size="42" font-weight="700">PRODUCTION LEMP &amp; CLOUD HOSTING</text>
    <text x="60" y="892" fill="#cbd5e1" font-family="Menlo, monospace" font-size="30">Ubuntu LTS  |  Nginx TLS  |  PHP-FPM  |  PM2  |  AWS EC2</text>
  </g>
  <text x="800" y="2200" text-anchor="middle" fill="#f8fafc" font-family="Helvetica Neue, Arial, sans-serif" font-size="68" font-weight="600">Yau Ka Cheung</text>
  <rect x="0" y="2378" width="1600" height="22" fill="url(#accent)"/>
</svg>
'''
    cover_svg_path = os.path.join(LEANPUB_DIR, "_cover_tmp.svg")
    with open(cover_svg_path, "w", encoding="utf-8") as f:
        f.write(cover_svg)
    print(f"Wrote {cover_svg_path}")


if __name__ == "__main__":
    generate_all()
    write_cover_svg()
