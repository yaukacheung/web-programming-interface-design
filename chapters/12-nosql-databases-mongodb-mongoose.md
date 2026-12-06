# Chapter 12: NoSQL Document Databases: MongoDB 8/9 and Mongoose 9

## Learning Objectives

- Compare relational (SQL) and document (NoSQL) data models across schema flexibility, joins, horizontal scaling, and transactional guarantees.
- Model application entities in **MongoDB 8.0 / 9.0** using embedded subdocuments versus `ObjectId` references.
- Build validated schemas, models, indexes, and CRUD services using **Mongoose 9** with Express.js 5 and Hapi.js 21.
- Prevent NoSQL operator injection using Mongoose query sanitization (`sanitizeFilter`) and Joi input validation.

## 12.1 Document Model, BSON, and SQL vs. NoSQL Trade-Offs

**MongoDB** (v8.0 LTS and v9.0 released in 2026) stores records as **BSON** (Binary JSON) documents grouped into collections. Each document carries an immutable `_id` primary key (defaulting to a 12-byte timestamped `ObjectId`) and can hold nested objects and arrays directly without rigid table migrations.

| Criterion | MySQL 8.4 / MariaDB 11.8 (SQL) | MongoDB 8.0 / 9.0 (NoSQL) |
|---|---|---|
| Data Unit | Normalized rows across tables | Hierarchical BSON documents in collections |
| Schema Enforcement | Strict DDL columns & constraints | Flexible; enforced via JSON Schema / Mongoose |
| Relationships | Foreign keys & multi-table `JOIN` | Embedding (1:Few) or `ObjectId` + `.populate()` / `$lookup` |
| Scaling Pattern | Vertical + read replicas | Native horizontal sharding & replica sets |
| Ideal Use Cases | Ledgers, ERP, complex relational reporting | Catalogs, CMS, IoT telemetry, rapid-iteration APIs |

![Figure 12.1: MongoDB 8/9 Document Modeling: Embedding vs. Referencing](../diagrams/charts/fig-12-01-mongodb-embedding-vs-referencing.svg)

*Figure 12.1: MongoDB 8/9 Document Modeling: Embedding vs. Referencing*

## 12.2 Embedding vs. Referencing and Mongoose 9

Design MongoDB schemas around **application access patterns**:

- **Embed** when child data is bounded (1:Few), always read together with the parent, and rarely queried independently (for example, shipping addresses inside a `User` document).
- **Reference** (`ObjectId` with `ref`) when child collections grow unbounded (1:Many or M:N, such as reviews, orders, or products) so individual documents never approach MongoDB's 16 MB BSON limit.

```javascript
import mongoose from "mongoose";

mongoose.set("sanitizeFilter", true);

const productSchema = new mongoose.Schema(
  {
    sku: { type: String, required: true, unique: true, trim: true },
    name: { type: String, required: true, trim: true },
    priceCents: { type: Number, required: true, min: 1 },
    tags: [{ type: String, lowercase: true }],
  },
  { timestamps: true }
);

productSchema.index({ name: "text", tags: 1 });

export const Product = mongoose.model("Product", productSchema);

export async function listProducts(tag) {
  const filter = tag ? { tags: String(tag) } : {};
  return Product.find(filter).sort({ createdAt: -1 }).lean();
}
```

### 12.2.1 Query Performance and Aggregation Pipelines

Using `.lean()` on read-only queries skips Mongoose document hydration and returns plain JavaScript objects, cutting memory overhead significantly. For multi-stage analytics—such as grouping revenue by category—use MongoDB's **Aggregation Pipeline** (`$match`, `$group`, `$sort`, `$project`) backed by compound indexes verified with `.explain("executionStats")`.

## 12.3 Aggregation Pipelines for Real-Time Analytics

When an API needs summary metrics—such as average price and inventory count per product category—execute a MongoDB Aggregation Pipeline inside the database engine rather than streaming thousands of documents into Node.js memory:

```javascript
export async function getCategorySummary() {
  return Product.aggregate([
    { $match: { priceCents: { $gt: 0 } } },
    {
      $group: {
        _id: "$category",
        productCount: { $sum: 1 },
        avgPriceCents: { $avg: "$priceCents" },
      },
    },
    { $sort: { productCount: -1 } },
  ]);
}
```

