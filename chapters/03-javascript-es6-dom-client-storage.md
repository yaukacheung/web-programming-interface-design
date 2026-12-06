# Chapter 3: Modern JavaScript (ES2025+), DOM Manipulation, and Client Storage

## Learning Objectives

- Write clean, predictable ES2025+ JavaScript using block-scoped bindings, strict equality, destructuring, spread/rest, and higher-order array methods.
- Query and mutate the Document Object Model (DOM) efficiently using event delegation and XSS-safe text updates.
- Persist client-side preferences and application state using `localStorage` and `sessionStorage` with structured JSON serialization.
- Explain why browser storage is unsuitable for high-sensitivity secrets compared to server-issued `HttpOnly` cookies.

## 3.1 Modern JavaScript Fundamentals

Modern JavaScript eliminates historical pitfalls of `var` hoisting and loose type coercion (`==`). Production code defaults to `const` for bindings that are not reassigned, falls back to `let` for mutable loop or state counters, and uses strict equality (`===` and `!==`) exclusively.

### 3.1.1 Functional Array Pipelines and Immutability

Higher-order array methods (`map`, `filter`, `reduce`, `find`, `some`) express data transformations declaratively without mutating original arrays—a discipline that translates directly to React state updates.

```javascript
const tasks = [
  { id: 1, title: "Validate HTML5 landmarks", done: true, priority: 2 },
  { id: 2, title: "Implement CSS Grid catalog", done: false, priority: 1 },
  { id: 3, title: "Add keyboard focus states", done: false, priority: 1 },
];

const highPriorityOpen = tasks
  .filter(({ done, priority }) => !done && priority === 1)
  .map(({ id, title }) => ({ id, title: title.trim() }));

const nextTasks = [...tasks, { id: 4, title: "Audit contrast", done: false, priority: 2 }];
```

## 3.2 The DOM Tree, Event Delegation, and Safe Rendering

When the browser parses HTML, it constructs an in-memory tree of nodes known as the Document Object Model (DOM). Attaching individual click listeners to hundreds of list items wastes memory and breaks whenever new items are dynamically inserted. **Event delegation** solves this by attaching a single listener to a stable parent container and inspecting `event.target.closest(...)` as events bubble upward.

![Figure 3.1: DOM Tree, Event Delegation, and Client Storage](../diagrams/charts/fig-03-01-dom-tree-event-bubbling.svg)

*Figure 3.1: DOM Tree, Event Delegation, and Client Storage*

### 3.2.1 Preventing DOM-Based Cross-Site Scripting (XSS)

Inserting untrusted text via `element.innerHTML` allows attacker-controlled `<script>` or `<img onerror=...>` markup to execute in the user's browser session. Always build elements with `document.createElement()` and assign user-supplied strings to `element.textContent`, which automatically treats the input as literal text.

```javascript
const listEl = document.querySelector("#task-list");

function renderTasks(items) {
  listEl.replaceChildren();
  for (const item of items) {
    const li = document.createElement("li");
    li.dataset.id = String(item.id);

    const span = document.createElement("span");
    span.textContent = item.title;

    const btn = document.createElement("button");
    btn.type = "button";
    btn.dataset.action = "delete";
    btn.textContent = "Remove";

    li.append(span, btn);
    listEl.appendChild(li);
  }
}

listEl.addEventListener("click", (event) => {
  const button = event.target.closest("button[data-action='delete']");
  if (!button) return;
  const id = Number(button.closest("li").dataset.id);
  removeTaskById(id);
});
```

## 3.3 Client-Side Persistence with Web Storage

The Web Storage API provides two origin-scoped key-value stores (typically ~5 MB per origin) that store string values:

- **`localStorage`**: Persists across tab closes and browser restarts until explicitly cleared.
- **`sessionStorage`**: Scoped to a single browser tab and cleared when that tab closes.

Because Web Storage only stores strings, wrap reads and writes with `JSON.stringify()` and `JSON.parse()` inside a `try/catch` block to guard against corrupted payloads or quota errors. Never store raw credentials or long-lived session secrets in `localStorage` when an `HttpOnly`, `Secure`, `SameSite` cookie can protect them from script access.

## 3.4 Closures, Lexical Scope, and Module Encapsulation

JavaScript functions retain lexical access to variables declared in their enclosing scope even after the outer function returns. Closures power private state factories, debounced search handlers, and memoization caches without polluting the global `window` namespace:

```javascript
export function createDebounce(fn, delayMs = 250) {
  let timerId = null;
  return (...args) => {
    clearTimeout(timerId);
    timerId = setTimeout(() => fn(...args), delayMs);
  };
}
```

### 3.4.1 ES Modules in the Browser

Loading scripts with `<script type="module" src="./app.js"></script>` enables strict mode automatically, defers execution until HTML parsing completes, and isolates top-level variables to the module scope instead of leaking globals onto `window`.

## 3.5 Structured Storage Helpers and Quota Resilience

