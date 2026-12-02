# Core Web Vitals & UI Performance Engineering (`web.dev` / CrUX p75)

This reference defines the normative performance thresholds, sub-part diagnostics, rendering pipeline optimizations, font-loading rules, and CI/RUM enforcement gates for `desforge` interfaces. Performance is a functional UX requirement: slow visual rendering degrades perceived credibility, delayed input feedback breaks direct manipulation, and unexpected layout shifts cause mis-clicks and form errors.

All field targets are evaluated at the **75th percentile (p75)** of Real User Monitoring (RUM) page loads and Chrome User Experience Report (CrUX) distributions across both mobile and desktop form factors. Passing only on a fast developer workstation in Lighthouse lab mode does not satisfy the release gate.

---

## 1. Core Web Vitals p75 Thresholds & Sub-Part Diagnostics

| Metric | User Experience Dimension | Good (p75) | Needs Improvement (p75) | Poor (p75) | Measurement Scope |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **LCP** (Largest Contentful Paint) | Loading speed of primary viewport content | `<= 2.5s` (`2500ms`) | `2.5s – 4.0s` | `> 4.0s` | Time from `navigationStart` to render of largest visible image, video poster, or text block |
| **INP** (Interaction to Next Paint) | End-to-end responsiveness across full session | `<= 200ms` | `200ms – 500ms` | `> 500ms` | Worst (or 98th percentile on high-interaction pages) latency from click/tap/keydown to next painted frame |
| **CLS** (Cumulative Layout Shift) | Visual stability during load and interaction | `<= 0.10` | `0.10 – 0.25` | `> 0.25` | Maximum burst session window (max 5s duration, 1s gap) of unexpected layout shift scores |

### 1.1 LCP (Largest Contentful Paint) — Four Sub-Parts

Decompose every LCP measurement into four sequential phases so engineering fixes target the actual bottleneck rather than guessing:

$$\text{LCP} = \text{TTFB} + \text{Resource Load Delay} + \text{Resource Load Duration} + \text{Element Render Delay}$$

| LCP Sub-Part | Target Budget | Definition | Primary Root Causes |
| :--- | :--- | :--- | :--- |
| **1. TTFB** (Time to First Byte) | `<= 800ms` (ideal `<= 400ms` at CDN edge) | Time from navigation request to first byte of HTML response | Uncached SSR origin queries, multi-hop redirects (`301`/`302`), cold serverless functions, missing CDN edge caching |
| **2. Resource Load Delay** | `<= 10%` of LCP (`<= 250ms`, ideal `0ms`) | Gap between TTFB and when browser starts fetching the LCP resource | LCP image hidden in CSS `background-image`, injected late by client-side JS bundle, or marked `loading="lazy"` |
| **3. Resource Load Duration** | `<= 40%` of LCP (`<= 1000ms`) | Network transfer time of the LCP image or web font | Uncompressed PNG/JPEG, missing AVIF/WebP negotiation, oversized intrinsic dimensions, missing CDN / HTTP/3 |
| **4. Element Render Delay** | `<= 10%` of LCP (`<= 250ms`, ideal `< 100ms`) | Gap between resource download completion and visual paint | Render-blocking `<link rel="stylesheet">` or synchronous `<script>`, giant JS hydration blocking main thread, client-side animation hiding hero at `opacity: 0` |

#### LCP Engineering Fixes (Production Patterns)

1. **Make the LCP candidate immediately discoverable in raw SSR HTML**: Never hide the hero image inside a client-rendered JavaScript component or an external CSS `background-image`.
2. **Prioritize the LCP image and prohibit lazy-loading above the fold**: Set `fetchpriority="high"` and `decoding="sync"` (or omit `decoding="async"` on the hero) and NEVER apply `loading="lazy"` to the LCP candidate.
3. **Serve modern responsive formats (`AVIF -> WebP -> JPEG`)** with explicit `width`, `height`, `srcset`, and `sizes` attributes so the preload scanner picks the smallest adequate variant immediately.
4. **Preload only the true LCP asset** when it cannot be placed near the top of the HTML body (for example, a hero image referenced from a component lower in the DOM). Over-preloading competes for bandwidth and delays LCP.
5. **Stream SSR HTML** (`Transfer-Encoding: chunked` / React `renderToPipeableStream`) and avoid client-only loading spinners that obscure the primary headline or hero visual during hydration.

