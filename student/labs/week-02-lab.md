# Week 2 Lab: Responsive Portfolio Styling (Flexbox, Grid & WCAG 2.2)

**Aligned Chapter:** [Chapter 2: Modern CSS3, Layout Systems, and Responsive Interface Design](../../chapters/02-modern-css3-responsive-design.md)  
**Companion Lecture Slides:** [Week 2 Lecture Slides (PPTX)](../lectures/Week_02_Lecture.pptx)  
**Companion Lab Slides:** [Week 2 Lab Slides (PPTX)](Week_02_Lab.pptx)

## Learning Objectives

- Predict CSS rule precedence using cascade layers, selector specificity, inheritance, and source order.
- Control element geometry reliably with `box-sizing: border-box` and relative typography/spacing units (`rem`, `em`, `%`, `vw`).
- Architect adaptive interfaces combining 1D Flexbox, 2D CSS Grid, media queries, and CSS container queries.
- Apply WCAG 2.2 accessibility standards for color contrast, focus visibility, and reduced motion preferences.

## Architecture Overview

1. **Cascade & Tokens:** @layer priority | :root --vars | border-box
2. **1D & 2D Layouts:** Flexbox (row/col) | CSS Grid tracks | @container
3. **Motion & A11y:** Selectors :has() | @keyframes | WCAG 2.2 AA

## Hands-On Tasks

### Task 1: Workspace Setup & Toolchain Check
Create a clean `week-02` project folder and run the verification baseline:

```bash
mkdir -p week-02/src && cd week-02
/* Verify responsive layout at 375px, 768px, 1440px */
.grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 1.5rem; }
```

### Task 2: Core Implementation
Implement the primary exercise for **Responsive Portfolio Styling (Flexbox, Grid & WCAG 2.2)** using the worked patterns in Chapter 2: Modern CSS3, Layout Systems, and Responsive Interface Design (reference starter code in Slide 6–8 of `Week_02_Lab.pptx`).

### Task 3: Validation, Security & Edge-Case Testing
- Test invalid inputs, missing records (`404`), and empty UI states.
- Confirm zero uncaught exceptions in browser DevTools Console or server terminal logs.
- Verify keyboard accessibility (`Tab`, `Enter`, `Escape`) and WCAG 2.2 AA contrast for UI tasks.

### Task 4: Documentation & Repository Hygiene
- Add a concise `README.md` listing setup, run, and verification commands.
- Confirm `.gitignore` excludes `node_modules/` and `.env` before committing.
