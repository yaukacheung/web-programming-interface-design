# Chapter 2: Modern CSS3, Layout Systems, and Responsive Interface Design

## Learning Objectives

- Predict CSS rule precedence using cascade layers, selector specificity, inheritance, and source order.
- Control element geometry reliably with `box-sizing: border-box` and relative typography/spacing units (`rem`, `em`, `%`, `vw`).
- Architect adaptive interfaces combining 1D Flexbox, 2D CSS Grid, media queries, and CSS container queries.
- Apply WCAG 2.2 accessibility standards for color contrast, focus visibility, and reduced motion preferences.

## 2.1 The Cascade, Specificity, and the Box Model

CSS resolves conflicting declarations through a deterministic algorithm: origin and `!important`, cascade layers (`@layer`), selector specificity, and finally source order. Specificity is calculated as a three-column tuple `(ID, Class/Attribute/Pseudo-class, Element/Pseudo-element)`. An inline `style` attribute outranks author stylesheet selectors, while a class selector `(0, 1, 0)` outranks any number of element selectors `(0, 0, N)`.

### 2.1.1 Border-Box Sizing and Design Tokens

By default, CSS applies `box-sizing: content-box`, where `padding` and `border` expand an element beyond its declared `width`. Modern stylesheets normalize all elements to `border-box` and centralize colors, spacing, and typography in CSS custom properties (`:root` variables).

```css
:root {
  --color-bg: #0f172a;
  --color-surface: #1e293b;
  --color-text: #f8fafc;
  --color-accent: #38bdf8;
  --radius-md: 0.75rem;
  --space-md: 1rem;
}

*, *::before, *::after {
  box-sizing: border-box;
}

body {
  margin: 0;
  font-family: system-ui, -apple-system, sans-serif;
  line-height: 1.6;
  background: var(--color-bg);
  color: var(--color-text);
}
```

![Figure 2.1: CSS Box Model, Flexbox, and CSS Grid Architecture](../diagrams/charts/fig-02-01-css-box-flexbox-grid-layout.svg)

*Figure 2.1: CSS Box Model, Flexbox, and CSS Grid Architecture*

## 2.2 Flexbox and CSS Grid Layouts

Choosing the right layout engine eliminates fragile floats and magic-number positioning:

- **Flexbox (`display: flex`)** governs one-dimensional alignment along a primary axis (`row` or `column`). Use it for navigation bars, button groups, media objects, and vertical centering.
- **CSS Grid (`display: grid`)** governs two-dimensional rows and columns simultaneously. Use it for overall page shells, dashboards, and responsive card catalogs.

### 2.2.1 Responsive Auto-Fit Grids and Container Queries

CSS Grid paired with `repeat(auto-fit, minmax(260px, 1fr))` adapts column counts fluidly without writing brittle breakpoints for every screen width. For reusable components embedded in sidebars or wide panels, `@container` queries respond to the parent container's width rather than the global viewport.

```css
.navbar {
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  align-items: center;
  gap: var(--space-md);
  padding: var(--space-md) 1.5rem;
}

.card-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 1.5rem;
  padding: 1.5rem;
}

.card-wrapper {
  container-type: inline-size;
}

@container (min-width: 420px) {
  .card {
    display: grid;
    grid-template-columns: 120px 1fr;
    gap: 1rem;
  }
}
```

## 2.3 Responsive Design and WCAG 2.2 Accessibility

Mobile-first design starts with a clean single-column baseline and layers enhancements via `@media (min-width: 768px)` and `@media (min-width: 1024px)`. Accessible interfaces also enforce three baseline WCAG 2.2 AA rules:

1. **Color Contrast:** Maintain at least `4.5:1` contrast for normal body text and `3:1` for large headings (18pt+ or 14pt+ bold) and UI boundaries.
2. **Visible Keyboard Focus:** Never remove focus outlines with `outline: none` without providing a high-contrast `:focus-visible` indicator.
3. **Motion Sensitivity:** Wrap non-essential animations inside `@media (prefers-reduced-motion: no-preference)`.

## 2.4 Modern CSS Architecture: Cascade Layers, Subgrid, and Fluid Typography

Large stylesheets often suffer from specificity wars where overrides escalate to `!important`. CSS **Cascade Layers (`@layer`)** establish explicit priority tiers regardless of selector specificity inside lower layers:

```css
@layer reset, tokens, layout, components, utilities;

@layer reset {
  *, *::before, *::after { box-sizing: border-box; }
}

@layer utilities {
  .sr-only {
    position: absolute;
    width: 1px;
    height: 1px;
    overflow: hidden;
    clip-path: inset(50%);
  }
}
```

### 2.4.1 Fluid Typography with `clamp()` and Logical Properties

Instead of jumping font sizes abruptly across three breakpoints, `clamp(min, preferred, max)` scales typography smoothly with viewport width while respecting user browser zoom:

```css
h1 {
  font-size: clamp(1.75rem, 2.5vw + 1rem, 3rem);
  margin-block-end: 1rem;
  padding-inline: 0.5rem;
}
```

Using CSS logical properties (`margin-block`, `padding-inline`, `inset-inline-start`) also ensures layouts mirror gracefully for right-to-left (RTL) languages.

## 2.5 Debugging Layout Overflow and Contrast

