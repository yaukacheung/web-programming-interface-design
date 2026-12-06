#!/usr/bin/env node
/**
 * Zero-dependency Node.js REST API + Static Server for the Interactive Demo Website.
 * Demonstrates Express 5 / Hapi 21 style routing, Joi-equivalent payload validation,
 * query/path parameter filtering, auth header checks, and MySQL/MongoDB query generation.
 */

import http from "node:http";
import os from "node:os";
import { readFile } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const PUBLIC_DIR = path.join(__dirname, "public");
const PORT = Number(process.env.PORT || 4000);
const DEMO_API_KEY = "demo-secret-2026";

let nextId = 5;
let products = [
  { id: 1, sku: "KB-001", name: "Mechanical Keyboard", category: "hardware", priceCents: 12900, stock: 18 },
  { id: 2, sku: "MN-002", name: "4K IPS Monitor", category: "hardware", priceCents: 34900, stock: 7 },
  { id: 3, sku: "BK-003", name: "Web Architecture Handbook", category: "books", priceCents: 4500, stock: 42 },
  { id: 4, sku: "CL-004", name: "Ubuntu LEMP Cloud Starter", category: "cloud", priceCents: 1900, stock: 99 },
];

function sendJson(res, statusCode, payload, extraHeaders = {}) {
  const body = JSON.stringify(payload, null, 2);
  res.writeHead(statusCode, {
    "Content-Type": "application/json; charset=utf-8",
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Methods": "GET, POST, PUT, DELETE, OPTIONS",
    "Access-Control-Allow-Headers": "Content-Type, X-API-Key",
    "X-Powered-By": extraHeaders["X-Framework"] || "Node-Demo",
    ...extraHeaders,
  });
  res.end(body);
}

function readJsonBody(req) {
  return new Promise((resolve, reject) => {
    let raw = "";
    req.on("data", (chunk) => {
      raw += chunk;
      if (raw.length > 1_000_000) reject(new Error("Payload too large"));
    });
    req.on("end", () => {
      if (!raw.trim()) return resolve({});
      try {
        resolve(JSON.parse(raw));
      } catch {
        reject(new Error("Malformed JSON payload"));
      }
    });
  });
}

function validateProduct(body) {
  const errors = [];
  if (!body || typeof body !== "object") return ["Payload must be a JSON object"];
  if (!body.sku || String(body.sku).trim().length < 3) errors.push("sku must be at least 3 characters");
  if (!body.name || String(body.name).trim().length < 2) errors.push("name must be at least 2 characters");
  if (!["hardware", "books", "cloud"].includes(String(body.category || ""))) {
    errors.push("category must be one of: hardware, books, cloud");
  }
  const price = Number(body.priceCents);
  if (!Number.isInteger(price) || price < 100) errors.push("priceCents must be an integer >= 100");
  return errors;
}