```html
<!-- GOOD: Immediately discoverable, high-priority, responsive AVIF/WebP/JPEG LCP hero -->
<head>
  <link
    rel="preload"
    as="image"
    href="/media/hero-1200.avif"
    imagesrcset="/media/hero-640.avif 640w, /media/hero-1200.avif 1200w, /media/hero-1600.avif 1600w"
    imagesizes="(max-width: 768px) 100vw, 1200px"
    fetchpriority="high"
  />
</head>
<body>
  <picture>
    <source
      type="image/avif"
      srcset="/media/hero-640.avif 640w, /media/hero-1200.avif 1200w, /media/hero-1600.avif 1600w"
      sizes="(max-width: 768px) 100vw, 1200px"
    />
    <source
      type="image/webp"
      srcset="/media/hero-640.webp 640w, /media/hero-1200.webp 1200w, /media/hero-1600.webp 1600w"
      sizes="(max-width: 768px) 100vw, 1200px"
    />
    <img
      src="/media/hero-1200.jpg"
      alt="Real-time design token validation dashboard showing contrast ratios"
      width="1200"
      height="675"
      fetchpriority="high"
      decoding="sync"
    />
  </picture>
</body>

<!-- BAD: Lazy-loaded LCP image, no dimensions, no modern formats, low fetch priority -->
<img src="/media/hero-raw-4k.png" loading="lazy" alt="Hero" />
```

---

### 1.2 INP (Interaction to Next Paint) — Three Sub-Parts

INP replaced FID (First Input Delay) because FID only measured the initial delay of the first interaction. INP measures the complete main-thread responsiveness of **every** discrete click, tap, and key press throughout the page lifecycle:

$$\text{INP} = \text{Input Delay} + \text{Processing Duration} + \text{Presentation Delay}$$

| INP Sub-Part | Target Budget | Definition | Primary Root Causes |
| :--- | :--- | :--- | :--- |
| **1. Input Delay** | `<= 50ms` | Time from hardware input event until event callback starts executing | Main thread occupied by Long Tasks (`> 50ms`), monolithic hydration, third-party tag managers, synchronous timers |
| **2. Processing Duration** | `<= 100ms` | Time spent executing all event handler callbacks (`pointerdown`, `click`, `keydown`, `input`) | Heavy synchronous state recomputation, unthrottled filter/search over thousands of rows, synchronous `localStorage` serialization |
| **3. Presentation Delay** | `<= 50ms` | Time from handler completion to browser layout, paint, and compositor frame commit | Forced synchronous layout (layout thrashing), massive DOM trees (`> 1,400` nodes), expensive CSS selectors, runtime CSS-in-JS stylesheet injection |

#### INP Engineering Fixes (Production Patterns)

1. **Break Long Tasks (`> 50ms`) with `scheduler.yield()` and graceful fallback**: Yield control back to the browser between independent chunks of work so pending user input and paint frames are never starved.
2. **Eliminate Forced Synchronous Layout (Layout Thrashing)**: Never interleave DOM geometric reads (`offsetHeight`, `getBoundingClientRect()`, `scrollTop`, `getComputedStyle()`) with DOM style mutations inside loops. Batch all reads first, then batch all writes.
3. **Enforce DOM Size Hygiene**: Keep rendered DOM strictly `< 1,400` total nodes, maximum nesting depth `< 32` levels, and no single parent container exceeding `60` direct children. Virtualize long tables, dropdowns, and feeds.
4. **Skip Offscreen Rendering with `content-visibility: auto`**: Apply `content-visibility: auto` paired with `contain-intrinsic-size` to below-the-fold sections so the browser bypasses layout and paint work until scroll proximity.
5. **Prefer Zero-Runtime CSS over Runtime CSS-in-JS**: Compiled CSS Modules, Vanilla Extract, or CSS Custom Properties avoid runtime style-tag parsing and full-document style recalculation on every interactive state toggle.
6. **Use Event Delegation, Debouncing, and Passive Listeners**: Attach one delegated listener on stable containers instead of hundreds of per-row listeners; mark `touchstart` and `wheel` listeners `{ passive: true }`; debounce search inputs (`150ms–250ms`) while keeping the input's own echo immediate.

