# Chapter 6: React Hooks, Lifecycle, Routing, and Modular Styling

## Learning Objectives

- Manage local component state with `useState` using immutable updates and controlled form inputs.
- Synchronize components with external APIs and timers using `useEffect` dependency arrays and cleanup functions.
- Build asynchronous forms and smooth UI transitions using React 19 Actions (`useActionState`, `useOptimistic`) and `<ViewTransition>`.
- Implement multi-page navigation with React Router and scoped component styling with CSS Modules.

## 6.1 State Management and Controlled Forms

The `useState` hook preserves values across renders. Whenever state holds an object or array, always produce a new reference rather than mutating in place so React detects the change and schedules a re-render. Functional updates (`setItems(prev => [...prev, nextItem])`) guarantee accuracy when multiple state transitions batch together.

### 6.1.1 React 19 Actions and `useActionState`

React 19 simplifies form submission, pending states, and error handling through Actions. Instead of manually wiring three separate `isLoading`, `error`, and `data` state variables, `useActionState` coordinates async form transitions directly:

```jsx
import { useActionState } from "react";

async function submitFeedback(_prevState, formData) {
  const message = String(formData.get("message") || "").trim();
  if (message.length < 5) {
    return { status: "error", detail: "Message must be at least 5 characters." };
  }
  const res = await fetch("/api/v1/feedback", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ message }),
  });
  if (!res.ok) return { status: "error", detail: `Server returned ${res.status}` };
  return { status: "saved", detail: "Feedback recorded." };
}

export function FeedbackForm() {
  const [state, formAction, isPending] = useActionState(submitFeedback, {
    status: "idle",
    detail: "",
  });

  return (
    <form action={formAction}>
      <label htmlFor="fb-msg">Feedback</label>
      <textarea id="fb-msg" name="message" required />
      <button type="submit" disabled={isPending}>
        {isPending ? "Saving..." : "Submit"}
      </button>
      {state.detail && <p role="status">{state.detail}</p>}
    </form>
  );
}
```

![Figure 6.1: React Hooks Lifecycle, Actions, and Client-Side Routing](../diagrams/charts/fig-06-01-react-hooks-lifecycle-router.svg)

*Figure 6.1: React Hooks Lifecycle, Actions, and Client-Side Routing*

## 6.2 Effects, Cleanup, and React 19.3 View Transitions

`useEffect` synchronizes a component with an external system (network subscriptions, DOM observers, WebSockets, or timers). Always list every reactive value read inside the effect in its dependency array, and return a cleanup function (such as calling `controller.abort()`) to prevent memory leaks and stale responses.

In React 19.3, the stable `<ViewTransition>` component integrates with the browser's View Transition API to animate elements entering, exiting, or shifting layout whenever an update runs inside `startTransition`, `<Suspense>`, or `useDeferredValue`.

## 6.3 Client-Side Routing and CSS Modules

Single-Page Applications (SPAs) use **React Router** (`<BrowserRouter>`, `<Routes>`, `<Route>`, `<Link>`, `useParams`, `useNavigate`) to synchronize URL paths with rendered views without full browser reloads. Remember that production web servers (such as Nginx in Chapter 14) must rewrite unknown SPA paths to `index.html` via `try_files $uri /index.html;` so direct deep-link reloads do not return `404`.

To prevent global CSS class collisions across large applications, **CSS Modules** (`Navbar.module.css`) automatically scope class names with build-time hashes (`import styles from "./Navbar.module.css"`).

## 6.4 Data Fetching Patterns and Race-Condition Prevention

A classic React bug occurs when a user types `"react"` then `"hapi"` quickly, and the slower `"react"` response resolves *after* `"hapi"`, overwriting the screen with stale results. Always tie `useEffect` fetches to an `AbortController` and handle loading, error, and empty states explicitly:

```jsx
import { useEffect, useState } from "react";

export function ProductList({ category }) {
  const [items, setItems] = useState([]);
  const [status, setStatus] = useState("loading");
  const [error, setError] = useState("");

  useEffect(() => {
    const controller = new AbortController();
    setStatus("loading");
    setError("");

    fetch(`/api/v1/products?category=${encodeURIComponent(category)}`, {
      signal: controller.signal,
    })
      .then((res) => {
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        return res.json();
      })
      .then((body) => {
        setItems(body.data);
        setStatus("ready");
      })
      .catch((err) => {
        if (err.name !== "AbortError") {
          setError(err.message);
          setStatus("error");
        }
      });

    return () => controller.abort();
  }, [category]);

  if (status === "loading") return <p role="status">Loading catalog...</p>;
  if (status === "error") return <p role="alert">Error: {error}</p>;
  return (
    <ul>
      {items.map((p) => (
        <li key={p.id}>{p.name} — ${(p.priceCents / 100).toFixed(2)}</li>
      ))}
    </ul>
  );
}
```

## 6.5 Optimistic Updates with `useOptimistic`

For high-responsiveness interactions such as toggling a bookmark or adding a comment, React 19's `useOptimistic` displays the expected next state immediately while the `POST`/`PATCH` Action completes in the background, automatically rolling back if the server rejects the request.

## 6.6 Dynamic Route Parameters, Nested Layouts, and CSS Modules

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
![Figure 6.2: React Router Nested Layouts & React 19 Action Lifecycle](../diagrams/charts/fig-06-02-react-router-outlet-actionstate-flow.svg)

*Figure 6.2: React Router Nested Layouts & React 19 Action Lifecycle*

Figure 6.2 pairs client-side routing architecture with React 19's modern form Action lifecycle. Using a shared `<AppLayout>` route with `<Outlet />` keeps navigation chrome mounted across page transitions while `useParams()` extracts dynamic route IDs. On the right, `useActionState` and `useOptimistic` automate pending flags, optimistic updates, and error rollbacks without manual boolean boilerplate.

## Review Questions

1. Why must React state arrays and objects be updated immutably instead of using `Array.prototype.push()` directly?
2. What happens if a `useEffect` hook fetches data without returning an `AbortController` cleanup function?
3. How does `useActionState` in React 19 reduce boilerplate compared to manual `useState` loading/error flags?
4. Why does a React Router SPA require server-side fallback routing (`try_files $uri /index.html`) in production?
5. How do CSS Modules prevent accidental style overrides between unrelated components?
