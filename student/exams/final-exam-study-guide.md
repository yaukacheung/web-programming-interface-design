# Final Exam Study Guide (Week 16)

**Format:** 60 Multiple-Choice Questions (Cumulative, emphasis on Chapters 8–14; no lecture or lab during Week 16)  
**Coverage:** Chapters 1–14 (Weeks 1–15)

## Core Topics to Review

1. **Node.js 26 LTS (Ch. 8):** V8, libuv event loop & worker threads, non-blocking I/O, ES Modules (`node:`), `fs/promises`, `node:http`, `node:url`, `node:path`, `node:events`, `node:crypto`, streams/backpressure, `node:sqlite`, Permission Model.
2. **Express.js 5 & Hapi.js 21 (Ch. 9):** REST constraints, URI versioning, idempotency, Express 5 native async error forwarding & named `/*splat` routes, Hapi 21 lifecycle, plugins, `h` toolkit.
3. **Validation & API Security (Ch. 10):** Joi schemas (`stripUnknown`), `@hapi/boom`, Argon2id/bcrypt password hashing, JWT authentication, RBAC/BOLA prevention, CORS allowlists, Helmet, rate limiting (`429`).
4. **MySQL 8.4 / MariaDB 11.8 (Ch. 11):** ER modeling (1:N, M:N junction tables), 3NF normalization, SQL CRUD/JOINs, composite indexing, `EXPLAIN`, N+1 elimination, `mysql2/promise` parameterized queries, ACID transactions.
5. **MongoDB 8/9 & Mongoose 9 (Ch. 12):** BSON documents, embedding vs. referencing (`.populate()`), 16 MB limit, `.lean()`, Aggregation Pipeline, `sanitizeFilter`, cursor pagination, multi-document transactions.
6. **Full-Stack Testing & TypeScript (Ch. 13):** Vite `/api` proxy, shared TypeScript DTOs, Hapi `server.inject()`, Supertest, `node:test`, Vitest + React Testing Library, CI quality gates.
7. **LEMP & Cloud Hosting (Ch. 14):** AWS EC2 Security Groups, UFW, Ubuntu 24.04/26.04 LTS, Nginx static SPA `try_files`, `/api/` reverse proxy, PHP-FPM Unix sockets, PM2 + `systemd`, Certbot TLS, troubleshooting (`502`/`404`/`403`).
