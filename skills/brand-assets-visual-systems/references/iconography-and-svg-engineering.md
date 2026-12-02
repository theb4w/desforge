# Iconography & SVG Engineering Reference

> **Layer:** Layer 4 — Brand Assets & Visual Systems
> **Discipline:** Optical Icon Grids, Equal-Mass Keylines, SVG Optimization, Security & Accessibility
> **Primary Standards:** Material Design 3 Iconography Grid, Apple SF Symbols Optical Alignment, W3C SVG 2, WCAG 2.2 SC 1.1.1 / SC 1.4.11 / SC 2.5.8, WAI-ARIA 1.2

---

## 1. Optical Icon Grid Architecture

A cohesive icon family requires a strict coordinate canvas separating **outer optical trim (padding)** from the **inner live drawing area**. Drawing glyphs edge-to-edge to the `viewBox` boundary causes adjacent icons to collide visually, clips stroke caps, and eliminates room for optical overshoot.

### 1.1 Canonical ViewBox & Live-Area Matrix

| Grid Tier | `viewBox` Canvas | Trim Padding (Per Side) | Live Area | Primary UI Context | Stroke Weight |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Compact / Dense (`16px`)** | `0 0 16 16` | `1.0px` | `14 × 14px` | Data table cells, inline badges, tree chevrons, dense toolbars, breadcrumbs | `1.25px` (or `1.5px` high-contrast) |
| **Standard Inline (`20px`)** | `0 0 20 20` | `2.0px` (`1.5px` max overshoot) | `16 × 16px` | Form inputs, medium buttons (`36–40px` height), dropdown menu items, tabs | `1.5px` |
| **Default Touch / Toolbar (`24px`)** | `0 0 24 24` | `2.0px` | `20 × 20px` | Navigation bars, mobile bottom tabs, primary buttons, cards, modal actions | `1.75px` or `2.0px` |

> **Engineering Rule:** Never scale a `24×24` (`2px` stroke) icon down to `16×16` (`1.33px` fractional stroke) for dense data tables unless the design system explicitly accepts thin-weight degradation. Author a dedicated `16×16` optical size cut with simplified internal geometry and crisp pixel alignment—the same optical-size principle used in Apple SF Symbols and Heroicons (`mini`/`micro`).

Inspect the canonical standalone template at `assets/icon-construction-grid-24x24.svg` for the exact layered `24×24` coordinate system.

---

## 2. Equal-Optical-Mass Keylines (`24×24` Standard)

If every icon fills the full `20×20px` live area regardless of silhouette, a square (`400 px²`) visually overpowers a circle (`314.16 px²`) by **+27.3%**, making toolbar rows look uneven and amateurish. Keyline templates equalize **perceived visual area** across all four fundamental geometric archetypes:

| Keyline Archetype | `24×24` Canvas Coordinates | Dimensions | Corner Radius (`rx`) | Geometric Area ($\text{px}^2$) | Delta vs. Circle |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Circle** | `cx="12" cy="12" r="10"` | `Ø 20px` | Full circle | `314.16 px²` | `0.0%` (Baseline) |
| **Square** | `x="3" y="3" width="18" height="18"` | `18 × 18px` | `2px` | `320.57 px²` | `+2.0%` |
| **Vertical Rectangle** | `x="4" y="2" width="16" height="20"` | `16 × 20px` | `2px` | `316.57 px²` | `+0.8%` |
| **Horizontal Rectangle** | `x="2" y="4" width="20" height="16"` | `20 × 16px` | `2px` | `316.57 px²` | `+0.8%` |
| **Diagonal / 45° Forms** | Centered along `(2,2)–(22,22)` | Max span `20px` inside `Ø 20px` circle | Matches stroke | Bounded by circle envelope | Optical parity |

