# Interactive Demo Website Project

A zero-dependency runnable full-stack playground accompanying *Web Programming and Interface Design*.

## Five Interactive Labs

1. **Component & Props Editor:** Edit React 19 component props (`title`, `badge`, `price`, `cta`, `accentColor`, `stockStatus`) and inspect live rendered cards plus generated JSX.
2. **CSS Layout, Selectors & Animation Sandbox:** Toggle **CSS Grid** vs. **Flexbox**, adjust `gap`, `padding`, `border-radius`, gradients, and keyframe animations, switch WCAG 2.2 AA themes, and test live CSS selectors (`:nth-child(even)`, `[data-tag="api"]`, `.sel-item:has(.hot)`).
3. **JavaScript & ES2025+ Code Runner:** Run interactive JavaScript snippets directly in the browser with 1-click presets (`map/filter/reduce`, `Object.groupBy()`, `Set.difference()`, `Intl.NumberFormat`, closures, and regex validation).
4. **Node.js Core Modules Workbench:** Interactively parse URLs (`new URL()` + `URLSearchParams`), resolve cross-platform paths (`node:path`), emit pub/sub events (`EventEmitter`), and query live host telemetry (`/api/v1/node-info`).
5. **REST API & Database Explorer:** Send `GET`, `POST`, `PUT`, and `DELETE` requests with live path/query parameters, JSON bodies, and auth headers (`X-API-Key: demo-secret-2026`), comparing **Express.js 5** vs. **Hapi.js 21** and **MySQL 8.4** vs. **MongoDB 9**.

## Quick Start

```bash
cd demo-project
node server.js
```

Open `http://localhost:4000` in your browser. The exact same 5-tab playground is embedded in the GitHub Pages site at `docs/playground.html`.
