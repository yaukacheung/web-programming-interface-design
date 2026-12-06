# Preface

Modern web engineering requires fluency across four tightly coupled layers: accessible user interfaces, structured API services, relational and document databases, and hardened Linux production servers. Too often, learners study these layers in isolation—building static pages without understanding how HTTP framing, reverse proxies, schema validation, and database indexing interact in production.

*Web Programming and Interface Design* bridges that gap through a unified, single-source architecture built on the current 2026 web stack:

- **Frontend and Interface Design:** Semantic HTML5, modern CSS3 (Flexbox, Grid, Container Queries, WCAG 2.2 accessibility), ES2025+ JavaScript, asynchronous Fetch patterns, and **React 19.3** with **Vite 8**.
- **API Servers:** **Node.js 26 LTS** paired with both **Express.js 5** (middleware pipelines with native async error forwarding and named wildcard routing) and **Hapi.js 21** (configuration-centric routing, Joi schema validation, `@hapi/boom` error handling, and `server.inject()` testing).
- **Databases:** Relational entity-relationship modeling and parameterized SQL queries on **MySQL 8.4 LTS / MariaDB 11.8**, alongside document modeling, aggregation pipelines, and query sanitization on **MongoDB 8/9** and **Mongoose 9**.
- **Server Hosting and Deployment:** Production Linux hosting with the **LEMP stack** (**Ubuntu 24.04 / 26.04 LTS**, **Nginx**, **MySQL/MariaDB/MongoDB**, and **PHP 8.4/8.5 with PHP-FPM**), combined with **PM2** Node.js process management, **Certbot** TLS automation, and **AWS EC2** firewall hardening.

Every chapter pairs conceptual architecture with original vector diagrams, production-ready code listings, and review questions, reinforced by hands-on labs that take an application from local semantic markup to a TLS-secured Linux server.

**Yau Ka Cheung**  
Copyright © 2026 Yau Ka Cheung. All rights reserved.
