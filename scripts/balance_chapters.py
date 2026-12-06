#!/usr/bin/env python3
"""Balance chapter depth across Chapters 5, 6, 7, and 13 with additional React 19 & full-stack code."""

import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHAPTERS_DIR = os.path.join(ROOT, "chapters")

EXTRAS = {
    "05-react-fundamentals-vite-components.md": """## 5.5 Conditional Rendering, Lifting State Up, and Controlled Search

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
""",
    "06-react-hooks-routing-styling.md": """## 6.6 Dynamic Route Parameters, Nested Layouts, and CSS Modules

Multi-page React apps share persistent chrome (`Navbar`, `Sidebar`, `Footer`) using React Router's `<Outlet />` layout route while reading URL parameters via `useParams()`:

```jsx
import { BrowserRouter, Routes, Route, Link, Outlet, useParams } from "react-router-dom";
import styles from "./Layout.module.css";

function AppLayout() {
  return (
    <div className={styles.shell}>
      <nav className={styles.nav} aria-label="Primary">
        <Link to="/">Catalog</Link>
        <Link to="/feedback">Feedback</Link>
      </nav>
      <main className={styles.content}>
        <Outlet />
      </main>
    </div>
  );
}

function ItemDetail() {
  const { id } = useParams();
  return <h2>Product Detail #{id}</h2>;
}

export function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route element={<AppLayout />}>
          <Route index element={<h2>All Products</h2>} />
          <Route path="items/:id" element={<ItemDetail />} />
          <Route path="*" element={<p>Page not found.</p>} />
        </Route>
      </Routes>
    </BrowserRouter>
  );
}
```
""",
    "07-advanced-react-ux-accessibility.md": """## 7.6 Custom Debounce Hook and Accessible Modal Dialogs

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
""",
    "13-fullstack-integration-testing-typescript.md": """## 13.5 End-to-End Environment Separation and Contract Verification

Full-stack deployments fail most often when frontend and backend environments drift apart. Keep configuration cleanly separated across three stages:

| Environment | Frontend Origin | API Base URL | Database Target |
|---|---|---|---|
| **Local Dev** | `http://localhost:5173` (Vite) | `/api` via Vite `server.proxy` | Local MySQL / MongoDB container |
| **CI Test** | Vitest JSDOM / `server.inject()` | In-memory dispatch (no open port) | Ephemeral isolated test database |
| **Production** | `https://example.com` (Nginx `dist/`) | `/api` via Nginx `proxy_pass` | Hardened localhost DB or Atlas VPC |

Verify both TypeScript compilation (`npx tsc --noEmit`) and production bundle output (`npm run build`) inside CI before pushing artifacts to the Ubuntu LEMP server.
""",
}


def run():
    n = 0
    for fname, extra in EXTRAS.items():
        path = os.path.join(CHAPTERS_DIR, fname)
        with open(path, "r", encoding="utf-8") as f:
            txt = f.read()
        head = extra.splitlines()[0].strip()
        if head in txt:
            continue
        txt = txt.replace("\n## Review Questions", "\n" + extra.strip() + "\n## Review Questions", 1)
        with open(path, "w", encoding="utf-8") as f:
            f.write(txt)
        n += 1
    print(f"Balanced depth across {n} chapters (Chapters 5, 6, 7, 13).")


if __name__ == "__main__":
    run()
