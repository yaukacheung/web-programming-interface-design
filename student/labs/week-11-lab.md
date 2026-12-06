# Week 11 Lab: Hardening APIs with Joi Validation, JWT/bcrypt & CORS

**Aligned Chapter:** [Chapter 10: API Validation, Authentication, Security Hardening, and CORS](../../chapters/10-api-validation-security-cors.md)  
**Companion Lecture Slides:** [Week 11 Lecture Slides (PPTX)](../lectures/Week_11_Lecture.pptx)  
**Companion Lab Slides:** [Week 11 Lab Slides (PPTX)](Week_11_Lab.pptx)

## Learning Objectives

- Enforce strict schema validation on route parameters, query strings, and JSON payloads using **Joi** in both Hapi.js and Express.js.
- Return consistent, non-leaking HTTP error responses using `@hapi/boom` and centralized Express error middleware.
- Configure production-safe CORS origin allowlists, security headers (Helmet), and request rate limiting.
- Implement credential hashing with Argon2id/bcrypt and stateless JWT authentication with role-based access control (RBAC).

## Architecture Overview

1. **Edge & CORS:** Origin Allowlist | Helmet Headers | Rate Limit 429
2. **AuthN & AuthZ:** bcrypt/Argon2id | JWT HS256/RS256 | RBAC + Owner ID
3. **Joi & Errors:** stripUnknown | @hapi/boom 400 | Masked 500 JSON

## Hands-On Tasks

### Task 1: Workspace Setup & Toolchain Check
Create a clean `week-11` project folder and run the verification baseline:

```bash
mkdir -p week-11/src && cd week-11
npm install joi @hapi/boom bcrypt jsonwebtoken helmet cors
# Verify invalid JSON returns HTTP 400 with zero stack-trace leaks
```

### Task 2: Core Implementation
Implement the primary exercise for **Hardening APIs with Joi Validation, JWT/bcrypt & CORS** using the worked patterns in Chapter 10: API Validation, Authentication, Security Hardening, and CORS (reference starter code in Slide 6–8 of `Week_11_Lab.pptx`).

### Task 3: Validation, Security & Edge-Case Testing
- Test invalid inputs, missing records (`404`), and empty UI states.
- Confirm zero uncaught exceptions in browser DevTools Console or server terminal logs.
- Verify keyboard accessibility (`Tab`, `Enter`, `Escape`) and WCAG 2.2 AA contrast for UI tasks.

### Task 4: Documentation & Repository Hygiene
- Add a concise `README.md` listing setup, run, and verification commands.
- Confirm `.gitignore` excludes `node_modules/` and `.env` before committing.