## 12.4 Connection Lifecycle, Timeouts, and Atlas vs. Self-Managed Hosting

Always configure explicit `serverSelectionTimeoutMS` and `maxPoolSize` options in `mongoose.connect(uri, options)` so failed database connections surface rapidly during startup rather than hanging requests for 30+ seconds. Whether hosting on managed **MongoDB Atlas** (with IP allowlists and SCRAM-SHA-256 credentials) or self-managed **MongoDB 8.0/9.0 on Ubuntu LTS**, enable authentication (`security.authorization: enabled` in `/etc/mongod.conf`) and restrict `net.bindIp` to loopback (`127.0.0.1`) unless peered over a private VPC.

## 12.5 Complete Node.js MongoDB & Mongoose CRUD Reference

Comparing native MongoDB query operators with Mongoose 9 model methods clarifies how filters, projections, updates, and deletions execute:

| Operation | Mongoose 9 Pattern | Notes |
|---|---|---|
| Create | `await Product.create({ sku, name, priceCents })` | Runs schema validators automatically |
| Read + Filter | `await Product.find({ priceCents: { $gte: 5000 } }).select("sku name priceCents").sort({ priceCents: 1 }).limit(20).lean()` | Uses projection and `.lean()` for speed |
| Update | `await Product.findByIdAndUpdate(id, { $set: { priceCents: 14900 } }, { new: true, runValidators: true })` | Always pass `runValidators: true` on updates |
| Delete | `await Product.findByIdAndDelete(id)` | Returns deleted doc or `null` (map `null` to HTTP `404`) |
| Index | `productSchema.index({ category: 1, priceCents: 1 })` | Eliminates collection scans (`COLLSCAN`) |

## 12.6 Multi-Document Transactions, Pagination, and Schema Validation

MongoDB 8/9 supports multi-document ACID transactions across replica sets (including MongoDB Atlas clusters) using `mongoose.startSession()`:

```javascript
export async function transferInventory(fromId, toId, qty) {
  const session = await mongoose.startSession();
  try {
    await session.withTransaction(async () => {
      const src = await Product.findOneAndUpdate(
        { _id: fromId, stock: { $gte: qty } },
        { $inc: { stock: -qty } },
        { new: true, session }
      );
      if (!src) throw new Error("Insufficient source inventory");
      await Product.updateOne({ _id: toId }, { $inc: { stock: qty } }, { session });
    });
  } finally {
    await session.endSession();
  }
}
```

### 12.6.1 Cursor-Based Pagination vs. `skip()`

On collections exceeding tens of thousands of documents, `Product.find().skip(50000).limit(20)` degrades linearly because MongoDB must scan and discard 50,000 index entries. Switch to **cursor-based (keyset) pagination** using an indexed `_id` or `createdAt` cursor (`Product.find({ _id: { $lt: lastSeenId } }).sort({ _id: -1 }).limit(20).lean()`) for constant-time `O(log N)` page loads at any depth.

![Figure 12.2: MongoDB Aggregation Pipeline & Cursor-Based Pagination](../diagrams/charts/fig-12-02-mongodb-aggregation-pipeline-cursor-pagination.svg)

*Figure 12.2: MongoDB Aggregation Pipeline & Cursor-Based Pagination*

Figure 12.2 shows how MongoDB executes server-side analytics and deep pagination efficiently. Placing `$match` at the front of an Aggregation Pipeline leverages indexes to discard irrelevant documents before `$group` and `$sort` compute summary metrics inside the database engine. For paginated feeds, cursor-based filtering (`_id < lastSeenId`) maintains `O(log N)` performance even on page 1,000, avoiding the linear degradation of `.skip()`.

## Review Questions

1. Under what data cardinality should you embed subdocuments instead of referencing separate collections in MongoDB?
2. What is the maximum BSON document size in MongoDB, and how does it influence schema design?
3. How does `mongoose.set("sanitizeFilter", true)` harden Mongoose 9 applications against operator injection?
4. Why does calling `.lean()` improve throughput on read-only REST `GET` endpoints?
5. When would an engineering team choose a hybrid persistence architecture combining both MySQL and MongoDB?