### 2.1 Mathematical Proof of Area Parity
For a rounded rectangle of width $W$, height $H$, and corner radius $r$:
$$A = W \cdot H - (4 - \pi)r^2$$
- **Square (`18×18`, `r=2`)**: $324 - (4 - 3.14159)(4) = 324 - 3.43 = 320.57\text{ px}^2$
- **Vertical/Horizontal Rect (`16×20`, `r=2`)**: $320 - 3.43 = 316.57\text{ px}^2$
- **Circle (`r=10`)**: $\pi \cdot 10^2 = 314.16\text{ px}^2$

All four keylines fall within a tight **`±2.1%` optical mass envelope**, guaranteeing uniform visual weight across every navigation bar and action row.

### 2.2 Optical Trim Allowance
Only pointed diagonal tips (e.g., an angled pencil nib, magnifying-glass handle, or notification slash) may extend up to `1px` into the `2px` trim zone—never touching the `0` or `24` viewport edge so stroke caps never clip.

---

## 3. Stroke, Geometry & Pixel-Grid Snapping Specification

### 3.1 Stroke Caps, Joins & Brand Token Coherence
Icon geometry MUST mirror the brand's Layer 2/3 typographic and surface radius personality:

| Brand Personality | `stroke-linecap` | `stroke-linejoin` | Outer Corner Radius (`24px` grid) | Inner Corner Radius |
| :--- | :--- | :--- | :--- | :--- |
| **Friendly / Modern SaaS** (e.g., Lucide, Tabler) | `round` | `round` | `2px` (`--radius-sm` aligned) | `0.5px–1px` or sharp |
| **Technical / Precision / Editorial** (e.g., Carbon, Geist) | `butt` or `square` | `miter` (`stroke-miterlimit="4"`) | `0px` or `1px` | `0px` |
| **Geometric / Playful** | `round` | `round` | `3px` | `1.5px` |

- **Rule of Consistency**: Never mix `stroke-linecap="round"` and `stroke-linecap="butt"` within the same icon family, and never mix variable stroke weights (`1.5px` and `2.5px`) inside a single `24×24` icon unless intentionally creating a secondary duotone accent layer.

### 3.2 Pixel-Grid Snapping Math (Eliminating Subpixel Blur)
In SVG, strokes expand **equally (`50%` / `50%`)** on both sides of a mathematical path centerline. On standard 1x displays (`devicePixelRatio = 1`), misaligning odd vs. even stroke widths splits a crisp line across two physical pixel rows, turning `#111827` into muddy `#888B93`:

- **Even Stroke Width (`stroke-width="2"`)**: Place horizontal and vertical centerlines on **whole integers** (`x="4"`, `y="12"`). A `2px` stroke centered at `x="4"` spans `[3.0, 5.0]`—filling exactly 2 whole pixels with zero blur.
- **Odd Stroke Width (`stroke-width="1"` or `"3"`)**: Place horizontal and vertical centerlines on **half-pixels** (`x="4.5"`, `y="12.5"`). A `1px` stroke centered at `x="4.5"` spans `[4.0, 5.0]`—filling exactly 1 whole pixel crisply.
- **Fractional Stroke (`stroke-width="1.5"` on `20×20`)**: Align outer edges to integer boundaries where possible (centerline at `x="3.75"` for a left edge at `3.0`, or `x="16.25"` for a right edge at `17.0`) so outer silhouettes remain razor-sharp on `1x` and `2x` displays.

---

## 4. Outline vs. Filled Semantics & Bidirectional (RTL) Mirroring

### 4.1 Outline vs. Filled State Signaling
Use outline and filled variants systematically to encode **interactive state**, never as random visual decoration:

| UI State | Canonical Variant | Engineering Rationale |
| :--- | :--- | :--- |
| **Default / Inactive / Unselected** | **Outline** (`fill="none"`, `stroke="currentColor"`) | Lower visual ink density keeps toolbars and navigation scannable without competing with primary CTAs. |
| **Active / Selected / Favorited / Bookmarked** | **Filled** (`fill="currentColor"`) | High luminance mass immediately signals current route or toggled state without relying on color alone (WCAG 1.4.1). |
| **Inline Micro Status Badges (`<= 14px`)** | **Filled** (with knocked-out interior symbol) | Solid silhouettes maintain `>= 3:1` contrast and legibility better than thin `1px` outlines at micro sizes. |

