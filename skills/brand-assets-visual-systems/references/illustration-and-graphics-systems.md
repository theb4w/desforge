# Illustration and Graphics Systems

An engineering and art-direction specification for scalable vector illustration architectures, perspective governance, token-driven multi-theme SVG engineering, and accessible data visualization (DataViz). Every rule in this manual is designed to eliminate visual drift across product surfaces and enforce WCAG 2.2 Level AA compliance on non-text graphics.

---

## 1. Vector Illustration System Architecture

Product illustrations are functional communication artifacts, not arbitrary decoration. They reduce cognitive load during onboarding, clarify empty states, and anchor conceptual models. To scale across dozens of screens and multiple contributors, an illustration system must enforce strict size tiers, geometric construction ratios, and modular asset composition.

### 1.1 Size Tiers and Functional Roles

| Tier | Canvas Bounds (px) | Primary UI Surfaces | Visual Complexity Budget | Stroke Scale Rule |
| :--- | :--- | :--- | :--- | :--- |
| **Micro-Spot** | `48 x 48` to `80 x 80` | Inline alerts, badges, compact feature cards, toast accents | 1 focal object, max 3 color tokens, zero background scenery | `1.5px` optical stroke on `64px` artboard |
| **Spot Illustration** | `96 x 96` to `160 x 160` | Empty states, onboarding steps, modal headers, plan cards | 1 primary subject + 1 contextual prop, subtle ground plane | `2.0px` optical stroke on `128px` artboard |
| **Feature / Section** | `240 x 180` to `360 x 270` | Feature highlights, marketing split-blocks, upgrade banners | 1–2 characters or compound UI abstraction + structured backdrop | `2.0px–2.5px` stroke on `320px` artboard |
| **Hero / Editorial** | `480 x 320` to `720 x 480+` | Landing page heroes, editorial articles, release announcements | Full narrative scene with foreground, midground, and background depth planes | `2.5px` primary contour, `1.5px` secondary detail lines |

### 1.2 Geometric Construction Rules

Visual unity across illustrations authored by different designers requires mathematical constraints rather than subjective taste:

1. **Artboard Grid and Keylines:** Author all spot illustrations on an `8px` base grid with a `4px` sub-grid. Enforce a `12.5%` safe margin (`16px` on a `128px` artboard) so focal silhouettes maintain consistent optical weight when placed side-by-side in card grids.
2. **Stroke-Weight-to-Canvas Ratio:** Maintain a constant `1.5%` to `1.8%` stroke-to-artboard ratio (for example, `2px` on a `128px` canvas). Never scale a `48px` spot illustration up to `480px` without redrawing or decoupling stroke thickness; oversized strokes read as clumsy, while sub-pixel hairline strokes blur on `1x` displays. Use `stroke-linecap="round"` and `stroke-linejoin="round"` consistently (or strictly `miter` with `stroke-miterlimit="4"` for brutalist/geometric brands) across the entire library.
3. **Corner Radii Grammar:** Define exactly three corner radius tiers aligned with the UI component radius tokens (`--radius-sm`, `--radius-md`, `--radius-lg`):
   - Inner mechanical details: `2px`
   - Primary object corners: `6px` to `8px`
   - Container frames and backdrop blobs: `16px` to `24px`
4. **Unified Light Source and Shadow Plane:** Fix a single global light angle across the entire brand (for example, top-left at `135°` casting shadows down-right at `-45°`). Ground shadows must use a flat, uniform opacity token (`--color-illus-shadow`) rather than blurry Gaussian drop shadows (`feGaussianBlur`), which degrade SVG rendering performance and clash with crisp vector geometry.
5. **Modular Component Library:** Decompose scenes into reusable, versioned vector primitives stored in a shared library:
   - **Anatomical / Character Primitives:** Standardized head-to-body ratio (for example, `1:6.5` editorial or `1:4.5` friendly), consistent limb taper, and a diverse library of interchangeable heads, hands, poses, and assistive devices.
   - **Object & UI Primitives:** Pre-built abstracted cards, charts, cursors, folders, and device frames that mirror the product's actual interface grammar.
   - **Backdrop Containers:** Controlled geometric frames (soft arches, dotted grids, subtle horizon lines) that anchor scenes without competing with foreground subjects.

---

## 2. Perspective and Visual Consistency

Mixing incompatible projection geometries across screens breaks spatial coherence and signals an uncurated stock-asset collage. Every design system must commit to a single primary projection idiom and codify when secondary idioms are permitted.