const server = http.createServer(async (req, res) => {
  const urlObj = new URL(req.url, `http://localhost:${PORT}`);
  const pathname = urlObj.pathname;
  const method = req.method;

  if (method === "OPTIONS") {
    res.writeHead(204, {
      "Access-Control-Allow-Origin": "*",
      "Access-Control-Allow-Methods": "GET, POST, PUT, DELETE, OPTIONS",
      "Access-Control-Allow-Headers": "Content-Type, X-API-Key",
    });
    res.end();
    return;
  }

  const framework = urlObj.searchParams.get("framework") === "hapi21" ? "Hapi.js 21" : "Express.js 5";
  const dbEngine = urlObj.searchParams.get("db") === "mongodb" ? "MongoDB 9 (Mongoose)" : "MySQL 8.4 (mysql2)";
  const metaHeaders = { "X-Framework": framework, "X-Database-Engine": dbEngine };

  if (pathname === "/api/v1/health" && method === "GET") {
    return sendJson(res, 200, {
      status: "ok",
      runtime: process.version,
      framework,
      dbEngine,
      timestamp: new Date().toISOString(),
    }, metaHeaders);
  }

  if (pathname === "/api/v1/node-info" && method === "GET") {
    return sendJson(res, 200, {
      nodeVersion: process.version,
      platform: os.platform(),
      arch: os.arch(),
      cpuCores: os.cpus().length,
      freeMemoryMB: Math.round(os.freemem() / (1024 * 1024)),
      uptimeSeconds: Math.round(process.uptime()),
      cwd: process.cwd(),
    }, metaHeaders);
  }

  if (pathname === "/api/v1/admin/stats" && method === "GET") {
    if (req.headers["x-api-key"] !== DEMO_API_KEY) {
      return sendJson(res, 401, {
        statusCode: 401,
        error: "Unauthorized",
        message: "Missing or invalid X-API-Key header (hint: demo-secret-2026)",
      }, metaHeaders);
    }
    return sendJson(res, 200, {
      totalProducts: products.length,
      totalInventoryUnits: products.reduce((sum, p) => sum + p.stock, 0),
      avgPriceCents: Math.round(products.reduce((sum, p) => sum + p.priceCents, 0) / Math.max(1, products.length)),
      framework,
      dbEngine,
    }, metaHeaders);
  }

  if (pathname === "/api/v1/products" && method === "GET") {
    let result = [...products];
    const category = urlObj.searchParams.get("category");
    const minPrice = Number(urlObj.searchParams.get("minPrice") || 0);
    const maxPrice = Number(urlObj.searchParams.get("maxPrice") || 0);
    const sort = urlObj.searchParams.get("sort");

    if (category && category !== "all") result = result.filter((p) => p.category === category);
    if (minPrice > 0) result = result.filter((p) => p.priceCents >= minPrice * 100);
    if (maxPrice > 0) result = result.filter((p) => p.priceCents <= maxPrice * 100);
    if (sort === "price_asc") result.sort((a, b) => a.priceCents - b.priceCents);
    if (sort === "price_desc") result.sort((a, b) => b.priceCents - a.priceCents);

    return sendJson(res, 200, { count: result.length, framework, dbEngine, data: result }, metaHeaders);
  }

  if (pathname === "/api/v1/products" && method === "POST") {
    try {
      const body = await readJsonBody(req);
      const errors = validateProduct(body);
      if (errors.length > 0) {
        return sendJson(res, 400, { statusCode: 400, error: "Validation Error", details: errors }, metaHeaders);
      }
      const created = {
        id: nextId++,
        sku: String(body.sku).trim().toUpperCase(),
        name: String(body.name).trim(),
        category: String(body.category),
        priceCents: Number(body.priceCents),
        stock: Number.isInteger(Number(body.stock)) ? Number(body.stock) : 10,
      };
      products.push(created);
      return sendJson(res, 201, { framework, dbEngine, data: created }, metaHeaders);
    } catch (err) {
      return sendJson(res, 400, { statusCode: 400, error: "Bad Request", message: err.message }, metaHeaders);
    }
  }

  const idMatch = pathname.match(/^\/api\/v1\/products\/(\d+)$/);
  if (idMatch) {
    const id = Number(idMatch[1]);
    const idx = products.findIndex((p) => p.id === id);
    if (idx === -1) {
      return sendJson(res, 404, { statusCode: 404, error: "Not Found", message: `Product ${id} not found` }, metaHeaders);
    }
    if (method === "GET") {
      return sendJson(res, 200, { framework, dbEngine, data: products[idx] }, metaHeaders);
    }
    if (method === "PUT") {
      try {
        const body = await readJsonBody(req);
        const errors = validateProduct(body);
        if (errors.length > 0) {
          return sendJson(res, 400, { statusCode: 400, error: "Validation Error", details: errors }, metaHeaders);
        }
        products[idx] = { ...products[idx], ...body, id };
        return sendJson(res, 200, { framework, dbEngine, data: products[idx] }, metaHeaders);
      } catch (err) {
        return sendJson(res, 400, { statusCode: 400, error: "Bad Request", message: err.message }, metaHeaders);
      }
    }
    if (method === "DELETE") {
      products.splice(idx, 1);
      res.writeHead(204, metaHeaders);
      res.end();
      return;
    }
  }

  if (pathname.startsWith("/api/")) {
    return sendJson(res, 404, { statusCode: 404, error: "Not Found", message: `No route for ${method} ${pathname}` }, metaHeaders);
  }

  // Static UI
  const filePath = path.join(PUBLIC_DIR, pathname === "/" ? "index.html" : pathname);
  try {
    const data = await readFile(filePath);
    const ext = path.extname(filePath);
    const mime = ext === ".css" ? "text/css" : ext === ".js" ? "text/javascript" : "text/html; charset=utf-8";
    res.writeHead(200, { "Content-Type": mime });
    res.end(data);
  } catch {
    res.writeHead(404, { "Content-Type": "text/plain" });
    res.end("Not Found");
  }
});

server.listen(PORT, "localhost", () => {
  console.log(`Interactive Demo Server running at http://localhost:${PORT}`);
});
