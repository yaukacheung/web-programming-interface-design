# Chapter 4: Asynchronous JavaScript, JSON, AJAX, and the Fetch API

## Learning Objectives

- Trace execution order across the JavaScript call stack, Web APIs, microtask queue, and macrotask queue.
- Write resilient asynchronous workflows using Promises, `async`/`await`, `Promise.all`, and `AbortController`.
- Consume and produce JSON payloads via the Fetch API while properly handling non-2xx HTTP responses.
- Diagnose Cross-Origin Resource Sharing (CORS) preflight requests and browser same-origin restrictions.

## 4.1 The JavaScript Event Loop and Concurrency Model

JavaScript executes on a single main thread inside the browser. Long-running synchronous work freezes scrolling, clicks, and animations. To remain responsive, the runtime offloads network requests, timers, and I/O to browser Web APIs. When an asynchronous operation finishes, its callback is enqueued:

- **Microtask Queue (Higher Priority):** Promise reactions (`.then()`, `.catch()`, `await` continuations) and `queueMicrotask()`. The event loop drains the entire microtask queue before painting or running the next macrotask.
- **Macrotask Queue:** `setTimeout`, `setInterval`, DOM events, and I/O callbacks.

![Figure 4.1: JavaScript Event Loop, Promises, and Fetch API](../diagrams/charts/fig-04-01-js-event-loop-async-fetch.svg)

*Figure 4.1: JavaScript Event Loop, Promises, and Fetch API*

## 4.2 JSON Data Interchange and the Fetch API

JavaScript Object Notation (JSON) replaced verbose XML across most modern web APIs because it maps directly onto JavaScript primitives, arrays, and objects with lower byte overhead. Strict JSON requires double-quoted property names, disallows trailing commas, and omits functions or `undefined`.

### 4.2.1 Checking `response.ok` and Canceling Stale Requests

A frequent bug with `fetch()` is assuming that HTTP `404` or `500` responses reject the Promise. By specification, `fetch()` only rejects on network failures or aborted requests. Production code must always inspect `response.ok` and support cancellation via `AbortController` to prevent race conditions during live search filtering.

```javascript
async function fetchCatalog(query, signal) {
  const url = `/api/v1/courses?q=${encodeURIComponent(query)}`;
  const response = await fetch(url, {
    method: "GET",
    headers: { Accept: "application/json" },
    signal,
  });

  if (!response.ok) {
    throw new Error(`Request failed with HTTP ${response.status}`);
  }

  return response.json();
}
```

### 4.2.2 Parallel Requests with `Promise.all` and `Promise.allSettled`

When two API endpoints are independent—such as loading a user profile and recent notifications—initiate both Promises concurrently rather than awaiting them sequentially:

```javascript
const [profile, notifications] = await Promise.all([
  fetch("/api/v1/profile").then((r) => (r.ok ? r.json() : Promise.reject(r.status))),
  fetch("/api/v1/notifications").then((r) => (r.ok ? r.json() : Promise.reject(r.status))),
]);
```

## 4.3 Same-Origin Policy and CORS

Browsers enforce the Same-Origin Policy (SOP), where an origin is the tuple `(scheme, host, port)`. A frontend at `http://localhost:5173` requesting an API at `http://localhost:4000` is cross-origin. For requests carrying custom headers (such as `Authorization`) or JSON `POST`/`PUT`/`DELETE` bodies, the browser sends an automatic `OPTIONS` **preflight** request. The server must explicitly authorize the calling origin via `Access-Control-Allow-Origin` and `Access-Control-Allow-Methods` headers—a server-side configuration covered in detail in Chapter 10.

## 4.4 Retry Strategies, Timeouts, and `AbortSignal.timeout()`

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

## 4.6 Async Iteration, `Promise.race`, and Real-Time Transport Patterns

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

## 4.7 Structured API Client Wrapper with Interceptors and Error Normalization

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

![Figure 4.2: CORS Preflight Handshake & Real-Time Transport Selection](../diagrams/charts/fig-04-02-cors-preflight-retry-realtime-transports.svg)

*Figure 4.2: CORS Preflight Handshake & Real-Time Transport Selection*

Figure 4.2 breaks down two essential asynchronous networking mechanics. On the left, the CORS preflight handshake shows why cross-origin `POST`/`PUT`/`DELETE` requests trigger an automatic `OPTIONS` probe that the API server must answer with an explicit origin allowlist before the browser transmits the payload. On the right, the transport comparison clarifies when to use standard Fetch CRUD, unidirectional Server-Sent Events (SSE), or full-duplex WebSockets.

## Review Questions

1. In what order do synchronous logs, `setTimeout(..., 0)`, and resolved `Promise.resolve().then(...)` callbacks execute, and why?
2. Why does `fetch()` not enter a `catch` block automatically when an API returns `404 Not Found`?
3. How does `AbortController` eliminate out-of-order UI updates in a live search input?
4. Compare `Promise.all()` with `Promise.allSettled()` when fetching data from multiple independent microservices.
5. What triggers a browser CORS `OPTIONS` preflight request, and which side (client or server) must grant permission?