- **Optical Weight Parity**: A filled `20×20` silhouette looks substantially heavier than a `2px`-stroke `20×20` outline. When authoring filled counterparts, keep exterior dimensions identical to the outline's **outer stroke boundary** (not expanded beyond it) and preserve generous interior negative-space cutouts (`>= 2px` wide) so filled icons do not overpower adjacent outline siblings.

### 4.2 Bidirectional (RTL) Mirroring Rules
In Right-to-Left locales (`ar`, `he`, `fa`, `ur`), reading and temporal progression flow from right to left. Apply CSS horizontal mirroring (`transform: scaleX(-1)`) **strictly** to directional icons while protecting universal/physical icons from distortion.

| Mirror in RTL (`rtlMirror: true`) | NEVER Mirror in RTL (`rtlMirror: false`) |
| :--- | :--- |
| Directional arrows (`arrow-left`, `arrow-right`, `chevron-right`) | Clocks, timers, history rewind (clockwise time is universal) |
| Navigation (`back`, `forward`, `external-link`, `log-out`, `reply`, `send`) | Checkmarks (`✓`), cross/close (`×`), plus (`+`), minus (`−`) |
| Text formatting (`align-left`, `indent`, `bullet-list`, `quote`) | Media playback controls (`play`, `pause`, `fast-forward`, `volume` unless localized player layout reverses timeline) |
| Linear progress (`step-forward`, `undo`, `redo`, `trending-up` chart when time axis flips) | Musical notes, currency symbols, brand logomarks, physical right-handed tools (scissors, padlock, magnifying glass) |
| Sidebar collapse/expand (`panel-left-open`) | Question mark (use locale-specific glyph `؟` for Arabic, never a mirrored Latin `?` in Hebrew) |

```css
/* Canonical Logical RTL Mirroring Rule */
[dir="rtl"] .icon[data-rtl-mirror="true"] {
  transform: scaleX(-1);
}
```

---

## 5. SVG Engineering, Optimization, Security & Delivery

### 5.1 Canonical SVGO Pipeline (`svgo.config.mjs`)
Every source SVG exported from Figma or Illustrator contains bloated editor metadata, redundant groups, excessive decimal precision, and hardcoded hex fills. Run SVGO deterministically in CI before bundling:

```js
// svgo.config.mjs — desforge Canonical Icon Optimization Pipeline
export default {
  multipass: true,
  js2svg: { indent: 2, pretty: false },
  plugins: [
    {
      name: "preset-default",
      params: {
        overrides: {
          // NEVER remove viewBox — required for responsive scaling
          removeViewBox: false,
          // Preserve accessible <title> and <desc> when present
          removeTitle: false,
          removeDesc: false,
          cleanupNumericValues: { floatPrecision: 2 },
          convertPathData: { floatPrecision: 2 },
        },
      },
    },
    "removeDimensions", // Strips hardcoded width/height so CSS/props control size
    "removeScriptElement", // Security: strips <script>
    "removeStyleElement", // Security/theming: strips inline <style> in icons
    {
      name: "removeAttrs",
      params: {
        attrs: [
          "data-name",
          "class",
          "id",
          "on.*", // Security: strips onload, onclick, onerror
          "xml:space",
        ],
      },
    },
    {
      name: "addAttributesToSVGElement",
      params: {
        attributes: [
          { fill: "none" },
          { stroke: "currentColor" },
          { "stroke-width": "2" },
          { "stroke-linecap": "round" },
          { "stroke-linejoin": "round" },
        ],
      },
    },
  ],
};
```

