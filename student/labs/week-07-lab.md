# Week 7 Lab: Custom Hooks, Context + useReducer & Midterm Workshop

**Aligned Chapter:** [Chapter 7: Advanced React Patterns, State Architecture, and Interface Accessibility](../../chapters/07-advanced-react-ux-accessibility.md)  
**Companion Lecture Slides:** [Week 7 Lecture Slides (PPTX)](../lectures/Week_07_Lecture.pptx)  
**Companion Lab Slides:** [Week 7 Lab Slides (PPTX)](Week_07_Lab.pptx)

## Learning Objectives

- Eliminate deep prop drilling by combining the React Context API with `useReducer` for predictable state transitions.
- Encapsulate reusable stateful logic inside custom hooks (`useLocalStorage`, `useDebouncedValue`).
- Audit interactive React interfaces against WCAG 2.2 keyboard navigation, focus management, and ARIA live-region criteria.
- Optimize perceived and measured frontend performance against Core Web Vitals (`LCP`, `INP`, `CLS`).

## Architecture Overview

1. **Context Provider:** <CartContext> | useReducer() | Zero Prop Drill
2. **Custom Hooks:** useLocalStorage | useDebounced | Reusable Logic
3. **WCAG & Vitals:** Keyboard Focus | ARIA Live Region | LCP / INP / CLS

## Hands-On Tasks

### Task 1: Workspace Setup & Toolchain Check
Create a clean `week-07` project folder and run the verification baseline:

```bash
mkdir -p week-07/src && cd week-07
const [state, dispatch] = useReducer(cartReducer, { items: [] });
// Test full keyboard navigation (Tab, Enter, Escape) + Lighthouse >= 95
```

### Task 2: Core Implementation
Implement the primary exercise for **Custom Hooks, Context + useReducer & Midterm Workshop** using the worked patterns in Chapter 7: Advanced React Patterns, State Architecture, and Interface Accessibility (reference starter code in Slide 6–8 of `Week_07_Lab.pptx`).

### Task 3: Validation, Security & Edge-Case Testing
- Test invalid inputs, missing records (`404`), and empty UI states.
- Confirm zero uncaught exceptions in browser DevTools Console or server terminal logs.
- Verify keyboard accessibility (`Tab`, `Enter`, `Escape`) and WCAG 2.2 AA contrast for UI tasks.

### Task 4: Documentation & Repository Hygiene
- Add a concise `README.md` listing setup, run, and verification commands.
- Confirm `.gitignore` excludes `node_modules/` and `.env` before committing.
