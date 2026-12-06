# Week 5 Lab: Modular React 19 Catalog with Vite 8 and Props

**Aligned Chapter:** [Chapter 5: React 19 Fundamentals: Vite, JSX, Components, and Props](../../chapters/05-react-fundamentals-vite-components.md)  
**Companion Lecture Slides:** [Week 5 Lecture Slides (PPTX)](../lectures/Week_05_Lecture.pptx)  
**Companion Lab Slides:** [Week 5 Lab Slides (PPTX)](Week_05_Lab.pptx)

## Learning Objectives

- Scaffold and run a modern React 19.3 application using Vite 8 with native ES module Hot Module Replacement (HMR).
- Author declarative user interfaces with JSX, functional components, props, `children`, and stable list `key` attributes.
- Explain unidirectional data flow, React Fiber reconciliation, and how the React Compiler optimizes re-renders.
- Decompose complex pages into reusable, pure presentational and container components.

## Architecture Overview

1. **Vite 8 Pipeline:** Native ESM HMR | JSX Transform | Fast Rollup Dist
2. **Component Tree:** Root App State | Top-Down Props | Callback Events
3. **React 19 Fiber:** Stable Entity Keys | Pure Rendering | ref as Prop

## Hands-On Tasks

### Task 1: Workspace Setup & Toolchain Check
Create a clean `week-05` project folder and run the verification baseline:

```bash
mkdir -p week-05/src && cd week-05
npm create vite@latest catalog-app -- --template react
cd catalog-app && npm install && npm run dev
```

### Task 2: Core Implementation
Implement the primary exercise for **Modular React 19 Catalog with Vite 8 and Props** using the worked patterns in Chapter 5: React 19 Fundamentals: Vite, JSX, Components, and Props (reference starter code in Slide 6–8 of `Week_05_Lab.pptx`).

### Task 3: Validation, Security & Edge-Case Testing
- Test invalid inputs, missing records (`404`), and empty UI states.
- Confirm zero uncaught exceptions in browser DevTools Console or server terminal logs.
- Verify keyboard accessibility (`Tab`, `Enter`, `Escape`) and WCAG 2.2 AA contrast for UI tasks.

### Task 4: Documentation & Repository Hygiene
- Add a concise `README.md` listing setup, run, and verification commands.
- Confirm `.gitignore` excludes `node_modules/` and `.env` before committing.
