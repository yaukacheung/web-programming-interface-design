# Chapter 11: Relational Databases: Entity-Relationship Modeling, MySQL 8.4, and MariaDB

## Learning Objectives

- Translate application domain requirements into normalized (1NF–3NF) Entity-Relationship (ER) schemas with primary and foreign keys.
- Write DDL and DML queries in **MySQL 8.4 LTS** and **MariaDB 11.8**, including `INNER`/`LEFT` joins, composite indexes, and ACID transactions.
- Connect Express.js 5 and Hapi.js 21 APIs to MySQL/MariaDB using `mysql2/promise` connection pools.
- Eliminate SQL injection completely using parameterized prepared statements.

## 11.1 Entity-Relationship Modeling and Normalization

Relational Database Management Systems (RDBMS) such as **MySQL 8.4 LTS** and **MariaDB 11.8** store data in structured tables linked by foreign key constraints. Designing a clean relational schema starts with an Entity-Relationship (ER) model identifying entities, attributes, and cardinalities:

- **One-to-Many (`1:N`):** One `user` places many `orders` (`orders.user_id` references `users.id`).
- **Many-to-Many (`M:N`):** An `order` contains many `products`, and a `product` appears in many `orders`, resolved through a junction table (`order_items`).

Normalizing through **Third Normal Form (3NF)** ensures atomic columns (1NF), no partial dependencies on composite keys (2NF), and no transitive non-key dependencies (3NF), preventing insert, update, and delete anomalies.

![Figure 11.1: Relational ER Schema and MySQL 8.4 / MariaDB Integration](../diagrams/charts/fig-11-01-er-relational-schema-mysql.svg)

*Figure 11.1: Relational ER Schema and MySQL 8.4 / MariaDB Integration*

## 11.2 SQL Schema Definition and Indexing

```sql
CREATE TABLE users (
  id INT AUTO_INCREMENT PRIMARY KEY,
  email VARCHAR(255) NOT NULL UNIQUE,
  password_hash VARCHAR(255) NOT NULL,
  role ENUM('user', 'admin') NOT NULL DEFAULT 'user',
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
) ENGINE=InnoDB;

CREATE TABLE products (
  id INT AUTO_INCREMENT PRIMARY KEY,
  sku VARCHAR(64) NOT NULL UNIQUE,
  name VARCHAR(160) NOT NULL,
  price_cents INT NOT NULL CHECK (price_cents > 0),
  stock_qty INT NOT NULL DEFAULT 0 CHECK (stock_qty >= 0)
) ENGINE=InnoDB;

CREATE TABLE orders (
  id INT AUTO_INCREMENT PRIMARY KEY,
  user_id INT NOT NULL,
  status VARCHAR(32) NOT NULL DEFAULT 'pending',
  total_cents INT NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  INDEX idx_orders_user_created (user_id, created_at),
  CONSTRAINT fk_orders_user FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE RESTRICT
) ENGINE=InnoDB;
```

## 11.3 Connecting Node.js APIs with `mysql2/promise`

Use a connection pool (`mysql.createPool`) so concurrent HTTP requests reuse warm TCP connections to MySQL or MariaDB. Always pass user input as bound parameters (`?`) to `pool.execute()`, never via template string concatenation.

```javascript
import mysql from "mysql2/promise";

export const pool = mysql.createPool({
  host: process.env.DB_HOST || "127.0.0.1",
  user: process.env.DB_USER,
  password: process.env.DB_PASSWORD,
  database: process.env.DB_NAME,
  waitForConnections: true,
  connectionLimit: 10,
});

export async function createOrderTransaction(userId, productId, qty) {
  const conn = await pool.getConnection();
  try {
    await conn.beginTransaction();
    const [rows] = await conn.execute(
      "SELECT price_cents, stock_qty FROM products WHERE id = ? FOR UPDATE",
      [productId]
    );
    if (rows.length === 0 || rows[0].stock_qty < qty) {
      throw new Error("Insufficient inventory");
    }
    const totalCents = rows[0].price_cents * qty;
    await conn.execute("UPDATE products SET stock_qty = stock_qty - ? WHERE id = ?", [qty, productId]);
    const [orderResult] = await conn.execute(
      "INSERT INTO orders (user_id, total_cents) VALUES (?, ?)",
      [userId, totalCents]
    );
    await conn.commit();
    return { orderId: orderResult.insertId, totalCents };
  } catch (err) {
    await conn.rollback();
    throw err;
  } finally {
    conn.release();
  }
}
```

