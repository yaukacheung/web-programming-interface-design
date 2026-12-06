# Week 10 Lab: Comparative REST APIs in Express.js 5 and Hapi.js 21

**Aligned Chapter:** [Chapter 9: RESTful API Architecture with Express.js 5 and Hapi.js 21](../../chapters/09-restful-apis-expressjs-and-hapijs.md)  
**Companion Lecture Slides:** [Week 10 Lecture Slides (PPTX)](../lectures/Week_10_Lecture.pptx)  
**Companion Lab Slides:** [Week 10 Lab Slides (PPTX)](Week_10_Lab.pptx)

## Learning Objectives

- Design clean, resource-oriented RESTful APIs using plural noun URIs, standard HTTP verbs, and accurate status codes.
- Build modular API servers with **Express.js 5**, taking advantage of automatic async error forwarding and named wildcard path matching.
- Build configuration-centric API servers with **Hapi.js (`@hapi/hapi` 21.4+)** using the `h` response toolkit and deterministic request lifecycles.
- Compare architectural trade-offs between Express.js 5 and Hapi.js 21 to choose the right framework for a team or service.

## Architecture Overview

1. **REST Contract:** Plural Noun URIs | GET/POST/PUT/DEL | 200/201/204/404
2. **Express.js 5:** Middleware Stack | Auto Async Err | /*splat Routes
3. **Hapi.js 21:** Config Lifecycle | h Toolkit + Boom | Plugin Isolation

## Hands-On Tasks

### Task 1: Workspace Setup & Toolchain Check
Create a clean `week-10` project folder and run the verification baseline:

```bash
mkdir -p week-10/src && cd week-10
npm install express@5 @hapi/hapi
curl -i -X POST http://localhost:4000/api/v1/products -H 'Content-Type: application/json' -d '{"name":"Keyboard"}'
```

### Task 2: Core Implementation
Implement the primary exercise for **Comparative REST APIs in Express.js 5 and Hapi.js 21** using the worked patterns in Chapter 9: RESTful API Architecture with Express.js 5 and Hapi.js 21 (reference starter code in Slide 6–8 of `Week_10_Lab.pptx`).

### Task 3: Validation, Security & Edge-Case Testing
- Test invalid inputs, missing records (`404`), and empty UI states.
- Confirm zero uncaught exceptions in browser DevTools Console or server terminal logs.
- Verify keyboard accessibility (`Tab`, `Enter`, `Escape`) and WCAG 2.2 AA contrast for UI tasks.

### Task 4: Documentation & Repository Hygiene
- Add a concise `README.md` listing setup, run, and verification commands.
- Confirm `.gitignore` excludes `node_modules/` and `.env` before committing.
