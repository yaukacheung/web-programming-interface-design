# Web Programming and Interface Design

**Full-Stack Architecture with React, Express, Hapi, MySQL, MongoDB, and LEMP**

**Author:** Yau Ka Cheung  
**Copyright:** Copyright © 2026 Yau Ka Cheung. All rights reserved.

This repository is the single-source publishing workspace for *Web Programming and Interface Design*, powering three synchronized editions:

1. **Online Course Edition (`docs/`):** Prebuilt GitHub Pages HTML site with client-side search, 14 canonical chapters, original vector SVG diagrams, 16-week syllabus mapping, and 14 weekly hands-on lab guides with companion slide decks.
2. **Standalone Leanpub & Print Edition (`leanpub/`):** Commercial practitioner edition (EPUB 3.0, single-file Print HTML for PDF export, Markua `manuscript/`, and JPEG cover) with all course, semester, and syllabus dependencies stripped at build time.
3. **16-Week Course Portal (`student/` & `instructor/`):** Solution-free student repository (`student/`) paired with private instructor solutions, grading rubrics, and LMS CSV exam banks (`instructor/`, excluded via `.gitignore`).

## Book Structure

| Chapter | Title | Core Technologies |
|---|---|---|
| [Chapter 1](chapters/01-web-architecture-and-semantic-html5.md) | Web Architecture, HTTP, and Semantic HTML5 | DNS, TCP/UDP, HTTP/2–3, HTML5, W3C Validation |
| [Chapter 2](chapters/02-modern-css3-responsive-design.md) | Modern CSS3, Layout Systems, and Responsive Interface Design | Cascade, Box Model, Flexbox, Grid, Container Queries, WCAG 2.2 |
| [Chapter 3](chapters/03-javascript-es6-dom-client-storage.md) | Modern JavaScript (ES2025+), DOM Manipulation, and Client Storage | ES2025+, Event Delegation, Safe DOM, Web Storage |
| [Chapter 4](chapters/04-asynchronous-js-json-fetch.md) | Asynchronous JavaScript, JSON, AJAX, and the Fetch API | Event Loop, Promises, `async`/`await`, Fetch, CORS |
| [Chapter 5](chapters/05-react-fundamentals-vite-components.md) | React 19 Fundamentals: Vite, JSX, Components, and Props | React 19.3, Vite 8, JSX, Components, Props, Keys |
| [Chapter 6](chapters/06-react-hooks-routing-styling.md) | React Hooks, Lifecycle, Routing, and Modular Styling | `useState`, `useEffect`, Actions, `<ViewTransition>`, React Router, CSS Modules |
| [Chapter 7](chapters/07-advanced-react-ux-accessibility.md) | Advanced React Patterns, State Architecture, and Interface Accessibility | Context, `useReducer`, Custom Hooks, WCAG 2.2, Core Web Vitals |
| [Chapter 8](chapters/08-nodejs-runtime-modules-http.md) | Node.js 26 LTS Runtime, Modules, Asynchronous I/O, and HTTP | V8, libuv, ESM, `node:fs/promises`, `node:http`, `Temporal` |
| [Chapter 9](chapters/09-restful-apis-expressjs-and-hapijs.md) | RESTful API Architecture with Express.js 5 and Hapi.js 21 | REST, Express.js 5, Hapi.js 21, Lifecycle & Routing |
| [Chapter 10](chapters/10-api-validation-security-cors.md) | API Validation, Authentication, Security Hardening, and CORS | Joi, `@hapi/boom`, Argon2id/bcrypt, JWT, CORS, Helmet |
| [Chapter 11](chapters/11-relational-databases-mysql-mariadb.md) | Relational Databases: Entity-Relationship Modeling, MySQL 8.4, and MariaDB | ER Modeling, 3NF, MySQL 8.4, MariaDB 11.8, `mysql2/promise`, ACID |
| [Chapter 12](chapters/12-nosql-databases-mongodb-mongoose.md) | NoSQL Document Databases: MongoDB 8/9 and Mongoose 9 | BSON, Embedding vs Referencing, Mongoose 9, `sanitizeFilter` |
| [Chapter 13](chapters/13-fullstack-integration-testing-typescript.md) | Full-Stack React Integration, Automated Testing, and TypeScript | Vite Proxy, TypeScript DTOs, `server.inject()`, Supertest, Vitest |
| [Chapter 14](chapters/14-production-hosting-lemp-nginx-cloud.md) | Production Server Hosting: LEMP Stack, Nginx Reverse Proxy, PHP-FPM, and Cloud Deployment | Ubuntu 24.04/26.04 LTS, Nginx, MySQL/MariaDB/MongoDB, PHP-FPM, PM2, Certbot, AWS EC2 |

## Repository Guides & Interactive Demo

- [Preface](PREFACE.md)
- [16-Week Syllabus Mapping](SYLLABUS_MAPPING.md)
- [Diagrams and Figures Index](diagrams/README.md)
- [Appendix A: Developer Toolchain and LEMP Reference](appendices/appendix-a-dev-toolchain-and-lemp-cheatsheet.md)
- [Glossary](GLOSSARY.md)
- [References](REFERENCES.md)

The repository also includes a 5-tab **Interactive Demo Playground** (`demo-project/`, compiled into `docs/playground.html`) for experimenting live with React 19 component props, CSS Grid/Flexbox/selectors/animations, ES2025+ JavaScript, Node.js core modules, and Express 5 / Hapi 21 + MySQL / MongoDB API requests.

Build scripts live in `scripts/`, standalone Leanpub and Print artifacts in `leanpub/`, public student course packages in `student/`, and private instructor keys in `instructor/`.
