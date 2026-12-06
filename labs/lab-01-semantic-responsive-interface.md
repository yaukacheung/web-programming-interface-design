# Lab 1: Semantic HTML5, Responsive CSS Grid, and Accessible DOM Interactions

## Objective

Build a responsive, keyboard-accessible portfolio and interactive task manager using semantic HTML5 landmarks, CSS Flexbox/Grid, event delegation, XSS-safe DOM updates, and `localStorage` persistence.

## Prerequisites

- Chapters 1–3
- VS Code, Git, and a modern Chromium or Firefox browser with DevTools

## Procedure

1. **Author Semantic Markup:** Create `index.html` with `<header>`, `<nav>`, `<main>`, `<section>`, `<article>`, `<form>`, and `<footer>`. Pair every form input with a matching `<label for="...">`. Validate the file with the W3C HTML Validator.
2. **Apply Modern CSS3 Layout:** Add `styles.css` with `:root` custom properties, `box-sizing: border-box`, a Flexbox navigation bar, and a responsive CSS Grid card catalog (`repeat(auto-fit, minmax(260px, 1fr))`). Verify WCAG 2.2 AA contrast (`>= 4.5:1`) and visible `:focus-visible` outlines.
3. **Implement Interactive Task State:** In `app.js`, manage tasks in an array persisted via `localStorage` (`JSON.stringify`/`JSON.parse`). Render task items using `document.createElement()` and `element.textContent` (never `innerHTML`) and attach a single delegated click listener to the parent `<ul>`.

## Verification Checklist

- W3C HTML Validator reports zero errors.
- Layout adapts cleanly from 375px mobile width to 1440px desktop width with zero horizontal scrolling.
- Submitting `<script>alert(1)</script>` as a task title displays as harmless literal text and survives page reload.
