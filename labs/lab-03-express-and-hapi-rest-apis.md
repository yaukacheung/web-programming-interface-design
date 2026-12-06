# Lab 3: Comparative REST API Engineering with Express.js 5 and Hapi.js 21

## Objective

Implement the same validated CRUD Products REST API in both **Express.js 5** and **Hapi.js 21** using Joi schema validation, structured HTTP error handling, and explicit CORS allowlists.

## Prerequisites

- Chapters 8–10
- Node.js 26 LTS and `curl` (or Postman/Insomnia)

## Procedure

1. **Express.js 5 Implementation:** Initialize an ESM project (`"type": "module"`), install `express@5`, `joi`, `cors`, and `helmet`. Build `/api/v1/products` (`GET`, `POST`, `PUT`, `DELETE`) with reusable Joi validation middleware and a 4-argument centralized error handler.
2. **Hapi.js 21 Implementation:** Initialize a companion ESM project with `@hapi/hapi`, `joi`, and `@hapi/boom`. Register equivalent routes using `options.validate.payload` and `options.validate.params`, returning `h.response(...).code(201)` on creation and `Boom.notFound()` on missing IDs.
3. **Compare Behavior:** Send valid and malformed payloads to both servers with `curl` and verify identical HTTP status codes (`200`, `201`, `204`, `400`, `404`), stripped unknown properties, and CORS allowlist headers.

## Verification Checklist

- Both Express 5 and Hapi 21 reject invalid payloads with `400 Bad Request` and clear validation messages.
- Unhandled async rejections in Express 5 forward cleanly to the centralized `500` error handler without crashing the process.
- Unknown JSON fields are stripped automatically before reaching business logic.
