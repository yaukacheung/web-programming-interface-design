# Week 13 Lab: MongoDB 8/9 & Mongoose 9 Persistence and Full-Stack CRUD

**Aligned Chapter:** [Chapter 12: NoSQL Document Databases: MongoDB 8/9 and Mongoose 9](../../chapters/12-nosql-databases-mongodb-mongoose.md)  
**Companion Lecture Slides:** [Week 13 Lecture Slides (PPTX)](../lectures/Week_13_Lecture.pptx)  
**Companion Lab Slides:** [Week 13 Lab Slides (PPTX)](Week_13_Lab.pptx)

## Learning Objectives

- Compare relational (SQL) and document (NoSQL) data models across schema flexibility, joins, horizontal scaling, and transactional guarantees.
- Model application entities in **MongoDB 8.0 / 9.0** using embedded subdocuments versus `ObjectId` references.
- Build validated schemas, models, indexes, and CRUD services using **Mongoose 9** with Express.js 5 and Hapi.js 21.
- Prevent NoSQL operator injection using Mongoose query sanitization (`sanitizeFilter`) and Joi input validation.

## Architecture Overview

1. **BSON Documents:** Embedded 1:Few | ObjectId Ref | 16 MB Doc Limit
2. **Mongoose 9 ODM:** Schemas & Hooks | sanitizeFilter | .lean() Reads
3. **Analytics/Scale:** Agg Pipelines | Cursor Paging | Atlas / Local

## Hands-On Tasks

### Task 1: Workspace Setup & Toolchain Check
Create a clean `week-13` project folder and run the verification baseline:

```bash
mkdir -p week-13/src && cd week-13
npm install mongoose
# Enable mongoose.set('sanitizeFilter', true) and verify .populate() + .lean()
```

### Task 2: Core Implementation
Implement the primary exercise for **MongoDB 8/9 & Mongoose 9 Persistence and Full-Stack CRUD** using the worked patterns in Chapter 12: NoSQL Document Databases: MongoDB 8/9 and Mongoose 9 (reference starter code in Slide 6–8 of `Week_13_Lab.pptx`).

### Task 3: Validation, Security & Edge-Case Testing
- Test invalid inputs, missing records (`404`), and empty UI states.
- Confirm zero uncaught exceptions in browser DevTools Console or server terminal logs.
- Verify keyboard accessibility (`Tab`, `Enter`, `Escape`) and WCAG 2.2 AA contrast for UI tasks.

### Task 4: Documentation & Repository Hygiene
- Add a concise `README.md` listing setup, run, and verification commands.
- Confirm `.gitignore` excludes `node_modules/` and `.env` before committing.
