# Week 6 Lab: Multi-Page React App with Hooks, Router & CSS Modules

**Aligned Chapter:** [Chapter 6: React Hooks, Lifecycle, Routing, and Modular Styling](../../chapters/06-react-hooks-routing-styling.md)  
**Companion Lecture Slides:** [Week 6 Lecture Slides (PPTX)](../lectures/Week_06_Lecture.pptx)  
**Companion Lab Slides:** [Week 6 Lab Slides (PPTX)](Week_06_Lab.pptx)

## Learning Objectives

- Manage local component state with `useState` using immutable updates and controlled form inputs.
- Synchronize components with external APIs and timers using `useEffect` dependency arrays and cleanup functions.
- Build asynchronous forms and smooth UI transitions using React 19 Actions (`useActionState`, `useOptimistic`) and `<ViewTransition>`.
- Implement multi-page navigation with React Router and scoped component styling with CSS Modules.

## Architecture Overview

1. **State & Actions:** useState Immutable | useActionState | useOptimistic
2. **Effects & Router:** useEffect Cleanup | AbortController | BrowserRouter
3. **Scoped Styling:** CSS Modules | <ViewTransition> | SPA try_files

## Hands-On Tasks

### Task 1: Workspace Setup & Toolchain Check
Create a clean `week-06` project folder and run the verification baseline:

```bash
mkdir -p week-06/src && cd week-06
npm install react-router-dom
# Always return () => controller.abort() from fetch useEffect hooks
```

### Task 2: Core Implementation
Implement the primary exercise for **Multi-Page React App with Hooks, Router & CSS Modules** using the worked patterns in Chapter 6: React Hooks, Lifecycle, Routing, and Modular Styling (reference starter code in Slide 6–8 of `Week_06_Lab.pptx`).

### Task 3: Validation, Security & Edge-Case Testing
- Test invalid inputs, missing records (`404`), and empty UI states.
- Confirm zero uncaught exceptions in browser DevTools Console or server terminal logs.
- Verify keyboard accessibility (`Tab`, `Enter`, `Escape`) and WCAG 2.2 AA contrast for UI tasks.

### Task 4: Documentation & Repository Hygiene
- Add a concise `README.md` listing setup, run, and verification commands.
- Confirm `.gitignore` excludes `node_modules/` and `.env` before committing.