## 11.4 Analyzing Query Plans with `EXPLAIN` and Avoiding N+1 Queries

Slow relational endpoints almost always trace back to missing indexes or **N+1 query loops** (running one query to fetch 50 orders, followed by 50 separate queries inside a `for` loop to load each order's line items). Replace N+1 loops with a single `JOIN` or `WHERE order_id IN (...)` query, and verify index usage with `EXPLAIN`:

```sql
EXPLAIN SELECT o.id, o.total_cents, u.email
FROM orders o
INNER JOIN users u ON u.id = o.user_id
WHERE o.user_id = 42
ORDER BY o.created_at DESC
LIMIT 20;
```

Confirm the `type` column reports `ref` or `range` (never `ALL` full table scan on large tables) and `key` matches your composite index `idx_orders_user_created`.

## 11.5 Schema Migrations and Operational Safety

Never modify production MySQL/MariaDB tables by running ad-hoc `ALTER TABLE` statements manually. Track every schema change in versioned SQL migration files (`001_init_users.sql`, `002_add_orders_index.sql`), test rollbacks in staging, and configure separate least-privilege database users (`app_rw` for API queries without `DROP`/`GRANT` privileges; `migrator` solely for schema deployments).

## 11.6 Complete Node.js MySQL CRUD Reference (`mysql2/promise`)

Every core SQL operation maps cleanly onto parameterized `pool.execute()` calls in Node.js:

```javascript
// CREATE (INSERT)
const [ins] = await pool.execute(
  "INSERT INTO products (sku, name, price_cents, stock_qty) VALUES (?, ?, ?, ?)",
  ["KB-2026", "Ergonomic Split Keyboard", 15900, 25]
);

// READ with WHERE, ORDER BY, and LIMIT/OFFSET
const [rows] = await pool.execute(
  "SELECT id, sku, name, price_cents FROM products WHERE price_cents >= ? ORDER BY price_cents ASC LIMIT ? OFFSET ?",
  [5000, 20, 0]
);

// UPDATE
const [upd] = await pool.execute(
  "UPDATE products SET price_cents = ? WHERE id = ?",
  [14900, ins.insertId]
);

// DELETE
const [del] = await pool.execute("DELETE FROM products WHERE id = ?", [ins.insertId]);
```

Always check `upd.affectedRows` and `del.affectedRows` to return HTTP `404 Not Found` when no matching row exists.

## 11.7 Relational Joins, Aggregations, and Connection Pool Tuning

Multi-table reporting relies on `INNER JOIN`, `LEFT JOIN`, `GROUP BY`, and `HAVING`. Use `LEFT JOIN` whenever parent records with zero matching child rows (such as products with zero orders) must still appear in the output:

```sql
SELECT
  p.sku,
  p.name,
  COALESCE(SUM(oi.qty), 0) AS units_sold,
  COALESCE(SUM(oi.qty * p.price_cents), 0) AS revenue_cents
FROM products p
LEFT JOIN order_items oi ON oi.product_id = p.id
GROUP BY p.id, p.sku, p.name
HAVING units_sold >= 0
ORDER BY revenue_cents DESC
LIMIT 25;
```

In production Node.js deployments, size `connectionLimit` conservatively (typically `10–20` per Node worker process) so clustered PM2 workers never exhaust MySQL's `max_connections` limit, and enable `enableKeepAlive: true` to prevent idle TCP timeouts across cloud firewalls.

![Figure 11.2: MySQL/MariaDB B-Tree Indexing & Eliminating N+1 Queries](../diagrams/charts/fig-11-02-mysql-explain-btree-index-vs-n-plus-1.svg)

*Figure 11.2: MySQL/MariaDB B-Tree Indexing & Eliminating N+1 Queries*

Figure 11.2 contrasts the two most common relational performance bottlenecks against their production fixes. Replacing per-row N+1 query loops with a single parameterized `JOIN` cuts network round-trips from 51 to 1, while adding a composite B-Tree index on `(user_id, created_at)` turns an `O(N)` full table scan (`EXPLAIN type = ALL`) into an `O(log N)` indexed seek (`type = ref`).

## Review Questions

1. How is a many-to-many (`M:N`) relationship represented in a relational database schema?
2. Why does storing monetary amounts as integer `price_cents` prevent floating-point rounding errors?
3. How do parameterized prepared statements (`pool.execute(..., [params])`) prevent SQL injection?
4. Explain the four ACID properties and why an e-commerce checkout requires `BEGIN`/`COMMIT`/`ROLLBACK`.
5. How does a composite index on `(user_id, created_at)` accelerate order history queries?
