# Week 1 Lab: Environment Setup and Semantic HTML5 Portfolio

**Aligned Chapter:** [Chapter 1: Web Architecture, HTTP, and Semantic HTML5](../../chapters/01-web-architecture-and-semantic-html5.md)  
**Companion Lecture Slides:** [Week 1 Lecture Slides (PPTX)](../lectures/Week_01_Lecture.pptx)  
**Companion Lab Slides:** [Week 1 Lab Slides (PPTX)](Week_01_Lab.pptx)

## Learning Objectives

- Explain how DNS, TCP/IP, UDP/QUIC, TLS 1.3, and HTTP/1.1 through HTTP/3 cooperate to deliver web resources.
- Deconstruct URLs, HTTP request methods, headers, and status code classes for client-server debugging.
- Author valid, accessible HTML5 documents using semantic landmarks, structured forms, and W3C validation.
- Configure a productive modern web development environment with VS Code, Git, Node.js 26 LTS, and browser DevTools.

## Architecture Overview

1. **Browser Client:** URL Parse + DNS | TCP/TLS 1.3 | HTTP/2-3 GET
2. **Network & DNS:** A/AAAA Records | TCP vs UDP/QUIC | IP Routing
3. **Web Server:** Nginx / Node.js | 200/404 Status | Headers + Body

## Hands-On Tasks

### Task 1: Workspace Setup & Toolchain Check
Create a clean `week-01` project folder and run the verification baseline:

```bash
mkdir -p week-01/src && cd week-01
curl -i http://localhost:4000
# Verify Content-Type, Cache-Control, ETag, and W3C HTML5 validity
```

### Task 2: Core Implementation
Implement the primary exercise for **Environment Setup and Semantic HTML5 Portfolio** using the worked patterns in Chapter 1: Web Architecture, HTTP, and Semantic HTML5 (reference starter code in Slide 6–8 of `Week_01_Lab.pptx`).

### Task 3: Validation, Security & Edge-Case Testing
- Test invalid inputs, missing records (`404`), and empty UI states.
- Confirm zero uncaught exceptions in browser DevTools Console or server terminal logs.
- Verify keyboard accessibility (`Tab`, `Enter`, `Escape`) and WCAG 2.2 AA contrast for UI tasks.

### Task 4: Documentation & Repository Hygiene
- Add a concise `README.md` listing setup, run, and verification commands.
- Confirm `.gitignore` excludes `node_modules/` and `.env` before committing.