### 2.1 Projection Idioms Comparison

| Idiom | Mathematical / Geometric Rule | Best Fit | Risks and Constraints |
| :--- | :--- | :--- | :--- |
| **Orthographic / Flat (2D)** | Zero vanishing points; faces parallel to the picture plane (`0°` and `90°` axes). Depth conveyed strictly via overlap and value contrast. | Spot illustrations, empty states, editorial metaphors, fast responsive scaling. | Can feel sterile if lacking tactile value hierarchy or thoughtful silhouette contrast. |
| **Isometric (Axonometric 30°)** | Three axes separated by `120°`; horizontal edges projected at exact `30°` and `-30°` from horizontal (SSR transform: rotate `±30°`, skew `±30°`, scale Y by `0.86062`). | Cloud architecture diagrams, infrastructure topologies, multi-layer system maps, hardware/spatial UI. | High authoring cost; mixing `30°` isometric objects with `26.565°` dimetric pixel-art angles creates immediate visual discord. |
| **2.5D Layered Depth** | Flat orthographic planes stacked along an implied Z-axis using fixed offset vectors (for example, `+8px X, +8px Y`) and elevation tone steps. | Product UI abstractions, workflow cards, SaaS feature explanations. | Overusing drop shadows or exceeding 3 depth planes turns scenes into muddy visual clutter. |

### 2.2 Cross-Screen Consistency Rules

