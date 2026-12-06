# Chapter 13: Full-Stack React Integration, Automated Testing, and TypeScript

## Learning Objectives

- Connect a React 19 frontend to Express.js 5 or Hapi.js 21 backends using Fetch/Axios, Vite dev proxies, and typed DTO contracts.
- Write fast automated API integration tests using Hapi `server.inject()`, Supertest (for Express), and Node's built-in `node:test` runner.
- Test React user flows and accessibility semantics with Vitest and React Testing Library (RTL).
- Share TypeScript interfaces across frontend and backend boundaries to catch contract drift at compile time.

## 13.1 Full-Stack Client-Server Integration

In local development, configuring a Vite proxy (`vite.config.ts`) forwards `/api` requests seamlessly to the local Express or Hapi server so browser requests stay same-origin without fighting development CORS errors:

```typescript
import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],
  server: {
    proxy: {
      "/api": {
        target: "http://localhost:4000",
        changeOrigin: true,
      },
    },
  },
});
```

### 13.1.1 Shared TypeScript Data Transfer Objects (DTOs)

Defining shared TypeScript interfaces ensures that field names (`priceCents`, `createdAt`) match identically between the React UI, API serializer, and database layer:

```typescript
export interface ProductDTO {
  id: string;
  sku: string;
  name: string;
  priceCents: number;
}

export async function fetchProducts(): Promise<ProductDTO[]> {
  const res = await fetch("/api/v1/products");
  if (!res.ok) throw new Error(`API error: ${res.status}`);
  const body: { data: ProductDTO[] } = await res.json();
  return body.data;
}
```

![Figure 13.1: Full-Stack React + API + Database and Test Pyramid](../diagrams/charts/fig-13-01-fullstack-react-api-db-dataflow.svg)

*Figure 13.1: Full-Stack React + API + Database and Test Pyramid*

## 13.2 Automated API Testing (`server.inject()` and `node:test`)

Hapi.js ships with `server.inject()`, which dispatches synthetic HTTP requests directly through the full Hapi lifecycle (routing, auth, Joi validation, handler, Boom errors) in memory without binding a network port:

```javascript
import { describe, it, before, after } from "node:test";
import assert from "node:assert/strict";
import { createServer } from "../src/server.js";

describe("Products API", () => {
  let server;

  before(async () => {
    server = await createServer();
    await server.initialize();
  });

  after(async () => {
    await server.stop();
  });

  it("returns 200 OK with product list", async () => {
    const res = await server.inject({ method: "GET", url: "/api/v1/products" });
    assert.equal(res.statusCode, 200);
    const body = JSON.parse(res.payload);
    assert.ok(Array.isArray(body.data));
  });

  it("rejects invalid payloads with 400 Bad Request", async () => {
    const res = await server.inject({
      method: "POST",
      url: "/api/v1/products",
      payload: { name: "" },
    });
    assert.equal(res.statusCode, 400);
  });
});
```

For Express.js 5 APIs, pair `node:test` or Vitest with **Supertest** (`request(app).get("/api/v1/products").expect(200)`), and for React components, test observable user behavior (`screen.getByRole("button", { name: /submit/i })`) using **Vitest** and **React Testing Library**.

## 13.3 React Component Testing with Vitest and React Testing Library

Testing implementation details (internal state names or CSS classes) makes tests brittle during refactors. Instead, query elements the same way users and screen readers do (`getByRole`, `getByLabelText`, `findByText`) and mock network boundaries cleanly:

```tsx
import { render, screen } from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { describe, it, expect, vi } from "vitest";
import { FeedbackForm } from "./FeedbackForm";

describe("FeedbackForm", () => {
  it("validates short input before posting", async () => {
    const user = userEvent.setup();
    const fetchSpy = vi.spyOn(globalThis, "fetch");

    render(<FeedbackForm />);
    await user.type(screen.getByLabelText(/feedback/i), "hi");
    await user.click(screen.getByRole("button", { name: /submit/i }));

    expect(await screen.findByRole("status")).toHaveTextContent(/at least 5 characters/i);
    expect(fetchSpy).not.toHaveBeenCalled();
  });
});
```

## 13.4 Continuous Integration (CI) Quality Gate

Automate a four-stage CI pipeline (for example, GitHub Actions) on every push and pull request:

1. **Static Analysis:** `npm run lint` and `npx tsc --noEmit` across both `client/` and `server/`.
2. **Backend Tests:** `node --test` executing Hapi `server.inject()` / Express Supertest suites against an ephemeral test database.
3. **Frontend Tests & Build:** `npx vitest run` followed by `npm run build` to verify Vite bundle generation with zero unresolved imports.
4. **Dependency Audit:** `npm audit --audit-level=high --omit=dev`.

## 13.5 End-to-End Environment Separation and Contract Verification

Full-stack deployments fail most often when frontend and backend environments drift apart. Keep configuration cleanly separated across three stages:

| Environment | Frontend Origin | API Base URL | Database Target |
|---|---|---|---|
| **Local Dev** | `http://localhost:5173` (Vite) | `/api` via Vite `server.proxy` | Local MySQL / MongoDB container |
| **CI Test** | Vitest JSDOM / `server.inject()` | In-memory dispatch (no open port) | Ephemeral isolated test database |
| **Production** | `https://example.com` (Nginx `dist/`) | `/api` via Nginx `proxy_pass` | Hardened localhost DB or Atlas VPC |

Verify both TypeScript compilation (`npx tsc --noEmit`) and production bundle output (`npm run build`) inside CI before pushing artifacts to the Ubuntu LEMP server.
![Figure 13.2: Four-Stage CI Quality Gate & Environment Parity](../diagrams/charts/fig-13-02-ci-quality-gate-dev-ci-prod-environments.svg)

*Figure 13.2: Four-Stage CI Quality Gate & Environment Parity*

Figure 13.2 outlines the four automated quality gates that run on every pull request before production deployment. Static TypeScript checking (`tsc --noEmit`) catches client-server DTO mismatches immediately, `server.inject()` / Supertest verifies backend HTTP contracts against an isolated database, Vitest + React Testing Library validates user-visible accessibility behavior, and `npm run build` + `npm audit` confirm a clean production bundle.

## Review Questions

1. How does configuring `server.proxy` in `vite.config.ts` simplify local full-stack development?
2. Why is `server.inject()` in Hapi.js faster and less flaky in CI pipelines than spawning a live TCP listener?
3. What advantage does React Testing Library's `getByRole()` query provide over querying CSS class names?
4. How do shared TypeScript interfaces reduce integration bugs between frontend and backend developers?
5. Why should automated integration tests run against an isolated test database rather than a shared development database?
