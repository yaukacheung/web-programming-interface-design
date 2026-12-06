# Final Group Project Specification

**Weight:** 20% of Course Grade (3 Milestones across Weeks 9, 13, and 15)  
**Target Stack:** React 19 + Vite 8, Express.js 5 or Hapi.js 21 + Joi, MySQL 8.4/MariaDB or MongoDB 8/9 + Mongoose 9, Ubuntu LTS + Nginx + PM2

## Part 1: Architecture Proposal & Contracts (Due Week 9)

- Problem statement, target personas, and responsive UI wireframes (mobile + desktop).
- Normalized ER diagram (for MySQL/MariaDB) or embedded/referenced BSON schema diagram (for MongoDB).
- Complete REST API contract table (`GET`, `POST`, `PUT`/`PATCH`, `DELETE`, status codes, Joi payload schemas).
- Team Git repository initialized with branch protection and `.gitignore` (excluding `node_modules/` and `.env`).

## Part 2: Working Full-Stack Prototype (Due Week 13)

- Multi-page React 19 SPA with React Router, CSS Modules, loading/error states, and WCAG 2.2 AA contrast.
- Live Express.js 5 or Hapi.js 21 backend connected to MySQL/MariaDB (`mysql2/promise`) or MongoDB (`mongoose@9`).
- Server-side Joi validation (`stripUnknown: true`), structured `@hapi/boom` or centralized Express errors, and authentication (`bcrypt`/JWT).

## Part 3: Production Deployment, Testing & Live Demo (Due Week 15)

- Automated API tests (`server.inject()` or Supertest with `node:test`) and React UI tests (Vitest + RTL).
- Production deployment guide and Nginx server block serving React `dist/` (`try_files $uri $uri/ /index.html;`) and reverse-proxying `/api/` to PM2-managed Node.js (plus HTTPS/Certbot verification).
- Final technical report and live end-to-end team demonstration.