```ts
// GOOD: Yielding to main thread so paint & input events stay under 50ms
export async function yieldToMain(): Promise<void> {
  if ("scheduler" in globalThis && "yield" in (globalThis as { scheduler?: { yield?: () => Promise<void> } }).scheduler!) {
    return (globalThis as unknown as { scheduler: { yield: () => Promise<void> } }).scheduler.yield();
  }
  return new Promise((resolve) => {
    setTimeout(resolve, 0);
  });
}

export async function processBatchedRows<T>(
  rows: readonly T[],
  applyRow: (item: T) => void,
  budgetMs = 32
): Promise<void> {
  let deadline = performance.now() + budgetMs;
  for (let i = 0; i < rows.length; i += 1) {
    applyRow(rows[i]);
    if (performance.now() >= deadline) {
      await yieldToMain();
      deadline = performance.now() + budgetMs;
    }
  }
}

// GOOD: Batch DOM reads before DOM writes (zero forced reflow)
export function syncCardHeights(cards: HTMLElement[]): void {
  const heights = cards.map((card) => card.getBoundingClientRect().height);
  const maxHeight = Math.max(...heights);
  for (const card of cards) {
    card.style.minHeight = `${Math.ceil(maxHeight)}px`;
  }
}

// BAD: Layout thrashing — forces synchronous style/layout recalculation on every iteration
export function syncCardHeightsBad(cards: HTMLElement[]): void {
  for (const card of cards) {
    const h = card.offsetHeight; // READ forces layout flush after previous WRITE
    card.style.minHeight = `${h + 16}px`; // WRITE invalidates layout
  }
}
```

```css
/* GOOD: Offscreen rendering bypass with intrinsic height reservation */
.below-fold-section {
  content-visibility: auto;
  contain-intrinsic-size: auto 640px;
}
```

---

### 1.3 CLS (Cumulative Layout Shift) — Formula & Stability Rules

A layout shift occurs whenever a visible element changes its starting position between two rendered frames without a preceding user interaction within `500ms`. Each unstable frame's score is:

$$\text{Layout Shift Score} = \text{Impact Fraction} \times \text{Distance Fraction}$$

- **Impact Fraction**: Union area of the shifted element's previous-frame bounding box and current-frame bounding box, divided by total viewport area.
- **Distance Fraction**: Greatest horizontal or vertical distance any unstable element moved in the frame, divided by the viewport's largest dimension ($\max(\text{viewport width}, \text{viewport height})$).
- **Session Window**: Shifts are summed within burst windows capped at `5s` total duration and closed after a `1s` gap with zero shifts; CLS equals the maximum session window score.

#### CLS Engineering Fixes (Production Patterns)

1. **Explicit Intrinsic Dimensions + CSS `aspect-ratio`**: Every `<img>`, `<video>`, `<svg>`, and `<iframe>` MUST declare `width` and `height` HTML attributes or an explicit CSS `aspect-ratio` container.
2. **Geometry-Matched Skeletons**: Loading skeletons MUST match the exact line-height, padding, border, and bounding height of the resolved component so replacing the skeleton produces `0.000` shift.
3. **Reserved Slots for Async Banners, Embeds, and Ads**: Never inject a consent banner, promo bar, or alert strip at the top of the document flow after first paint. Either reserve a fixed-height container (`min-height`) or render overlays in a fixed viewport layer (`position: fixed`).
4. **Composited-Only Animations**: Animate strictly `transform` and `opacity` (and `clip-path` when compositor-promoted). NEVER animate `top`, `left`, `width`, `height`, `margin`, `padding`, or `border-width`, which trigger main-thread layout recalculation on every frame and directly generate CLS.

```css
/* GOOD: Reserved media slot + composited-only accordion/drawer transition */
.media-frame {
  width: 100%;
  aspect-ratio: 16 / 9;
  overflow: hidden;
  background-color: var(--color-surface-subtle);
}

.media-frame > img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  display: block;
}

.toast-enter {
  transform: translate3d(0, 12px, 0);
  opacity: 0;
  transition: transform 200ms cubic-bezier(0.2, 0, 0, 1), opacity 200ms ease-out;
}

.toast-enter-active {
  transform: translate3d(0, 0, 0);
  opacity: 1;
}

/* BAD: Animating top/margin/height forces layout recalculation and CLS */
.toast-bad {
  margin-top: 12px;
  height: 0;
  transition: margin-top 200ms ease, height 200ms ease;
}
```

---

## 2. Web Font Loading Optimization

Unoptimized web fonts are simultaneously an LCP bottleneck (text remains invisible during FOIT) and a CLS generator (FOUT reflows every paragraph when metrics differ from the fallback font).

### 2.1 Mandatory Font Engineering Rules

