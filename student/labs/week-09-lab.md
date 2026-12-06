# Week 9 Lab: Node.js 26 LTS CLI, EventEmitter & Native JSON HTTP Server

**Aligned Chapter:** [Chapter 8: Node.js 26 LTS Runtime, Modules, Asynchronous I/O, and HTTP](../../chapters/08-nodejs-runtime-modules-http.md)  
**Companion Lecture Slides:** [Week 9 Lecture Slides (PPTX)](../lectures/Week_09_Lecture.pptx)  
**Companion Lab Slides:** [Week 9 Lab Slides (PPTX)](Week_09_Lab.pptx)

## Learning Objectives

- Explain how the V8 JavaScript engine, libuv event loop, and worker thread pool enable non-blocking I/O in Node.js 26 LTS.
- Structure modern Node.js projects with ES Modules (`"type": "module"`), `node:` built-in specifiers, and environment configuration.
- Perform asynchronous filesystem operations with `node:fs/promises` and build a native JSON HTTP server using `node:http`.
- Leverage Node.js 26 LTS capabilities including built-in `fetch()` (Undici 8), `Temporal`, and `node:test`.

## Architecture Overview

1. **ESM App Layer:** type: module | node:http & fs | Temporal + fetch
2. **V8 + libuv Loop:** JIT TurboFan | epoll / kqueue | Worker Threads
3. **Core Modules:** node:url & path | EventEmitter | Streams/Pipeline

## Hands-On Tasks

### Task 1: Workspace Setup & Toolchain Check
Create a clean `week-09` project folder and run the verification baseline:

```bash
mkdir -p week-09/src && cd week-09
node --version  # v26.x Active LTS
node server.js && curl -i http://localhost:4000/health
```

### Task 2: Core Implementation
Implement the primary exercise for **Node.js 26 LTS CLI, EventEmitter & Native JSON HTTP Server** using the worked patterns in Chapter 8: Node.js 26 LTS Runtime, Modules, Asynchronous I/O, and HTTP (reference starter code in Slide 6–8 of `Week_09_Lab.pptx`).

### Task 3: Validation, Security & Edge-Case Testing
- Test invalid inputs, missing records (`404`), and empty UI states.
- Confirm zero uncaught exceptions in browser DevTools Console or server terminal logs.
- Verify keyboard accessibility (`Tab`, `Enter`, `Escape`) and WCAG 2.2 AA contrast for UI tasks.

### Task 4: Documentation & Repository Hygiene
- Add a concise `README.md` listing setup, run, and verification commands.
- Confirm `.gitignore` excludes `node_modules/` and `.env` before committing.
