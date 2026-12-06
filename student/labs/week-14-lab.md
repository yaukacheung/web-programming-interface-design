# Week 14 Lab: Full-Stack React Integration, server.inject(), Vitest & TypeScript

**Aligned Chapter:** [Chapter 13: Full-Stack React Integration, Automated Testing, and TypeScript](../../chapters/13-fullstack-integration-testing-typescript.md)  
**Companion Lecture Slides:** [Week 14 Lecture Slides (PPTX)](../lectures/Week_14_Lecture.pptx)  
**Companion Lab Slides:** [Week 14 Lab Slides (PPTX)](Week_14_Lab.pptx)

## Learning Objectives

- Connect a React 19 frontend to Express.js 5 or Hapi.js 21 backends using Fetch/Axios, Vite dev proxies, and typed DTO contracts.
- Write fast automated API integration tests using Hapi `server.inject()`, Supertest (for Express), and Node's built-in `node:test` runner.
- Test React user flows and accessibility semantics with Vitest and React Testing Library (RTL).
- Share TypeScript interfaces across frontend and backend boundaries to catch contract drift at compile time.

## Architecture Overview

1. **React 19 + TS:** Shared DTO Types | Vite /api Proxy | Vitest + RTL
2. **API Test Suite:** Hapi inject() | Supertest | node:test Runner
3. **CI Quality Gate:** Lint + tsc | Isolated Test DB | Vite Prod Build

## Hands-On Tasks

### Task 1: Workspace Setup & Toolchain Check
Create a clean `week-14` project folder and run the verification baseline:

```bash
mkdir -p week-14/src && cd week-14
node --test && npx vitest run && npx tsc --noEmit && npm run build
```

### Task 2: Core Implementation
Implement the primary exercise for **Full-Stack React Integration, server.inject(), Vitest & TypeScript** using the worked patterns in Chapter 13: Full-Stack React Integration, Automated Testing, and TypeScript (reference starter code in Slide 6–8 of `Week_14_Lab.pptx`).

### Task 3: Validation, Security & Edge-Case Testing
- Test invalid inputs, missing records (`404`), and empty UI states.
- Confirm zero uncaught exceptions in browser DevTools Console or server terminal logs.
- Verify keyboard accessibility (`Tab`, `Enter`, `Escape`) and WCAG 2.2 AA contrast for UI tasks.

### Task 4: Documentation & Repository Hygiene
- Add a concise `README.md` listing setup, run, and verification commands.
- Confirm `.gitignore` excludes `node_modules/` and `.env` before committing.