Wrapping `localStorage` in a typed helper module centralizes JSON parsing, schema versioning, and fallback recovery when users browse in restricted privacy modes or exceed origin storage quotas:

```javascript
const STORAGE_KEY = "wpid:tasks:v1";

export function loadTasks() {
  try {
    const raw = window.localStorage.getItem(STORAGE_KEY);
    if (!raw) return [];
    const parsed = JSON.parse(raw);
    return Array.isArray(parsed) ? parsed : [];
  } catch {
    return [];
  }
}

export function saveTasks(tasks) {
  try {
    window.localStorage.setItem(STORAGE_KEY, JSON.stringify(tasks));
    return true;
  } catch {
    return false;
  }
}
```

## 3.6 ES2025+ Collections, Classes, and Utility Methods

Beyond plain objects and arrays, modern JavaScript provides specialized data structures and utilities that simplify state management:

- **`Map` and `Set`:** `Map` preserves insertion order and accepts any key type with `O(1)` lookup; `Set` enforces uniqueness and supports ES2025 set algebra (`.union()`, `.intersection()`, `.difference()`).
- **`Object.groupBy()` and `structuredClone()`:** Group arrays by a key callback cleanly without manual `reduce()` boilerplate, and perform deep clones of nested objects without `JSON.parse(JSON.stringify(...))` data loss.
- **Nullish Coalescing (`??`) and Optional Chaining (`?.`):** Safely access nested properties (`user?.profile?.email ?? "unknown"`) without treating `0` or `""` as falsy.
- **ES Classes with `#private` Fields:** Encapsulate internal state and define custom `Error` subclasses for structured exception handling.

```javascript
const byCategory = Object.groupBy(products, (p) => p.category);

const requiredScopes = new Set(["read", "write"]);
const grantedScopes = new Set(["read", "audit"]);
const missingScopes = requiredScopes.difference(grantedScopes); // Set { "write" }

class InventoryStore {
  #items = new Map();
  add(sku, qty) {
    this.#items.set(sku, (this.#items.get(sku) ?? 0) + qty);
  }
  count(sku) {
    return this.#items.get(sku) ?? 0;
  }
}
```

## 3.7 Browser Object Model (BOM), `Intl`, and Web APIs

Alongside the DOM, browsers expose the **Browser Object Model (BOM)** and rich Web APIs:

- **`window.location` & `history.pushState()`:** Inspect query parameters via `new URLSearchParams(window.location.search)` and update URLs without page reloads (the foundation of React Router).
- **`Intl.NumberFormat` & `Intl.DateTimeFormat`:** Format currency and localized dates accurately without external libraries.
- **`navigator.clipboard` & `IntersectionObserver`:** Copy code snippets asynchronously (`await navigator.clipboard.writeText(code)`) and lazy-load images or trigger scroll reveals without expensive `scroll` event listeners.

## 3.8 Prototypes, `this` Binding, and Defensive Error Handling

Every JavaScript object links to a prototype chain (`Object.getPrototypeOf(obj)`). ES6 `class` syntax is clean syntactic sugar over prototype delegation. Unlike regular `function` declarations whose `this` value depends on the call site, **arrow functions** (`() => {}`) lexically capture `this` from their surrounding scope—preventing lost-context bugs inside event listeners and timers.

Define domain-specific `Error` subclasses so callers can distinguish validation faults from transient network errors cleanly:

```javascript
export class ValidationError extends Error {
  constructor(message, field) {
    super(message);
    this.name = "ValidationError";
    this.field = field;
  }
}

export function parsePositivePrice(raw) {
  const value = Number(raw);
  if (!Number.isFinite(value) || value <= 0) {
    throw new ValidationError("Price must be a positive number", "price");
  }
  return Math.round(value * 100);
}
```

![Figure 3.2: ES2025+ Lexical Closures, Collections, and BOM Web APIs](../diagrams/charts/fig-03-02-js-closures-collections-bom-apis.svg)

*Figure 3.2: ES2025+ Lexical Closures, Collections, and BOM Web APIs*

Figure 3.2 connects JavaScript's lexical scope model with the standard collections and Browser Object Model (BOM) APIs used in modern web applications. Closures and `#private` class fields protect internal state from accidental global mutation; `Map`, `Set` (with ES2025 set algebra), and `Object.groupBy()` replace error-prone manual loops; and native BOM APIs (`URLSearchParams`, `Intl`, `IntersectionObserver`, `navigator.clipboard`) eliminate heavy third-party utility libraries.

## Review Questions

1. Why do modern JavaScript style guides prefer `const` and `===` over `var` and `==`?
2. Trace the three phases of DOM event propagation (capture, target, bubble) when clicking a button inside a `<ul>`.
3. How does event delegation simplify dynamic lists and reduce browser memory overhead?
4. Why is `element.textContent` safer than `element.innerHTML` when displaying user-submitted text?
5. Contrast the lifecycle and appropriate use cases of `localStorage` versus `sessionStorage`.
