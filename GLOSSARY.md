# Glossary

- **ACID:** Atomicity, Consistency, Isolation, and Durability—the four transactional guarantees provided by InnoDB tables in MySQL and MariaDB.
- **BOLA / IDOR:** Broken Object Level Authorization (Insecure Direct Object Reference), occurring when an API fails to verify that the authenticated user owns the requested resource ID.
- **BSON:** Binary JSON, the binary-encoded document serialization format used internally by MongoDB.
- **CORS (Cross-Origin Resource Sharing):** HTTP header mechanism by which a server explicitly permits browser scripts on another origin to read API responses.
- **CSS Modules:** Build-time CSS scoping mechanism that rewrites class selectors into locally unique identifiers to prevent global style collisions.
- **DOM (Document Object Model):** In-memory tree representation of an HTML document exposed to JavaScript for querying, event handling, and updates.
- **Event Delegation:** Attaching a single event listener to a parent DOM node to handle events bubbling up from dynamically created child elements.
- **Express.js 5:** Minimalist Node.js web framework built on middleware pipelines, featuring native Promise rejection forwarding and hardened `path-to-regexp` v8 routing.
- **Hapi.js (`@hapi/hapi`):** Configuration-centric Node.js API framework with deterministic request lifecycles, native Joi validation integration, `@hapi/boom` errors, and `server.inject()` testing.
- **Joi:** Declarative JavaScript schema description and input validation library.
- **LEMP Stack:** Open-source Linux web hosting architecture combining **L**inux (Ubuntu LTS), **E**ngine-X (Nginx), **M**ySQL/MariaDB (or MongoDB), and **P**HP with PHP-FPM.
- **libuv:** Multi-platform C library supplying Node.js with its asynchronous event loop and worker thread pool.
- **Mongoose:** Object Data Modeling (ODM) library for MongoDB and Node.js providing schemas, validation, middleware hooks, and query sanitization.
- **PHP-FPM:** FastCGI Process Manager for PHP that maintains managed worker pools communicating with Nginx over local Unix domain sockets.
- **PM2:** Production Node.js process manager providing daemonization, log rotation, automatic crash restarts, and `systemd` boot integration.
- **React Actions:** React 19 async transition functions (`useActionState`, `useOptimistic`) that automatically coordinate pending states, errors, and optimistic UI updates.
- **Reverse Proxy:** Edge server (such as Nginx) that terminates client TLS connections and forwards dynamic `/api/` requests to internal application servers on localhost.
- **WCAG 2.2:** Web Content Accessibility Guidelines defining perceivable, operable, understandable, and robust accessibility standards for web interfaces.
