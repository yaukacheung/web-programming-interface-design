# Lab 4: Dual-Persistence Data Layer with MySQL 8.4/MariaDB and MongoDB/Mongoose 9

## Objective

Connect Node.js REST APIs to both a normalized relational schema in **MySQL 8.4 / MariaDB 11.8** (`mysql2/promise`) and a document model in **MongoDB 8/9** (`mongoose@9`), verifying parameterized queries, ACID transactions, and query sanitization.

## Prerequisites

- Chapters 11–13
- Local or container instances of MySQL/MariaDB and MongoDB 8+

## Procedure

1. **Relational SQL Layer:** Execute the 3NF schema (`users`, `products`, `orders`, `order_items`) in MySQL/MariaDB. Implement a `mysql2/promise` connection pool with parameterized `pool.execute()` queries and a transactional checkout (`beginTransaction`, `FOR UPDATE`, `commit`/`rollback`).
2. **Document NoSQL Layer:** Define `User`, `Product`, and `Order` schemas in Mongoose 9 with `mongoose.set("sanitizeFilter", true)` enabled. Model user shipping addresses as embedded subdocuments and orders as `ObjectId` references populated with `.populate("userId")`.
3. **Full-Stack Verification & Automated Tests:** Connect the React 19 frontend through Vite's `/api` dev proxy and write automated API tests using Hapi `server.inject()` and `node:test`.

## Verification Checklist

- Concurrent checkout requests cannot oversell product inventory due to row-level locking and ACID rollback.
- MongoDB queries use `.lean()` on read endpoints and block untrusted `$` operator injection.
- `node --test` passes all API integration assertions with zero hanging handles.
