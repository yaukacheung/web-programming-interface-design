# Lab 2: React 19 Single-Page Application with Vite 8, Hooks, and Routing

## Objective

Scaffold a multi-page React 19.3 catalog application with Vite 8, CSS Modules, `useActionState`, `AbortController`-protected `useEffect` data loading, Context + `useReducer`, and React Router.

## Prerequisites

- Chapters 4–7
- Node.js 26 LTS and npm

## Procedure

1. **Scaffold with Vite 8:** Run `npm create vite@latest catalog-app -- --template react`, install `react-router-dom`, and start the dev server.
2. **Build Modular Components:** Create `Navbar`, `SearchBar`, `CatalogGrid`, and `ItemCard` components styled with CSS Modules (`*.module.css`). Pass stable entity IDs as `key` props.
3. **Add Async Data & Actions:** Fetch live JSON items with `fetch()` inside a custom hook or `useEffect` that aborts in-flight requests on unmount. Implement a creation form using React 19's `useActionState`.
4. **Configure Routes & Shared State:** Wrap the app in `<BrowserRouter>` and a `CartProvider` (`Context` + `useReducer`) supporting `/`, `/items/:id`, and `/cart` views with keyboard-accessible navigation.

## Verification Checklist

- Rapidly typing in the search box cancels stale requests cleanly with zero console warnings.
- Adding and removing items updates cart badge counts across all routes via Context without prop drilling.
- Lighthouse Accessibility audit scores 95+ with full keyboard operability.