1. **WOFF2 Only**: Modern browsers universally support WOFF2 (Brotli-compressed, ~30% smaller than WOFF). Drop legacy EOT, TTF, and WOFF1 fallbacks.
2. **Self-Host on First-Party Origin**: Avoid third-party font CDNs that add DNS, TCP, and TLS handshakes and prevent HTTP/2+ connection coalescing.
3. **Unicode-Range Subsetting**: Split font binaries by script (`latin`, `latin-ext`, `cyrillic`, `greek`) using `unicode-range` so Latin-only pages never download unused glyph tables.
4. **Strict Font File Count Discipline**: Ship `<= 2` to `3` total font files on initial route load (for example, 1 variable sans-serif WOFF2 + 1 italic or display WOFF2). Avoid loading 6+ static weight files.
5. **Choose `font-display: optional` vs. `font-display: swap` Deliberately**:
   - Use `font-display: optional` for body UI typography on performance-critical landing pages when zero font-swap CLS is paramount (browser uses the web font only if cached or downloaded within ~100ms block period; zero swap reflow).
   - Use `font-display: swap` paired with **exact fallback metric overrides** when brand typography must always render on first visit without layout shift.
6. **Eliminate Font-Swap CLS with Fallback Metric Overrides**: Define a local `@font-face` fallback using `size-adjust`, `ascent-override`, `descent-override`, and `line-gap-override` calibrated to match the web font's x-height, cap-height, and advance width.

```css
/* Primary self-hosted variable WOFF2 font (Latin subset) */
@font-face {
  font-family: "InterVar";
  src: url("/fonts/inter-var-latin.woff2") format("woff2-variations");
  font-weight: 100 900;
  font-style: normal;
  font-display: swap;
  unicode-range: U+0000-00FF, U+0131, U+0152-0153, U+02BB-02BC, U+02C6, U+02DA,
    U+02DC, U+0304, U+0308, U+0329, U+2000-206F, U+20AC, U+2122, U+2191, U+2193,
    U+2212, U+2215, U+FEFF, U+FFFD;
}

/* Calibrated system fallback preventing FOUT layout shift */
@font-face {
  font-family: "InterVar Fallback";
  src: local("Arial");
  size-adjust: 107.4%;
  ascent-override: 90.2%;
  descent-override: 22.5%;
  line-gap-override: 0%;
}

:root {
  --font-sans: "InterVar", "InterVar Fallback", system-ui, -apple-system, sans-serif;
}
```

---

## 3. Critical CSS, Bundling & Performance Budgets

### 3.1 Critical CSS Strategy

- Inline only the minimal above-the-fold CSS (`<= 14 KB` compressed — fitting inside the initial TCP congestion window) directly in `<head><style>...</style></head>` for SSR landing pages.
- Load non-critical stylesheet chunks asynchronously or via route-level code splitting so below-the-fold modals, tables, and charts never block First Contentful Paint or LCP.
- Purge unused utility classes at build time and forbid shipping monolithic CSS frameworks un-treeshaken.

### 3.2 Normative Performance Budgets (CI Release Gates)

Every production route MUST stay within these hard budgets on mobile (simulated Moto G Power / 4x CPU throttle / Slow 4G in CI, and real p75 in RUM):

| Resource / Timing Category | Hard Budget (Warning -> Fail) | Rationale |
| :--- | :--- | :--- |
| **Initial JavaScript (gzipped / Brotli)** | `<= 150 KB` warn, `<= 170 KB` fail | Prevents parse/compile/hydration CPU stall exceeding 50ms Long Task threshold on mid-tier mobile |
| **Initial CSS (gzipped / Brotli)** | `<= 25 KB` warn, `<= 30 KB` fail | Prevents render-blocking stylesheet fetch and style recalculation bloat |
| **LCP Hero Image / Media** | `<= 120 KB` warn, `<= 150 KB` fail | Keeps Resource Load Duration well below `1,000ms` on 4G mobile networks |
| **Web Font Payload (initial route)** | `<= 80 KB` total across `<= 3` WOFF2 files | Prevents font download contention with LCP image and reduces FOIT/FOUT window |
| **Total Initial Page Weight** | `<= 800 KB` warn, `<= 1,000 KB` fail | Caps total network transfer for fast cold-cache mobile loads |
| **Long Animation Frames (LoAF)** | `0` frames `> 100ms`; p95 frame `<= 50ms` | Protects smooth 60fps rendering and keeps INP `<= 200ms` |
| **DOM Node Count / Depth** | `<= 1,400` nodes, depth `<= 32` | Keeps layout and style recalculation cost deterministic |

---

## 4. Lighthouse CI & Real User Monitoring (`web-vitals`) Enforcement

Lab testing catches regressions before merge; RUM verifies real-world p75 compliance across actual user devices and networks. Both gates are mandatory.

### 4.1 Lighthouse CI Budget Configuration (`lighthouserc.json`)

