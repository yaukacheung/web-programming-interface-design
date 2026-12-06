# Chapter 5: React 19 Fundamentals: Vite, JSX, Components, and Props

## Learning Objectives

- Scaffold and run a modern React 19.3 application using Vite 8 with native ES module Hot Module Replacement (HMR).
- Author declarative user interfaces with JSX, functional components, props, `children`, and stable list `key` attributes.
- Explain unidirectional data flow, React Fiber reconciliation, and how the React Compiler optimizes re-renders.
- Decompose complex pages into reusable, pure presentational and container components.

## 5.1 React 19 Architecture and Vite 8 Tooling

React is a declarative UI library that models the interface as a pure function of state: `UI = f(state)`. Rather than manually mutating DOM nodes when data changes, developers describe the desired component tree in JSX. React's Fiber reconciler diffs the previous and next trees in memory and commits only the minimal DOM updates required.

Modern React projects scaffold with **Vite 8** (`npm create vite@latest my-app -- --template react-ts` or `--template react`) instead of the deprecated Create React App toolchain. Vite serves source files over native browser ES modules during development for sub-50ms HMR updates and bundles production assets cleanly into `dist/` via Rollup/Rolldown.

### 5.1.1 What Changed in React 19 (Through 19.3)

React 19 established a new baseline for modern frontend architecture:

- **React 19.0–19.2:** Introduced Actions for async form transitions (`useActionState`, `useOptimistic`), the `use()` API for reading Promises and Context during render, `ref` passed as a normal prop (removing `forwardRef` boilerplate), native document metadata tags, `<Activity>`, `useEffectEvent`, and the production React Compiler 1.0.
- **React 19.3 (2026):** Stabilized `<ViewTransition>` for browser-native animated state transitions, Fragment Refs, and Trusted Types support in React DOM.

![Figure 5.1: React 19 Component Tree and Unidirectional Data Flow](../diagrams/charts/fig-05-01-react-component-tree-data-flow.svg)

*Figure 5.1: React 19 Component Tree and Unidirectional Data Flow*

## 5.2 Functional Components, Props, and List Keys

Components are JavaScript functions whose names start with a capital letter and return JSX. Data flows strictly top-down through read-only **props**, while child components notify parents of user events via callback props (`onSelect`, `onSearch`).

```jsx
export function CourseCard({ code, title, credits, onEnroll }) {
  return (
    <article className="course-card">
      <header>
        <span className="badge">{code}</span>
        <h3>{title}</h3>
      </header>
      <p>{credits} credit hours</p>
      <button type="button" onClick={() => onEnroll(code)}>
        View Details
      </button>
    </article>
  );
}

export function CourseGrid({ courses, onEnroll }) {
  if (courses.length === 0) {
    return <p role="status">No matching courses found.</p>;
  }

  return (
    <div className="card-grid">
      {courses.map((course) => (
        <CourseCard
          key={course.id}
          code={course.code}
          title={course.title}
          credits={course.credits}
          onEnroll={onEnroll}
        />
      ))}
    </div>
  );
}
```

### 5.2.1 Why Array Index Keys Cause Bugs

React uses the `key` prop to match list elements across renders. Using the array index (`key={index}`) breaks component state whenever items are filtered, reordered, or deleted from the middle of a list. Always pass a stable, unique identifier such as a database primary key (`course.id` or `product._id`).

## 5.3 Composition Patterns: `children`, Slots, and Derived State

Rather than building monolithic components with twenty boolean props, compose interfaces with `children` and named JSX slot props (`header`, `footer`, `emptyState`). Equally important, compute derived values (filtered lists, totals, formatted counts) directly during render instead of duplicating them in separate state variables:

```jsx
export function Panel({ title, actions, children }) {
  return (
    <section className="panel">
      <header className="panel-header">
        <h2>{title}</h2>
        <div>{actions}</div>
      </header>
      <div className="panel-body">{children}</div>
    </section>
  );
}
```

### 5.3.1 Pure Rendering and Strict Mode Verification

During development, `<StrictMode>` intentionally invokes component functions and effects twice to surface impure side effects (such as mutating props, pushing into outer arrays during render, or forgetting effect cleanups). Fixing Strict Mode warnings early prevents subtle concurrency bugs under React 19 transitions.

## 5.4 React 19 `ref` as a Prop and Document Metadata

In React 19, functional components accept `ref` directly as a standard prop without `React.forwardRef`, and can render `<title>` and `<meta>` tags directly inside page components—React automatically hoists them into `<head>`:

```jsx
export function SearchInput({ label, ref, ...props }) {
  return (
    <label>
      <span>{label}</span>
      <input ref={ref} {...props} />
    </label>
  );
}
```

## 5.5 Conditional Rendering, Lifting State Up, and Controlled Search

When sibling components (such as a `SearchBar` and a `CourseGrid`) need to stay synchronized, **lift the shared state up** to their nearest common ancestor (`App`). Keep filter state minimal and derive the visible array on render rather than duplicating filtered arrays in state:

```jsx
import { useState } from "react";
import { CourseGrid } from "./CourseGrid";

export function CourseCatalog({ initialCourses }) {
  const [query, setQuery] = useState("");
  const normalized = query.trim().toLowerCase();
  const visible = initialCourses.filter(
    (c) => c.title.toLowerCase().includes(normalized) || c.code.toLowerCase().includes(normalized)
  );

  return (
    <section aria-label="Course Catalog">
      <label htmlFor="course-search">Filter Courses</label>
      <input
        id="course-search"
        type="search"
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        placeholder="Search by code or title..."
      />
      <CourseGrid courses={visible} onEnroll={(code) => console.log("Selected:", code)} />
    </section>
  );
}
```
![Figure 5.2: Lifting State Up & React Fiber Key Reconciliation](../diagrams/charts/fig-05-02-react-lifting-state-reconciliation-keys.svg)

*Figure 5.2: Lifting State Up & React Fiber Key Reconciliation*

Figure 5.2 demonstrates the canonical React state architecture for sibling coordination. Rather than storing duplicate copies of the filtered catalog in both `SearchInput` and `CourseGrid`, the parent `CourseCatalog` owns only the minimal `query` string and computes `visible` during render. Stable entity IDs (`key={c.id}`) allow React Fiber to reconcile filtered lists without losing input focus or scrambling child state.

## Review Questions

1. Why did the React ecosystem migrate from Create React App to Vite for client-side application scaffolding?
2. Explain unidirectional data flow in React and how child components communicate changes back to parent components.
3. Why must component props be treated as immutable read-only inputs?
4. What bugs occur when developers use array indexes instead of stable entity IDs as React `key` props?
5. Name three headline capabilities introduced across the React 19.0–19.3 release line.