### 5.2 SVG Security Sanitization Mandate
SVG is an executable XML dialect capable of full DOM access and XSS when rendered inline. Enforce these security gates on all third-party or user-uploaded SVGs:
1. **Forbidden Elements**: Reject or strip `<script>`, `<foreignObject>`, `<iframe >`, `<object>`, `<embed>`, `<animate>` targeting `href`, and `<set>`.
2. **Forbidden Attributes**: Strip every `on*` event handler (`onload`, `onerror`, `onclick`, `onmouseover`) and any `href` / `xlink:href` containing `javascript:` or `data:text/html`.
3. **External `<use>` Restriction**: Never allow `<use href="https://untrusted-cdn/sprite.svg#id">`; restrict `<use>` strictly to same-origin sprites or inline `#symbol-id` references to prevent cross-origin injection and CORS failures.

### 5.3 Delivery Architecture Comparison (Why Icon Fonts Fail)

| Delivery Strategy | Bundle & Caching | Theming & Multi-Color | Accessibility & Reliability | Verdict |
| :--- | :--- | :--- | :--- | :--- |
| **Tree-Shakeable React/TS SVG Components** | Optimal: only imported icons enter the JS chunk (`~150–400 B` gzipped each) | Full `currentColor`, CSS vars, duotone, CSS transitions | Full ARIA control, zero FOUT, crisp subpixel rendering | **Recommended Default** for SPAs and component libraries |
| **Inline/Same-Origin SVG `<symbol>` Sprite** | Single cached `.svg` file; tiny HTML `<use href="/sprite.svg#icon-id">` | Full `currentColor` + CSS custom properties across shadow boundary | Full ARIA control, zero JS runtime overhead | **Recommended** for MPA/SSR/static sites with `>= 40` shared icons |
| **External `<img src="icon.svg">`** | Browser-cached; sandboxed (scripts disabled) | Cannot inherit `currentColor` or CSS tokens | Native `alt` support; no DOM bloat | Use ONLY for multi-color brand illustrations or third-party logos |
| **Icon Fonts (`@font-face` PUA glyphs)** | Loads entire unused glyph sheet (`50–250 KB`) | Monochrome only; broken baseline alignment | **Fails:** FOUT renders tofu boxes (`□`); screen readers speak PUA gibberish; breaks when users override fonts for dyslexia (OpenDyslexic) | **Prohibited** in `desforge` |

---

## 6. Integral Icon Accessibility & Hit Target Engineering

### 6.1 Decorative vs. Standalone Semantic Icons
- **Decorative Icon (Adjacent to Visible Text Label)**: Inside `<button><Icon /> Save Changes</button>`, the icon is redundant. Hide it from assistive technology with `aria-hidden="true" focusable="false"` (the `focusable="false"` attribute prevents legacy IE/Edge tab stops inside SVGs).
- **Standalone Interactive Icon Button (No Visible Text)**: Place the accessible name on the **interactive parent** (`<button type="button" aria-label="Close dialog">`), NOT only inside the SVG, and mark the SVG `aria-hidden="true" focusable="false"`.
- **Standalone Informative Non-Interactive Icon** (e.g., a status indicator in a table cell without adjacent text): Set `role="img"` on `<svg>` and provide either `aria-label="Verified"` or a child `<title>` bound via `aria-labelledby`.

### 6.2 Contrast & Hit Target Compliance (WCAG 2.2)
- **Non-Text Contrast (WCAG 2.2 SC 1.4.11)**: Every meaningful icon (standalone controls, status badges, input adornments) MUST achieve **`>= 3:1`** luminance contrast against its adjacent background in default, hover, active, and dark-mode states.
- **Target Size Wrapping (WCAG 2.2 SC 2.5.8 & SC 2.5.5)**: A `16×16px` or `20×20px` icon MUST NEVER be its own bare hit target. Wrap clickable icons in a `<button>` with a minimum hit area of **`24×24px`** (WCAG 2.2 AA floor) and **`44×44px`** (`48×48dp` Android / `44×44pt` iOS) for touch targets while keeping the visual glyph at `16–24px`.