- **One Idiom Per Layer:** Never place an isometric `30°` server stack next to a flat orthographic character in the same feature grid. If a technical brand uses isometric diagrams for infrastructure documentation and flat 2D spots for empty states, document the exact boundary in governance rules so the two idioms never share a viewport.
- **Scale Proportionality:** When depicting humans alongside abstracted UI cards, maintain a fixed scale ratio (for example, a character's height equals `1.2x` to `1.5x` the card height) so figures do not appear giant on one screen and miniature on the next.

---

## 3. Token-Driven Illustration Theming

Hard-coded hex fills inside exported SVGs (`fill="#2563EB"`) force teams to maintain duplicate Light, Dark, High-Contrast, and Multi-Brand illustration sets. Instead, inline or symbol-referenced SVGs must bind every fill and stroke to semantic CSS custom properties backed by W3C DTCG tokens.

### 3.1 Semantic Illustration Token Contract

Define a compact 6-to-8 token palette dedicated to illustrations so every asset adapts automatically across themes:

```css
:root {
  --color-illus-canvas: #ffffff;
  --color-illus-surface: #f1f5f9;
  --color-illus-surface-elevated: #e2e8f0;
  --color-illus-ink: #0f172a;
  --color-illus-ink-muted: #64748b;
  --color-illus-accent: #2563eb;
  --color-illus-accent-subtle: #dbeafe;
  --color-illus-shadow: rgb(15 23 42 / 0.08);
}

[data-theme="dark"] {
  --color-illus-canvas: #0b1120;
  --color-illus-surface: #1e293b;
  --color-illus-surface-elevated: #334155;
  --color-illus-ink: #f8fafc;
  --color-illus-ink-muted: #94a3b8;
  --color-illus-accent: #60a5fa;
  --color-illus-accent-subtle: #1e3a8a;
  --color-illus-shadow: rgb(0 0 0 / 0.35);
}

/* Windows High Contrast / Forced Colors Mode (WCAG 1.4.11) */
@media (forced-colors: active) {
  :root {
    --color-illus-canvas: Canvas;
    --color-illus-surface: Canvas;
    --color-illus-surface-elevated: Canvas;
    --color-illus-ink: CanvasText;
    --color-illus-ink-muted: GrayText;
    --color-illus-accent: Highlight;
    --color-illus-accent-subtle: Canvas;
    --color-illus-shadow: transparent;
  }
}
```

### 3.2 Production Tokenized SVG Implementation

Decorative illustrations must carry `aria-hidden="true"` and `focusable="false"`. Meaningful standalone illustrations require `role="img"` and an accessible name via `<title>` linked by `aria-labelledby`.

```html
<svg
  viewBox="0 0 128 128"
  width="128"
  height="128"
  fill="none"
  xmlns="http://www.w3.org/2000/svg"
  aria-hidden="true"
  focusable="false"
  class="illus-spot"
>
  <!-- Ground shadow plane -->
  <ellipse cx="64" cy="108" rx="42" ry="6" fill="var(--color-illus-shadow)" />

  <!-- Base document container -->
  <rect
    x="26"
    y="22"
    width="76"
    height="82"
    rx="8"
    fill="var(--color-illus-surface)"
    stroke="var(--color-illus-ink)"
    stroke-width="2"
    stroke-linejoin="round"
  />

  <!-- Accent header bar -->
  <rect
    x="38"
    y="36"
    width="36"
    height="10"
    rx="4"
    fill="var(--color-illus-accent-subtle)"
    stroke="var(--color-illus-accent)"
    stroke-width="2"
  />

  <!-- Abstracted content lines -->
  <path
    d="M38 60H90M38 72H78M38 84H64"
    stroke="var(--color-illus-ink-muted)"
    stroke-width="2"
    stroke-linecap="round"
  />
</svg>
```

> **Note on `<img>` vs. Inline SVG:** Browsers isolate external `<img src="spot.svg">` documents from host-page CSS custom properties. To enable dynamic CSS variable theming and `forced-colors` adaptation, render tokenized illustrations as inline `<svg>` components (React/Vue/Web Components) or `<svg><use href="#spot-id" /></svg>` referencing an inline sprite sheet.

---

## 4. Accessible Data Visualization (DataViz) Engineering

Data visualization translates quantitative records into pre-attentive visual channels (position, length, angle, area, luminance, hue). Grounded in Edward Tufte (*The Visual Display of Quantitative Information*, 2001), Tamara Munzner (*Visualization Analysis and Design*, 2014), and Stephen Few (*Show Me the Numbers*, 2012), engineering-grade charts maximize **data-ink ratio**, eliminate **chartjunk**, enforce **honest scaling**, and guarantee full **WCAG 2.2 accessibility**.

### 4.1 Chart Type Selection Matrix

Following Munzner's effectiveness ranking (position along a common scale is the most accurate perceptual channel; area and color hue are significantly less precise):

| Analytical Task | Primary Recommended Chart | Secondary / High-Density Alternative | Avoid |
| :--- | :--- | :--- | :--- |
| **Categorical Comparison** | Horizontal or vertical bar chart (sorted by value) | Cleveland dot plot, lollipop chart | 3D bar charts, bubble charts, radar charts for > 5 metrics |
| **Time-Series / Trend** | Line chart (continuous time intervals) | Slopegraph (2 time points), small-multiple sparklines | Stacked area charts when comparing non-baseline series |
| **Distribution** | Histogram (continuous bins), box-and-whisker plot | Violin plot, beeswarm / strip plot | Pie charts, bar charts hiding variance |
| **Part-to-Whole / Composition** | 100% stacked horizontal bar chart, waffle chart | Donut chart (strictly <= 4 slices, sorted clockwise from 12 o'clock) | Multi-slice pie charts (> 5 slices), 3D exploded pies |
| **Relationship / Correlation** | Scatter plot (with optional regression trendline) | Hexbin plot or 2D density heatmap (for > 2,000 points) | Dual-axis line charts with arbitrary independent scales |
| **Hierarchical Composition** | Treemap (with direct labels) | Sunburst diagram, indented tabular bar chart | Unlabeled nested circles |

### 4.2 Maximizing Data-Ink Ratio Without Chartjunk

Tufte defines the **data-ink ratio** as the proportion of a graphic's ink devoted to non-redundant display of data information. Apply these concrete reduction rules:

- **Remove Non-Data Ink:** Eliminate heavy outer chart borders, dark full-opacity gridlines, gradient bar fills, drop shadows behind bars, and redundant legends when direct inline series labels fit cleanly.
- **Subtle Reference Scaffolding:** Style horizontal gridlines at `1px` using a low-contrast structural token (for example, `stroke-opacity: 0.12` or `--color-border-subtle`), leaving high contrast (`>= 3:1` against background per WCAG 1.4.11) strictly for data marks and axis labels.
- **Direct Labeling Over Legend Hunting:** Place series names directly at the right terminus of line charts and values directly above or inside bars to eliminate eye-saccade ping-pong between the plot area and a distant legend.

### 4.3 Colorblind-Safe Categorical, Sequential, and Diverging Palettes

Approximately 8% of males and 0.5% of females exhibit color vision deficiency (CVD), predominantly deuteranopia and protanopia (red-green confusion) and tritanopia (blue-yellow confusion). Never rely on default rainbow or raw red/green palettes.

#### Okabe-Ito 8-Color Categorical Palette (Universal Gold Standard)

Designed by Masataka Okabe and Kei Ito (2002) to remain perceptually distinct across deuteranopia, protanopia, tritanopia, and grayscale printing:

| Slot | Color Name | Hex | RGB | Recommended Role |
| :---: | :--- | :--- | :--- | :--- |
| 1 | Orange | `#E69F00` | `230, 159, 0` | Primary highlight / Warning series |
| 2 | Sky Blue | `#56B4E9` | `86, 180, 233` | Secondary categorical series |
| 3 | Bluish Green | `#009E73` | `0, 158, 115` | Positive / Target series |
| 4 | Yellow | `#F0E442` | `240, 228, 66` | High-luminance accent (requires dark outline on light bg) |
| 5 | Blue | `#0072B2` | `0, 114, 178` | Primary default series |
| 6 | Vermillion | `#D55E00` | `213, 94, 0` | Alert / Negative / Threshold series |
| 7 | Reddish Purple | `#CC79A7` | `204, 121, 167` | Comparative / Benchmark series |
| 8 | Black | `#000000` | `0, 0, 0` | Reference line / Baseline / Ink |

#### Paul Tol Bright and Muted Categorical Palettes

- **Paul Tol Bright (7 colors):** `#4477AA` (Blue), `#EE6677` (Red), `#228833` (Green), `#CCBB44` (Yellow), `#66CCEE` (Cyan), `#AA3377` (Purple), `#BBBBBB` (Grey).
- **Paul Tol Muted (9 colors, high-density charts):** `#332288` (Indigo), `#88CCEE` (Cyan), `#44AA99` (Teal), `#117733` (Green), `#999933` (Olive), `#DDCC77` (Sand), `#CC6677` (Rose), `#882255` (Wine), `#AA4499` (Purple).

#### Perceptually Uniform Sequential Ramps (Heatmaps and Choropleths)

- **Viridis (5-stop reference):** `#440154` → `#3B528B` → `#21918C` → `#5EC962` → `#FDE725` (monotonic luminance progression; legible in grayscale and deuteranopia/protanopia).
- **Cividis (5-stop reference, Nuñez et al., 2018):** `#00204D` → `#414D6B` → `#7C7B78` → `#BCAF6F` → `#FFEA46` (optimized specifically for full perceptual uniformity under all forms of red-green CVD).

### 4.4 Mandatory Redundant Encoding (WCAG 1.4.1 + SC 1.4.11)

Even with a colorblind-safe palette, **WCAG 1.4.1 (Use of Color)** prohibits using hue as the sole visual means of conveying information, and **WCAG 1.4.11 (Non-Text Contrast)** mandates a minimum `3:1` contrast ratio between adjacent graphical objects and their background.

Every multi-series chart must pair color with at least one non-chromatic encoding:

1. **Line Charts:** Distinct `stroke-dasharray` patterns (solid `none`, dashed `6 4`, dotted `2 3`, dash-dot `8 3 2 3`) plus distinct vertex markers (`circle`, `square`, `triangle`, `diamond`).
2. **Bar and Area Charts:** Distinct SVG `<pattern>` fills (diagonal hatch, crosshatch, stippled dots) separated by a `1.5px` background-colored border (`stroke="var(--color-illus-canvas)"`) so adjacent segments maintain crisp boundaries.
3. **Direct Value Labels:** Inline numeric annotations positioned with collision detection.

```html
<svg viewBox="0 0 420 220" role="img" aria-labelledby="chart-title chart-desc">
  <title id="chart-title">Quarterly Revenue by Plan Tier (2026)</title>
  <desc id="chart-desc">
    Grouped bar chart comparing Enterprise and Starter revenue across Q1 through Q4.
    Enterprise grew from $120k in Q1 to $185k in Q4; Starter grew from $64k to $92k.
  </desc>
  <defs>
    <!-- Redundant diagonal hatch pattern for Starter tier -->
    <pattern id="pat-diagonal" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">
      <rect width="8" height="8" fill="#E69F00" />
      <line x1="0" y1="0" x2="0" y2="8" stroke="#0F172A" stroke-width="2" stroke-opacity="0.35" />
    </pattern>
  </defs>

  <!-- Zero baseline axis (mandatory for bar charts) -->
  <line x1="48" y1="180" x2="400" y2="180" stroke="#0F172A" stroke-width="1.5" />

  <!-- Q1 Enterprise (solid Okabe-Ito Blue #0072B2, >= 4.5:1 on white) -->
  <rect x="64" y="84" width="28" height="96" fill="#0072B2" stroke="#FFFFFF" stroke-width="1.5" />
  <text x="78" y="78" text-anchor="middle" font-size="11" fill="#0F172A">$120k</text>

  <!-- Q1 Starter (Okabe-Ito Orange #E69F00 + diagonal hatch pattern) -->
  <rect x="94" y="128" width="28" height="52" fill="url(#pat-diagonal)" stroke="#0F172A" stroke-width="1.5" />
  <text x="108" y="122" text-anchor="middle" font-size="11" fill="#0F172A">$64k</text>
</svg>
```

### 4.5 DataViz Accessibility and Honest Scaling Checklist

1. **Screen-Reader Summary and Tabular Fallback:** Every interactive chart must be wrapped in `<figure>` with a concise `<figcaption>` stating the primary takeaway, plus an accessible semantic `<table>` (either visible via a "View data table" toggle or exposed via a visually hidden `.sr-only` container) with proper `<caption>`, `<th scope="col">`, and `<th scope="row">` headers.
2. **Keyboard Navigation Over Data Points:** Interactive charts must implement roving `tabindex` (`tabindex="0"` on the active data mark, `tabindex="-1"` on siblings). Pressing `ArrowLeft` / `ArrowRight` moves focus sequentially across data points, displays the corresponding tooltip visually, and updates an `aria-live="polite"` status region with the datum's label and value.
3. **Honest Axis Scaling (Zero-Baseline Mandate):**
   - **Bar, column, and area charts MUST start at zero (`0`)** because human perception decodes bar length as proportional to magnitude. Truncating a bar chart's y-axis at `90` when comparing `95` vs `98` exaggerates a `3%` difference into a `60%` visual disparity (Tufte's Lie Factor > `1.05`).
   - **Line charts and scatter plots** may use a non-zero baseline when tracking narrow high-value ranges (for example, human body temperature `36.0°C–39.5°C` or stock indices), provided the y-axis clearly displays a visible axis-break symbol and explicit unit ticks.

---

## 5. Good vs. Bad Engineering Patterns

| Dimension | Good Implementation | Bad Implementation |
| :--- | :--- | :--- |
| **SVG Theming** | Inline `<svg>` referencing `--color-illus-*` CSS custom properties with `@media (forced-colors: active)` overrides. | Exported `<img src="hero.svg">` with hard-coded `#111827` strokes that disappear on Dark Mode backgrounds. |
| **Perspective** | Entire onboarding flow uses `2px` flat orthographic illustrations on a `128px` grid with `135°` light source. | Step 1 uses a 3D Clay render, Step 2 uses an isometric `30°` server, Step 3 uses a hand-drawn doodle. |
| **Color Encoding** | Okabe-Ito palette paired with dashed line patterns, distinct vertex markers, and direct end-of-line labels. | Red (`#EF4444`) vs. Green (`#22C55E`) lines with identical stroke widths and a detached bottom legend. |
| **Chart Baseline** | Bar chart starts at `0`, bars sorted descending, direct numeric labels, accessible `<table>` toggle. | Bar chart y-axis truncated at `78%`, 3D perspective tilt distorting bar heights, hover-only tooltip inaccessible to keyboard. |

---

## 6. Anti-Patterns and Failure Modes

1. **The "Franken-Library" Drift:** Mixing free third-party illustration packs (unDraw, Storyset, Blush) across product modules without normalizing stroke weights, corner radii, and semantic tokens. *Failure Mode:* Brand recognition collapses and UI surfaces feel stitched together from unrelated templates.
2. **Dark-Mode Inversion Blindness:** Applying `filter: invert(1)` to illustrations in dark mode. *Failure Mode:* Brand accent hues shift to unintended complementary colors (blue becomes orange), skin tones invert unnaturally, and shadows turn into glowing halos.
3. **Hover-Locked DataViz:** Exposing exact chart values exclusively on mouse `mouseover` without keyboard focus handlers or touch tap support. *Failure Mode:* Mobile users, keyboard-only operators, and screen-reader users cannot inspect the underlying data.
4. **Rainbow Colormap Hallucination:** Using Jet or Rainbow gradients for continuous sequential metrics. *Failure Mode:* Artificial luminance bands create phantom perceptual boundaries where the data is smooth, and red-green CVD users cannot distinguish low from high extremes.
5. **Decorative SVG Noise in Accessibility Trees:** Omitting `aria-hidden="true"` on purely decorative inline SVGs containing uncleaned Figma layer names (`<g id="Vector_482">`). *Failure Mode:* Screen readers announce meaningless graphic nodes, polluting navigation order.
