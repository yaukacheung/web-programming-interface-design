# Chapter 8: Node.js 26 LTS Runtime, Modules, Asynchronous I/O, and HTTP

## Learning Objectives

- Explain how the V8 JavaScript engine, libuv event loop, and worker thread pool enable non-blocking I/O in Node.js 26 LTS.
- Structure modern Node.js projects with ES Modules (`"type": "module"`), `node:` built-in specifiers, and environment configuration.
- Perform asynchronous filesystem operations with `node:fs/promises` and build a native JSON HTTP server using `node:http`.
- Leverage Node.js 26 LTS capabilities including built-in `fetch()` (Undici 8), `Temporal`, and `node:test`.

## 8.1 Node.js 26 LTS Architecture and the Event Loop

Node.js runs JavaScript outside the browser by pairing Google's **V8** JIT engine with **libuv**, a C library that implements a cross-platform asynchronous event loop (`epoll` on Linux, `kqueue` on macOS, `IOCP` on Windows) plus a thread pool for file I/O, DNS lookups, and cryptographic work.

In October 2026, **Node.js 26 ("Lithium")** entered Active Long Term Support (supported through April 2029), bringing the **Temporal** date/time API enabled by default, V8 14.6, Undici 8 powering built-in `fetch()`, and native TypeScript type-stripping support.

![Figure 8.1: Node.js 26 LTS Runtime and libuv Non-Blocking Architecture](../diagrams/charts/fig-08-01-nodejs-libuv-architecture.svg)

*Figure 8.1: Node.js 26 LTS Runtime and libuv Non-Blocking Architecture*

### 8.1.1 Non-Blocking I/O vs. CPU-Bound Work

Because JavaScript handlers execute on a single main thread, I/O-bound workloads (HTTP proxies, REST APIs, database queries) scale to thousands of concurrent connections with minimal memory overhead. Conversely, synchronous CPU-heavy loops or `fs.readFileSync()` inside a request handler block every other waiting client. Always use `async`/`await` with `node:fs/promises` and offload heavy compute to `node:worker_threads`.

## 8.2 ES Modules, Environment Configuration, and Native HTTP

Modern Node.js servers set `"type": "module"` in `package.json`, import built-ins with the explicit `node:` prefix, and load configuration from environment variables at startup.

```javascript
import http from "node:http";
import { appendFile } from "node:fs/promises";

const PORT = Number(process.env.PORT || 4000);

const server = http.createServer(async (req, res) => {
  const timestamp = Temporal.Now.instant().toString();
  await appendFile("access.log", `${timestamp} ${req.method} ${req.url}\n`);

  if (req.method === "GET" && req.url === "/health") {
    res.writeHead(200, { "Content-Type": "application/json" });
    res.end(JSON.stringify({ status: "ok", runtime: process.version }));
    return;
  }

  res.writeHead(404, { "Content-Type": "application/json" });
  res.end(JSON.stringify({ error: "Not Found" }));
});

server.listen(PORT, "localhost", () => {
  console.log(`Native HTTP server listening on port ${PORT}`);
});
```

## 8.3 Streams, Backpressure, and Graceful Shutdown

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

## 8.4 Core Built-In Modules: `node:url`, `node:path`, `node:os`, `node:events`, and `node:crypto`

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

## 8.6 Concurrency Scaling: `worker_threads` vs. Cluster Mode

Because Node.js runs JavaScript on a single event-loop thread per process, engineers use two complementary patterns when scaling beyond I/O-bound workloads on multi-core Ubuntu servers:

- **`node:worker_threads`:** Offload CPU-heavy tasks (PDF rendering, image resizing, bcrypt/Argon2 hashing bursts, cryptographic signing) to worker threads sharing the same process so the main HTTP event loop never stalls.
- **Process Clustering (`pm2 start -i max` or `node:cluster`):** Run one independent Node.js worker process per CPU core behind Nginx or the OS load balancer, multiplying request throughput linearly while isolating process crashes.

```javascript
import { Worker, isMainThread, parentPort, workerData } from "node:worker_threads";

export function runHeavyTask(input) {
  return new Promise((resolve, reject) => {
    const worker = new Worker(new URL(import.meta.url), { workerData: input });
    worker.on("message", resolve);
    worker.on("error", reject);
  });
}

if (!isMainThread) {
  const result = String(workerData).toUpperCase();
  parentPort.postMessage(result);
}
```

![Figure 8.2: Node.js Streams Backpressure, EventEmitter & Multi-Core Scaling](../diagrams/charts/fig-08-02-nodejs-streams-events-worker-threads.svg)

*Figure 8.2: Node.js Streams Backpressure, EventEmitter & Multi-Core Scaling*

Figure 8.2 highlights the three architectural tools that take a Node.js 26 LTS server from prototype to production resilience. Streaming `pipeline()` transfers large files with bounded memory via automatic backpressure; `node:` core modules provide zero-dependency URL parsing, pub/sub events, cryptography, and embedded SQLite; and `worker_threads` plus PM2 multi-core clustering prevent CPU spikes from stalling the main event loop.

## Review Questions

1. How does libuv enable a single-threaded Node.js server to handle thousands of simultaneous network sockets?
2. Why should production request handlers avoid `fs.readFileSync()` and CPU-intensive synchronous loops?
3. What advantages do ES Modules (`import`/`export`) with `node:` prefixes offer over legacy CommonJS (`require`)?
4. Why should secrets and database connection URIs live in environment variables excluded from version control rather than source code?
5. What major capabilities became standard in Node.js 26 LTS (Lithium)?
