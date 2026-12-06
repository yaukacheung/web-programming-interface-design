# Week 12 Lab: Relational Schema, MySQL 8.4 / MariaDB Pool & ACID Checkout

**Aligned Chapter:** [Chapter 11: Relational Databases: Entity-Relationship Modeling, MySQL 8.4, and MariaDB](../../chapters/11-relational-databases-mysql-mariadb.md)  
**Companion Lecture Slides:** [Week 12 Lecture Slides (PPTX)](../lectures/Week_12_Lecture.pptx)  
**Companion Lab Slides:** [Week 12 Lab Slides (PPTX)](Week_12_Lab.pptx)

## Learning Objectives

- Translate application domain requirements into normalized (1NF–3NF) Entity-Relationship (ER) schemas with primary and foreign keys.
- Write DDL and DML queries in **MySQL 8.4 LTS** and **MariaDB 11.8**, including `INNER`/`LEFT` joins, composite indexes, and ACID transactions.
- Connect Express.js 5 and Hapi.js 21 APIs to MySQL/MariaDB using `mysql2/promise` connection pools.
- Eliminate SQL injection completely using parameterized prepared statements.

## Architecture Overview

1. **ER & 3NF Schema:** users (PK: id) | orders (FK) | order_items M:N
2. **mysql2 Pool:** pool.execute(?) | Zero SQLi Risk | Composite Index
3. **ACID Engine:** BEGIN / FOR UPDATE | COMMIT/ROLLBACK | EXPLAIN Plans

## Hands-On Tasks

### Task 1: Workspace Setup & Toolchain Check
Create a clean `week-12` project folder and run the verification baseline:

```bash
mkdir -p week-12/src && cd week-12
npm install mysql2
mysql -u app_user -p app_db < schema.sql
# Verify EXPLAIN uses composite index (type=ref, never full table ALL)
```

### Task 2: Core Implementation
Implement the primary exercise for **Relational Schema, MySQL 8.4 / MariaDB Pool & ACID Checkout** using the worked patterns in Chapter 11: Relational Databases: Entity-Relationship Modeling, MySQL 8.4, and MariaDB (reference starter code in Slide 6–8 of `Week_12_Lab.pptx`).

### Task 3: Validation, Security & Edge-Case Testing
- Test invalid inputs, missing records (`404`), and empty UI states.
- Confirm zero uncaught exceptions in browser DevTools Console or server terminal logs.
- Verify keyboard accessibility (`Tab`, `Enter`, `Escape`) and WCAG 2.2 AA contrast for UI tasks.

### Task 4: Documentation & Repository Hygiene
- Add a concise `README.md` listing setup, run, and verification commands.
- Confirm `.gitignore` excludes `node_modules/` and `.env` before committing.
