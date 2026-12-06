# Week 4 Lab: Live API Explorer with Async/Await and AbortController

**Aligned Chapter:** [Chapter 4: Asynchronous JavaScript, JSON, AJAX, and the Fetch API](../../chapters/04-asynchronous-js-json-fetch.md)  
**Companion Lecture Slides:** [Week 4 Lecture Slides (PPTX)](../lectures/Week_04_Lecture.pptx)  
**Companion Lab Slides:** [Week 4 Lab Slides (PPTX)](Week_04_Lab.pptx)

## Learning Objectives

- Trace execution order across the JavaScript call stack, Web APIs, microtask queue, and macrotask queue.
- Write resilient asynchronous workflows using Promises, `async`/`await`, `Promise.all`, and `AbortController`.
- Consume and produce JSON payloads via the Fetch API while properly handling non-2xx HTTP responses.
- Diagnose Cross-Origin Resource Sharing (CORS) preflight requests and browser same-origin restrictions.

## Architecture Overview

1. **Call Stack:** Synchronous JS | fetch() invoked | Non-blocking
2. **Web APIs + Loop:** Network I/O | Microtask Queue | Macrotask Queue
3. **Resilient Fetch:** Check res.ok | AbortController | CORS Preflight

## Hands-On Tasks

### Task 1: Workspace Setup & Toolchain Check
Create a clean `week-04` project folder and run the verification baseline:

```bash
mkdir -p week-04/src && cd week-04
const res = await fetch('/api/v1/products', { signal: AbortSignal.timeout(4000) });
if (!res.ok) throw new Error(`HTTP ${res.status}`);
const data = await res.json();
```

### Task 2: Core Implementation
Implement the primary exercise for **Live API Explorer with Async/Await and AbortController** using the worked patterns in Chapter 4: Asynchronous JavaScript, JSON, AJAX, and the Fetch API (reference starter code in Slide 6–8 of `Week_04_Lab.pptx`).

### Task 3: Validation, Security & Edge-Case Testing
- Test invalid inputs, missing records (`404`), and empty UI states.
- Confirm zero uncaught exceptions in browser DevTools Console or server terminal logs.
- Verify keyboard accessibility (`Tab`, `Enter`, `Escape`) and WCAG 2.2 AA contrast for UI tasks.

### Task 4: Documentation & Repository Hygiene
- Add a concise `README.md` listing setup, run, and verification commands.
- Confirm `.gitignore` excludes `node_modules/` and `.env` before committing.