When an interface exhibits unexpected horizontal scrollbars on mobile viewports, inspect computed box widths in DevTools and check for fixed-width `px` containers, long unbroken `<code>` strings (`overflow-wrap: anywhere`), or missing `min-width: 0` on Grid/Flex children. Validate theme pairs (light and dark modes) with the DevTools contrast ratio inspector to guarantee WCAG 2.2 AA compliance across every interactive state (`:hover`, `:focus-visible`, `:disabled`).

## 2.6 Selectors, Combinators, Pseudo-Classes, and CSS Nesting

Mastering CSS selectors eliminates redundant utility classes and keeps HTML clean. Modern CSS supports six core selector families:

| Selector Type | Example | Matches |
|---|---|---|
| Attribute | `input[type="email"]`, `[data-status^="err"]` | Elements by attribute value or prefix |
| Combinators | `nav > a`, `h2 + p`, `h2 ~ p` | Direct child, adjacent sibling, general sibling |
| Structural Pseudo-Class | `li:nth-child(2n)`, `tr:last-child` | Elements by tree position |
| State Pseudo-Class | `button:hover`, `input:focus-visible`, `:disabled` | Interactive user states |
| Relational `:has()` | `.card:has(.badge-sale)` | Parent container matching a descendant condition |
| Pseudo-Elements | `.quote::before`, `p::first-line` | Virtual sub-elements for decorative styling |

Native **CSS Nesting** also allows grouping child and state rules inside their parent selector without a Sass preprocessor:

```css
.card {
  background: var(--color-surface);
  border-radius: var(--radius-md);
  &:hover {
    border-color: var(--color-accent);
  }
  &:has(.badge-alert) {
    border-left: 4px solid #fb7185;
  }
}
```

## 2.7 Positioning, Gradients, Transforms, and Keyframe Animations

CSS positioning controls how elements participate in or break out of normal document flow:

- **`relative`:** Offsets an element relative to itself while establishing a positioning anchor for `absolute` children.
- **`absolute`:** Removes an element from normal flow and anchors it to the nearest positioned ancestor (useful for badges and tooltips).
- **`fixed` & `sticky`:** Pins headers, navigation bars, or table headings relative to the viewport or scrolling container (`z-index` governs stacking order within a stacking context).

Combine `linear-gradient()`, hardware-accelerated `transform` (`translateY`, `scale`, `rotate`), `transition`, and `@keyframes` for smooth micro-interactions—always respecting `@media (prefers-reduced-motion: reduce)`:

```css
.hero-banner {
  background: linear-gradient(135deg, #0f172a 0%, #1e3a5f 60%, #0e7490 100%);
}

.action-btn {
  transition: transform 180ms ease, box-shadow 180ms ease;
}

.action-btn:hover {
  transform: translateY(-2px);
}

@keyframes pulseGlow {
  0%, 100% { opacity: 1; }
  50% { opacity: 0.65; }
}

@media (prefers-reduced-motion: no-preference) {
  .status-dot { animation: pulseGlow 2s infinite; }
}
```

## 2.8 CSS Custom Properties for Dynamic Theming and Responsive Architecture

CSS custom properties (`--var`) inherit down the DOM tree and can be updated at runtime by toggling a single `data-theme` attribute on `<html>`, eliminating duplicate stylesheet bundles:

```css
:root {
  --surface-bg: #ffffff;
  --surface-card: #f8fafc;
  --ink-primary: #0f172a;
  --ink-muted: #475569;
  --brand: #0284c7;
}

:root[data-theme="dark"] {
  --surface-bg: #0f172a;
  --surface-card: #1e293b;
  --ink-primary: #f8fafc;
  --ink-muted: #94a3b8;
  --brand: #38bdf8;
}

.layout-shell {
  display: grid;
  grid-template-columns: minmax(220px, 280px) minmax(0, 1fr);
  min-height: 100dvh;
  background: var(--surface-bg);
  color: var(--ink-primary);
}

@media (max-width: 820px) {
  .layout-shell {
    grid-template-columns: 1fr;
  }
}
```

Notice `minmax(0, 1fr)` on the main track: without `0` as the minimum track size, wide `<pre>` code blocks or tables inside CSS Grid expand the column beyond `100vw` and break mobile responsiveness.

![Figure 2.2: CSS Cascade Layers, Specificity, and Positioning Contexts](../diagrams/charts/fig-02-02-css-cascade-layers-selectors-positioning.svg)

*Figure 2.2: CSS Cascade Layers, Specificity, and Positioning Contexts*

Figure 2.2 maps the two-stage decision pipeline the browser CSS engine evaluates for every element. First, `@layer` order establishes broad architectural precedence (reset → tokens → layout → components → utilities) regardless of individual selector length. Within the winning layer, the `(ID, Class/Attribute, Element)` specificity tuple resolves conflicts, while positioning contexts (`relative`, `absolute`, `sticky`, `fixed`) and `z-index` determine visual layering on screen.

## Review Questions

1. Given selectors `#nav .link`, `.nav .item a:hover`, and `header nav ul li a`, rank them from highest to lowest specificity.
2. Why does `box-sizing: border-box` prevent horizontal overflow bugs when combining percentage widths with padding?
3. When should an engineer choose CSS Grid over Flexbox, and when do the two complement each other?
4. How do CSS `@container` queries improve component reusability compared to viewport `@media` queries?
5. What minimum WCAG 2.2 AA contrast ratios apply to standard body copy versus large display headings?
