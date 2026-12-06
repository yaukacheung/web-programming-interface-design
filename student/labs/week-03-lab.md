# Week 3 Lab: Interactive DOM Task Tracker with Event Delegation

**Aligned Chapter:** [Chapter 3: Modern JavaScript (ES2025+), DOM Manipulation, and Client Storage](../../chapters/03-javascript-es6-dom-client-storage.md)  
**Companion Lecture Slides:** [Week 3 Lecture Slides (PPTX)](../lectures/Week_03_Lecture.pptx)  
**Companion Lab Slides:** [Week 3 Lab Slides (PPTX)](Week_03_Lab.pptx)

## Learning Objectives

- Write clean, predictable ES2025+ JavaScript using block-scoped bindings, strict equality, destructuring, spread/rest, and higher-order array methods.
- Query and mutate the Document Object Model (DOM) efficiently using event delegation and XSS-safe text updates.
- Persist client-side preferences and application state using `localStorage` and `sessionStorage` with structured JSON serialization.
- Explain why browser storage is unsuitable for high-sensitivity secrets compared to server-issued `HttpOnly` cookies.

## Architecture Overview

1. **ES2025+ Data:** const/let, === | map/filter/reduce | Object.groupBy
2. **Safe DOM Tree:** Event Delegation | Bubble Phase | textContent only
3. **Web Storage:** localStorage | JSON serialize | Try/Catch Guard

## Hands-On Tasks

### Task 1: Workspace Setup & Toolchain Check
Create a clean `week-03` project folder and run the verification baseline:

```bash
mkdir -p week-03/src && cd week-03
listEl.addEventListener('click', (e) => {
  const btn = e.target.closest('button[data-action="delete"]');
  if (btn) removeTask(Number(btn.closest('li').dataset.id));
});
```

### Task 2: Core Implementation
Implement the primary exercise for **Interactive DOM Task Tracker with Event Delegation** using the worked patterns in Chapter 3: Modern JavaScript (ES2025+), DOM Manipulation, and Client Storage (reference starter code in Slide 6–8 of `Week_03_Lab.pptx`).

### Task 3: Validation, Security & Edge-Case Testing
- Test invalid inputs, missing records (`404`), and empty UI states.
- Confirm zero uncaught exceptions in browser DevTools Console or server terminal logs.
- Verify keyboard accessibility (`Tab`, `Enter`, `Escape`) and WCAG 2.2 AA contrast for UI tasks.

### Task 4: Documentation & Repository Hygiene
- Add a concise `README.md` listing setup, run, and verification commands.
- Confirm `.gitignore` excludes `node_modules/` and `.env` before committing.
