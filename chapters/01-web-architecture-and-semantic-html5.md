# Chapter 1: Web Architecture, HTTP, and Semantic HTML5

## Learning Objectives

- Explain how DNS, TCP/IP, UDP/QUIC, TLS 1.3, and HTTP/1.1 through HTTP/3 cooperate to deliver web resources.
- Deconstruct URLs, HTTP request methods, headers, and status code classes for client-server debugging.
- Author valid, accessible HTML5 documents using semantic landmarks, structured forms, and W3C validation.
- Configure a productive modern web development environment with VS Code, Git, Node.js 26 LTS, and browser DevTools.

## 1.1 Client-Server Architecture and Network Protocols

Every web application operates as a distributed system connecting a user agent (typically a browser) to one or more remote servers over the Internet protocol suite. When a user opens a web address with a scheme, host, path, query string, and client-side fragment (`#schedule`), the browser parses each component before initiating network transport.

### 1.1.1 DNS Resolution and Transport Layers

Before transmitting an HTTP request, the browser resolves the domain name to an IPv4 (`A` record) or IPv6 (`AAAA` record) address via the Domain Name System (DNS). Once the IP address is resolved, the client establishes a transport connection:

- **TCP (Transmission Control Protocol):** Provides ordered, reliable byte streams with congestion control and a three-way handshake (`SYN`, `SYN-ACK`, `ACK`). HTTP/1.1 and HTTP/2 run over TCP paired with TLS 1.3 encryption.
- **UDP and QUIC (HTTP/3):** Runs over UDP with built-in TLS 1.3 and independent multiplexed streams, eliminating TCP head-of-line blocking on lossy mobile and Wi-Fi networks.

![Figure 1.1: HTTP Request-Response Lifecycle and Web Architecture](../diagrams/charts/fig-01-01-http-request-response-lifecycle.svg)

*Figure 1.1: HTTP Request-Response Lifecycle and Web Architecture*

### 1.1.2 HTTP Request and Response Framing

HTTP is a stateless application-layer protocol. Each request carries a method (`GET`, `POST`, `PUT`, `PATCH`, `DELETE`, `OPTIONS`), a target path, headers (`Host`, `Accept`, `Authorization`, `Content-Type`), and an optional body. The server responds with a numeric status code grouped into five classes:

| Class | Range | Meaning | Common Examples |
|---|---|---|---|
| Informational | 100–199 | Request received; continuing | `101 Switching Protocols` |
| Success | 200–299 | Request succeeded | `200 OK`, `201 Created`, `204 No Content` |
| Redirection | 300–399 | Further client action needed | `301 Moved Permanently`, `304 Not Modified` |
| Client Error | 400–499 | Invalid or unauthorized request | `400 Bad Request`, `401 Unauthorized`, `403 Forbidden`, `404 Not Found` |
| Server Error | 500–599 | Server failed to fulfill valid request | `500 Internal Server Error`, `502 Bad Gateway`, `503 Service Unavailable` |

## 1.2 Semantic HTML5 and Document Structure

HTML5 defines the structural meaning of content rather than its visual appearance. Choosing semantic elements over generic `<div>` containers directly improves screen-reader navigation, keyboard usability, search engine indexing, and maintainability.

### 1.2.1 Landmark Elements and Accessible Forms

A well-formed HTML5 page declares `<!DOCTYPE html>`, sets the document language (`lang="en"`), includes a responsive viewport meta tag, and organizes content inside landmark tags (`<header>`, `<nav>`, `<main>`, `<article>`, `<section>`, `<aside>`, and `<footer>`).

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Developer Portfolio</title>
</head>
<body>
  <header>
    <h1>Ada Lovelace</h1>
    <nav aria-label="Primary">
      <a href="#projects">Projects</a>
      <a href="#contact">Contact</a>
    </nav>
  </header>

  <main>
    <section id="projects" aria-labelledby="projects-heading">
      <h2 id="projects-heading">Featured Projects</h2>
      <article>
        <h3>Analytical Engine Simulator</h3>
        <p>Interactive web visualization built with semantic HTML5 and modern CSS.</p>
      </article>
    </section>

    <section id="contact" aria-labelledby="contact-heading">
      <h2 id="contact-heading">Contact</h2>
      <form method="post">
        <label for="email">Email Address</label>
        <input id="email" name="email" type="email" required autocomplete="email" />
        <label for="message">Message</label>
        <textarea id="message" name="message" rows="4" required></textarea>
        <button type="submit">Send Message</button>
      </form>
    </section>
  </main>

  <footer>
    <p>&copy; 2026 Developer Portfolio</p>
  </footer>
</body>
</html>
```

### 1.2.2 Validation and Developer Tooling

Always validate markup against the W3C HTML Validator to catch unclosed tags, duplicate `id` attributes, missing `alt` descriptions, or orphaned `<label>` elements. In browser DevTools, the **Elements**, **Network**, and **Lighthouse** panels inspect the live DOM tree, HTTP headers, response timings, and accessibility score.

## 1.3 HTTP Caching, Compression, and Content Negotiation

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

![Figure 1.2: HTTP Caching, ETag Revalidation, and Compression Flow](../diagrams/charts/fig-01-02-http-caching-etag-compression.svg)

*Figure 1.2: HTTP Caching, ETag Revalidation, and Compression Flow*

Figure 1.2 illustrates how modern browsers and web servers avoid redundant network transfers. On a repeat visit, the browser checks `Cache-Control` first: fingerprinted static assets marked `immutable` load directly from disk with zero network round-trips, whereas `index.html` and dynamic JSON responses send an `If-None-Match` ETag header so the server can reply with a lightweight `304 Not Modified` when nothing changed. Whenever a fresh body is required, content negotiation (`Accept-Encoding: br, gzip`) compresses the payload before transmission.

## Review Questions

1. Why does HTTP/3 run over UDP (QUIC) instead of TCP, and what specific performance problem does it solve?
2. Which part of a URL is never transmitted to the web server in an HTTP request?
3. Explain the difference between HTTP status codes `401 Unauthorized` and `403 Forbidden`.
4. Why should forms pair every `<input>` with an explicit `<label for="...">` instead of relying solely on `placeholder` attributes?
5. What distinguishes semantic landmarks (`<main>`, `<nav>`, `<article>`) from generic `<div>` containers for assistive technologies?