```json
{
  "ci": {
    "collect": {
      "numberOfRuns": 3,
      "url": ["http://localhost:4173/", "http://localhost:4173/pricing"],
      "settings": {
        "preset": "mobile"
      }
    },
    "assert": {
      "assertions": {
        "largest-contentful-paint": ["error", { "maxNumericValue": 2500 }],
        "cumulative-layout-shift": ["error", { "maxNumericValue": 0.1 }],
        "total-blocking-time": ["error", { "maxNumericValue": 200 }],
        "resource-summary:script:size": ["error", { "maxNumericValue": 174080 }],
        "resource-summary:stylesheet:size": ["error", { "maxNumericValue": 30720 }],
        "resource-summary:total:size": ["error", { "maxNumericValue": 1024000 }],
        "dom-size": ["error", { "maxNumericValue": 1400 }]
      }
    }
  }
}
```

### 4.2 Real User Monitoring with `web-vitals` Attribution Build

Use the `web-vitals/attribution` package (~2 KB Brotli) to capture exact sub-part attribution (LCP element selector, INP interaction target and LoAF script, CLS largest shift source) and emit via the cookieless `sendBeacon` queue:

```ts
import { onCLS, onINP, onLCP, onTTFB, type MetricWithAttribution } from "web-vitals/attribution";

type CWVReporter = (payload: {
  metric_name: "LCP" | "INP" | "CLS" | "TTFB";
  value: number;
  rating: "good" | "needs-improvement" | "poor";
  navigation_type: string;
  attribution_target: string;
}) => void;

export function initCoreWebVitalsRUM(report: CWVReporter): void {
  const handle = (metric: MetricWithAttribution): void => {
    let target = "unknown";
    if (metric.name === "LCP") {
      target = metric.attribution.element ?? "unknown";
    } else if (metric.name === "INP") {
      target = metric.attribution.interactionTarget ?? "unknown";
    } else if (metric.name === "CLS") {
      target = metric.attribution.largestShiftTarget ?? "unknown";
    } else if (metric.name === "TTFB") {
      target = metric.navigationType;
    }

    report({
      metric_name: metric.name as "LCP" | "INP" | "CLS" | "TTFB",
      value: Math.round(metric.name === "CLS" ? metric.value * 1000 : metric.value) / (metric.name === "CLS" ? 1000 : 1),
      rating: metric.rating,
      navigation_type: metric.navigationType,
      attribution_target: target.slice(0, 120)
    });
  };

  onLCP(handle);
  onINP(handle);
  onCLS(handle);
  onTTFB(handle);
}
```

---

## 5. Anti-Patterns & Failure Modes

| Failure Mode | Symptom in Field Telemetry | Root Cause | Concrete Remediation |
| :--- | :--- | :--- | :--- |
| **Lazy-Loaded LCP Hero** | High LCP Resource Load Delay (`> 1,200ms`) despite fast TTFB | Developer added `loading="lazy"` to a shared `<Image>` component used in the hero | Add an explicit `priority?: boolean` prop that sets `loading="eager"` and `fetchpriority="high"` on above-the-fold candidates |
| **Third-Party Script Main-Thread Hijack** | p75 INP spikes `> 350ms` and LoAF frames exceed `200ms` | Synchronous marketing pixels, chat widgets, and invasive analytics suites executing during load and click handlers | Replace third-party trackers with first-party cookieless telemetry (`sendBeacon`); defer non-essential embeds behind user interaction facades |
| **Font-Swap Layout Reflow** | CLS `0.14–0.28` during initial second of page load | `font-display: swap` without calibrated fallback metric overrides | Add `size-adjust`, `ascent-override`, `descent-override`, and `line-gap-override` on a local fallback `@font-face`, or switch to `font-display: optional` |
| **Client-Side Hydration Gate on Hero** | Fast TTFB (`300ms`) but poor LCP (`3.8s`) with huge Element Render Delay | Hero wrapped in `if (!mounted) return <Spinner />` or CSS animation starting at `opacity: 0` waiting for JS | Render hero HTML directly from SSR at `opacity: 1` with zero JS gating |
| **Layout-Triggering Animations** | Dropped frames and CLS spikes during drawer/accordion transitions | Animating `height`, `top`, `left`, or `margin` instead of GPU-composited properties | Refactor transitions to `transform` and `opacity` exclusively; use CSS Grid `0fr -> 1fr` only when out-of-viewport reflow cannot occur |
| **Desktop-Only Lighthouse Greenwashing** | Lighthouse desktop score 99 while CrUX mobile p75 fails LCP and INP | Team tests unthrottled desktop builds and ignores real mobile RUM | Enforce Lighthouse CI mobile preset + weekly CrUX/RUM p75 mobile dashboards as release gates |
