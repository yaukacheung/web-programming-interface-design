# Chapter 7: Advanced React Patterns, State Architecture, and Interface Accessibility

## Learning Objectives

- Eliminate deep prop drilling by combining the React Context API with `useReducer` for predictable state transitions.
- Encapsulate reusable stateful logic inside custom hooks (`useLocalStorage`, `useDebouncedValue`).
- Audit interactive React interfaces against WCAG 2.2 keyboard navigation, focus management, and ARIA live-region criteria.
- Optimize perceived and measured frontend performance against Core Web Vitals (`LCP`, `INP`, `CLS`).

## 7.1 Centralized State with Context and `useReducer`

Passing theme preferences, authenticated user profiles, or shopping cart state through four or five intermediate components creates brittle "prop drilling." Pairing **React Context** with **`useReducer`** centralizes state transitions in a pure, unit-testable reducer function while letting any descendant subscribe directly.

```jsx
import { createContext, useContext, useReducer } from "react";

const CartContext = createContext(null);

function cartReducer(state, action) {
  switch (action.type) {
    case "ADD_ITEM":
      return { ...state, items: [...state.items, action.payload] };
    case "REMOVE_ITEM":
      return { ...state, items: state.items.filter((i) => i.id !== action.payload) };
    case "CLEAR":
      return { ...state, items: [] };
    default:
      return state;
  }
}

export function CartProvider({ children }) {
  const [state, dispatch] = useReducer(cartReducer, { items: [] });
  return <CartContext value={{ state, dispatch }}>{children}</CartContext>;
}

export function useCart() {
  const ctx = useContext(CartContext);
  if (!ctx) throw new Error("useCart must be used within a CartProvider");
  return ctx;
}
```

Note that React 19 allows rendering `<CartContext value={...}>` directly as a provider without the legacy `.Provider` suffix.

![Figure 7.1: Context API, useReducer, and Custom Hook Architecture](../diagrams/charts/fig-07-01-react-context-reducer-architecture.svg)

*Figure 7.1: Context API, useReducer, and Custom Hook Architecture*

## 7.2 Custom Hooks for Reusable Logic

A custom hook is any function starting with `use` that composes built-in React hooks. Custom hooks separate stateful behavior (persistence, debouncing, keyboard shortcuts) from visual markup:

```jsx
import { useEffect, useState } from "react";

export function useLocalStorage(key, initialValue) {
  const [value, setValue] = useState(() => {
    try {
      const stored = window.localStorage.getItem(key);
      return stored ? JSON.parse(stored) : initialValue;
    } catch {
      return initialValue;
    }
  });

  useEffect(() => {
    try {
      window.localStorage.setItem(key, JSON.stringify(value));
    } catch {
      // Ignore storage quota or private-mode errors
    }
  }, [key, value]);

  return [value, setValue];
}
```

## 7.3 Interface Accessibility (WCAG 2.2) and Core Web Vitals

High-craft web interfaces must remain operable for keyboard-only and screen-reader users:

- **Native Controls First:** Use `<button>` for actions and `<a href>` for navigation rather than clickable `<div>` elements.
- **Modal Focus Management:** Trap keyboard focus inside open dialogs, close on `Escape`, and restore focus to the triggering button upon close.
- **ARIA Live Regions:** Announce asynchronous status messages (`Saved`, `3 results found`, validation errors) with `role="status"` or `aria-live="polite"`.
- **Core Web Vitals:** Target Largest Contentful Paint (`LCP < 2.5s`), Interaction to Next Paint (`INP < 200ms`), and Cumulative Layout Shift (`CLS < 0.1`) by specifying explicit image dimensions and lazy-loading secondary routes with `React.lazy`.

## 7.4 Error Boundaries and Code Splitting with `React.lazy`

Runtime rendering errors in a single widget (such as a chart or third-party embed) should never blank the entire application. Wrap route subtrees in an **Error Boundary** paired with `<Suspense>` and `React.lazy()` so heavy routes download only when navigated to:

```jsx
import { lazy, Suspense } from "react";

const AnalyticsDashboard = lazy(() => import("./pages/AnalyticsDashboard"));

export function AppRoutes() {
  return (
    <Suspense fallback={<p role="status">Loading view...</p>}>
      <AnalyticsDashboard />
    </Suspense>
  );
}
```

## 7.5 Accessibility Audit Workflow

Before shipping any interface milestone, run a four-step accessibility pass:

1. **Keyboard-Only Traversal:** Unplug the mouse and navigate every link, form control, tab panel, and modal using `Tab`, `Shift+Tab`, `Enter`, `Space`, and `Escape`.
2. **Heading Hierarchy:** Verify a single `<h1>` per view followed by sequential `<h2>` and `<h3>` headings with no skipped levels.
3. **Color & Zoom:** Confirm readability at 200% browser zoom and check all text/control contrasts against WCAG 2.2 AA thresholds.
4. **Automated Baseline:** Run Lighthouse Accessibility and `axe` DevTools, recognizing that automated tools catch ~35–45% of issues and must be paired with manual keyboard testing.

## 7.6 Custom Debounce Hook and Accessible Modal Dialogs

Pairing a custom `useDebouncedValue` hook with native HTML `<dialog>` (which supplies built-in top-layer backdrop, Escape key dismissal, and focus restoration) eliminates fragile third-party modal libraries while cutting redundant API traffic:

```jsx
import { useEffect, useState } from "react";

export function useDebouncedValue(value, delayMs = 250) {
  const [debounced, setDebounced] = useState(value);

  useEffect(() => {
    const id = setTimeout(() => setDebounced(value), delayMs);
    return () => clearTimeout(id);
  }, [value, delayMs]);

  return debounced;
}
```

When building interactive tables, tabs, or dialogs, always verify that every control announces its state (`aria-expanded`, `aria-selected`, `aria-invalid`) and maintains a visible `:focus-visible` indicator across both light and dark themes.
![Figure 7.2: Code Splitting, Error Boundaries, and Core Web Vitals](../diagrams/charts/fig-07-02-react-lazy-error-boundary-wcag-audit.svg)

*Figure 7.2: Code Splitting, Error Boundaries, and Core Web Vitals*

Figure 7.2 summarizes how production React applications protect both runtime stability and user experience. `React.lazy()` and `<Suspense>` keep the initial JavaScript bundle small for fast Largest Contentful Paint (`LCP < 2.5s`), Error Boundaries isolate crashes to individual widgets instead of blanking the whole screen, and native `<dialog>` plus keyboard-first WCAG 2.2 audits ensure every user can operate the interface reliably.

## Review Questions

1. When does `useReducer` provide clearer maintainability than multiple independent `useState` hooks?
2. Why should custom hook consumers throw a descriptive error when called outside their matching Context provider?
3. What rules of hooks govern where custom hooks like `useLocalStorage` may be invoked?
4. Why do clickable `<div>` elements create accessibility regressions compared to native `<button>` elements?
5. Define `LCP`, `INP`, and `CLS`, and name one concrete engineering technique that improves each metric.