### 6.3 Production Accessible React/TypeScript `<Icon>` Wrapper
```tsx
import type { SVGProps } from "react";

export interface IconProps extends Omit<SVGProps<SVGSVGElement>, "children"> {
  /** Rendered optical size in CSS pixels; matches dedicated grid cuts. */
  size?: 16 | 20 | 24;
  /** Accessible name ONLY when the icon stands alone without adjacent text. */
  label?: string;
  /** Flip horizontally in Right-to-Left locales (directional icons only). */
  rtlMirror?: boolean;
  children: React.ReactNode;
}

export function Icon({
  size = 24,
  label,
  rtlMirror = false,
  className = "",
  children,
  ...rest
}: IconProps) {
  const isDecorative = !label;

  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      width={size}
      height={size}
      viewBox={`0 0 ${size} ${size}`}
      fill="none"
      stroke="currentColor"
      strokeWidth={size === 16 ? 1.25 : size === 20 ? 1.5 : 2}
      strokeLinecap="round"
      strokeLinejoin="round"
      aria-hidden={isDecorative ? "true" : undefined}
      role={isDecorative ? undefined : "img"}
      aria-label={label}
      focusable="false"
      data-rtl-mirror={rtlMirror ? "true" : undefined}
      className={`icon ${className}`.trim()}
      {...rest}
    >
      {children}
    </svg>
  );
}
```

---

## 7. Good vs. Bad Comparisons & Anti-Patterns / Failure Modes

### 7.1 Good vs. Bad Icon Button Markup
```html
<!-- BAD: Icon font PUA glyph, no accessible name, 16x16 tiny hit target, clickable <span> -->
<span class="fa fa-trash" onclick="deleteRow()"></span>

<!-- GOOD: Native button, 44x44 touch target, explicit aria-label, decorative inline SVG -->
<button type="button" class="icon-btn" aria-label="Delete invoice #1042">
  <svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="currentColor"
       stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"
       aria-hidden="true" focusable="false">
    <path d="M3 5h14M8 5V3.5a1 1 0 0 1 1-1h2a1 1 0 0 1 1 1V5m2 0v11a1.5 1.5 0 0 1-1.5 1.5h-7A1.5 1.5 0 0 1 6 16V5" />
  </svg>
</button>
```

### 7.2 Anti-Patterns & Failure Modes

| Failure Mode | Observable Symptom | Root Cause | Deterministic Fix |
| :--- | :--- | :--- | :--- |
| **Optical Weight Mismatch** | Square icons look 25% larger than circular icons in the same sidebar. | Every icon stretched to fill the full `20×20` live box instead of using keylines. | Constrain icons to equal-mass keylines (`Ø20` circle, `18×18` square, `16×20` / `20×16` rects). |
| **Subpixel Stroke Fuzziness** | `1px` or `1.5px` strokes look blurry and grey on 1080p monitors. | Odd stroke centered on integer coordinates (`x="4"`) spanning two pixel columns. | Snap odd strokes to `.5px` coordinates (`x="4.5"`) and even strokes (`2px`) to integers (`x="4"`). |
| **Broken RTL Mirroring** | Checkmarks, clocks, or brand logos render backwards in Arabic/Hebrew UIs. | Blanket `[dir="rtl"] svg { transform: scaleX(-1); }` rule applied globally. | Mirror strictly on opt-in `[data-rtl-mirror="true"]` directional icons only. |
| **Hardcoded Hex Fills Breaking Dark Mode** | Icons stay `#111827` on `#0B0D12` dark surfaces and become invisible. | Raw Figma export committed without replacing hex fills with `currentColor`. | Enforce SVGO pipeline stripping hardcoded fills and setting `stroke="currentColor"`. |
| **Missing `viewBox` Clipping** | Resizing an icon via CSS `width: 16px` crops the bottom-right corner instead of scaling. | SVGO `removeViewBox` left enabled or width/height exported without `viewBox`. | Set `removeViewBox: false` in `svgo.config.mjs` and assert `viewBox` presence in CI tests. |
| **Inline SVG XSS Exposure** | Malicious user-uploaded or third-party SVG executes JavaScript in app origin. | Unsanitized SVG injected via `dangerouslySetInnerHTML`. | Run strict allowlist sanitizer (DOMPurify SVG profile) or SVGO security rules; forbid `<script>`, `on*`, and `<foreignObject>`. |
