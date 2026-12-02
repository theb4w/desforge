# Elevation, Borders, Concentric Geometry, Opacity & Depth

Depth in digital interfaces communicates containment, interactivity, and stacking hierarchy along the z-axis. Poorly engineered depth relies on muddy black drop shadows, arbitrary `z-index: 99999` wars, mismatched nested border radii, and illegible frosted-glass overlays. This manual defines physically plausible light-mode shadows, dark-mode tonal surface elevation, high-contrast hairline borders, concentric radius math, controlled glassmorphism, and interactive state overlays.

---

## 1. Dual Elevation Paradigms: Shadow vs. Tonal Surface

Light mode and dark mode obey fundamentally different optical physics and cannot share the same elevation mechanism.

### 1.1 Light Mode: Physical Shadow Elevation
On light canvases (`L >= 0.94`), elevating a surface along the z-axis casts a perceptible shadow from an overhead light source. As elevation increases:
- The **ambient shadow** expands softly in all directions with lower opacity.
- The **key directional shadow** shifts downward (`offset-y` increases), blurs wider (`blur-radius` increases), and subtly contracts (`spread-radius` becomes slightly negative) to simulate light wrapping under a raised object.

### 1.2 Dark Mode: Tonal Surface Elevation (Material Design 3)
On dark canvases (`L <= 0.18`), black drop shadows become nearly invisible because the background already absorbs light. Attempting to compensate with heavier black shadows creates muddy halos without communicating height.

Instead, dark mode encodes elevation via **progressive tonal lightness**: higher surfaces sit closer to the light source and therefore step upward in OKLCH lightness `L` (equivalent to Material Design 3's Surface Container hierarchy):

| Elevation Tier | Semantic Token | Light Mode Surface (`oklch`) | Dark Mode Surface (`oklch`) | Typical UI Components |
| :-: | :--- | :--- | :--- | :--- |
| **0 (Recessed)** | `surface.sunken` | `oklch(0.955 0.005 260)` | `oklch(0.130 0.010 260)` | Page canvas, inset wells, code blocks |
| **1 (Base)** | `surface.default` | `oklch(0.995 0.002 260)` | `oklch(0.165 0.012 260)` | Standard cards, primary workspace panes |
| **2 (Raised)** | `surface.raised` | `oklch(1.000 0.000 0)` | `oklch(0.205 0.014 260)` | Sticky headers, hovered cards, floating toolbars |
| **3 (Overlay)** | `surface.overlay` | `oklch(1.000 0.000 0)` | `oklch(0.245 0.016 260)` | Dropdown menus, popovers, tooltips, datepickers |
| **4 (Modal)** | `surface.modal` | `oklch(1.000 0.000 0)` | `oklch(0.285 0.018 260)` | Dialogs, command palettes, drawers |
| **5 (Toast)** | `surface.floating` | `oklch(1.000 0.000 0)` | `oklch(0.320 0.020 260)` | Notification toasts, drag previews |

Notice the uniform **`+0.035` to `+0.040` OKLCH `L` step** per dark-mode tier, paired with a `1px` crisp translucent top/outer border (`oklch(1 0 0 / 0.08–0.14)`) to sharpen edges.

---

## 2. Multi-Layered Shadow Engineering & Z-Index Taxonomy

### 2.1 Physically Plausible Multi-Layered Shadows (Josh Comeau Model)
A single CSS `box-shadow` looks flat and artificial because real-world light produces both a tight contact shadow (ambient occlusion) and a softer directional penumbra. Combine 2–3 layered shadows using a **tinted shadow color** (desaturated dark surface/brand hue, e.g., `oklch(0.22 0.03 260 / alpha)`) instead of pure `#000000`, which looks muddy on tinted surfaces:

```css
:root {
  --shadow-color: 260; /* Hue aligned with neutral/brand surface */

  --elevation-0: none;

  /* Tier 1: Contact + subtle lift (cards, inputs) */
  --elevation-1:
    0 1px 2px 0 oklch(0.20 0.025 var(--shadow-color) / 0.06),
    0 1px 3px 0 oklch(0.20 0.025 var(--shadow-color) / 0.08);

  /* Tier 2: Interactive lift (sticky nav, hovered cards) */
  --elevation-2:
    0 2px 4px -1px oklch(0.20 0.025 var(--shadow-color) / 0.06),
    0 6px 12px -2px oklch(0.20 0.025 var(--shadow-color) / 0.10);

  /* Tier 3: Floating menus (popovers, select dropdowns) */
  --elevation-3:
    0 4px 6px -2px oklch(0.20 0.025 var(--shadow-color) / 0.05),
    0 12px 24px -4px oklch(0.20 0.025 var(--shadow-color) / 0.12),
    0 0 0 1px oklch(0.20 0.025 var(--shadow-color) / 0.05);

  /* Tier 4: Modal dialogs & command palettes */
  --elevation-4:
    0 8px 12px -4px oklch(0.20 0.025 var(--shadow-color) / 0.07),
    0 24px 48px -8px oklch(0.20 0.025 var(--shadow-color) / 0.16),
    0 0 0 1px oklch(0.20 0.025 var(--shadow-color) / 0.06);

  /* Tier 5: High-priority floating toasts & drag ghosts */
  --elevation-5:
    0 12px 20px -6px oklch(0.20 0.025 var(--shadow-color) / 0.10),
    0 32px 64px -12px oklch(0.20 0.025 var(--shadow-color) / 0.22);
}
```

### 2.2 Governed Z-Index Stacking Scale
Never invent ad-hoc `z-index` integers (`999`, `99999`). Establish a closed semantic scale and isolate local component stacks with `isolation: isolate`:

| Token | Value | Layer Scope |
| :--- | :-: | :--- |
| `z.base` | `0` | Default document flow |
| `z.raised` | `10` | Hovered cards, overlapping avatars, local badges |
| `z.sticky` | `100` | Sticky headers, table frozen columns, floating FABs |
| `z.overlay` | `200` | Scrim backdrops behind drawers and sheets |
| `z.drawer` | `300` | Slide-over sidebars and navigation drawers |
| `z.popover` | `400` | Dropdown menus, comboboxes, datepickers |
| `z.modal` | `500` | Blocking dialogs, alert dialogs, command palettes |
| `z.toast` | `600` | Non-blocking status notifications |
| `z.tooltip` | `700` | Ephemeral pointer/focus tooltips (always topmost) |

**Top-Layer Preference:** For modals and popovers, prefer the native HTML `<dialog>.showModal()` and Popover API (`popover="auto"`), which render in the browser's `#top-layer` above all `z-index` contexts without stacking-context bugs.

---

## 3. Borders, Hairlines & Focus Rings

### 3.1 Border Taxonomy & Contrast Requirements
- **Structural Hairline (`1px`):** Separates cards, table rows, and layout panes. In light mode, translucent borders (`oklch(0.20 0.02 260 / 0.12)`) adapt seamlessly over both white and tinted surfaces; in dark mode, subtle white-tinted borders (`oklch(1 0 0 / 0.10)`) catch the eye cleanly without harsh neon outlines.
- **Interactive Control Border (`1px–1.5px`):** Inputs, checkboxes, radio buttons, and outlined buttons MUST achieve **>= 3.0:1 contrast** against their adjacent background (WCAG 2.2 SC 1.4.11 Non-Text Contrast).
- **Focus Indicator (`2px` solid + `2px` `outline-offset`):** Must achieve **>= 3.0:1** contrast against adjacent colors and enclose the component perimeter (WCAG 2.2 SC 2.4.11 & 2.4.13).

### 3.2 `outline` vs. `box-shadow` vs. `border` & `forced-colors` Safety
| Technique | Layout Shift? | Preserved in Windows High Contrast (`forced-colors: active`)? | Recommended Use |
| :--- | :-: | :-: | :--- |
| **`border`** | Yes (unless pre-allocated) | **Yes** | Structural boundaries; pre-allocate `1px solid transparent` on borderless buttons so hover/high-contrast borders never shift layout. |
| **`outline`** | **No** | **Yes** | Keyboard focus rings (`:focus-visible`). Use `outline: 2px solid var(--color-focus-ring); outline-offset: 2px;`. |
| **`box-shadow`** | **No** | **No (stripped by OS!)** | Decorative shadows and secondary glow halos ONLY. Never use `box-shadow` as the sole focus ring or sole button boundary without a `transparent` border/outline fallback. |

```css
.btn:focus-visible {
  outline: 2px solid var(--color-focus-ring);
  outline-offset: 2px;
}

/* Ensures ghost buttons remain visible in Windows High Contrast Mode */
.btn--ghost {
  border: 1px solid transparent;
}
```

---

## 4. Concentric Border Radius Engineering

When a rounded element (e.g., an image, button, or nested card) sits inside a rounded container, using the **same** `border-radius` on both creates an ugly optical pinch at the corners where the gap widens diagonally by $\sqrt{2}$.

### 4.1 The Concentric Radius Formula
To keep the gap between outer and inner curves mathematically equidistant around the entire $90^\circ$ arc, both arcs must share the same center point:

$$R_{\text{outer}} = R_{\text{inner}} + P_{\text{padding}} \quad \Longleftrightarrow \quad R_{\text{inner}} = \max(0,\; R_{\text{outer}} - P_{\text{padding}})$$

- **Example:** A card with `padding: 12px` and `border-radius: 16px` must give its flush nested image or button `border-radius: 4px` (`16px - 12px = 4px`), NOT `16px`.
- **Exception:** When `padding >= R_outer`, $R_{\text{inner}}$ naturally clamps to `0` or a small crisp radius (`4px`) because the inner element is sufficiently distant from the outer curve that concentricity no longer competes visually.

### 4.2 Radius Token Scale

| Token | Value | Application |
| :--- | :-: | :--- |
| `radius.none` | `0px` | Full-bleed banners, brutalist/editorial grids, flush table cells |
| `radius.xs` | `4px` | Checkboxes, small badges, nested inner media, kbd keys |
| `radius.sm` | `6px` | Compact inputs, tags, inline code chips |
| `radius.md` | `8px` | Standard buttons, text inputs, menu items |
| `radius.lg` | `12px` | Cards, callout banners, dropdown containers |
| `radius.xl` | `16px` | Modals, large feature cards, bottom sheets |
| `radius.2xl` | `24px` | Hero containers, promotional tiles |
| `radius.full` | `9999px` | Pill buttons, avatars, toggle switches, status dots |

---

## 5. Opacity Hierarchy & Controlled Glassmorphism

### 5.1 Opacity Token Taxonomy
Avoid arbitrary opacity multipliers on text, which unpredictably degrade WCAG contrast. Restrict alpha values to structural layers:

| Layer Role | Recommended Alpha | Engineering Constraint |
| :--- | :-: | :--- |
| **Scrim / Modal Backdrop** | `0.45 – 0.65` (dark neutral) | Must visibly dim background chrome to establish modal focus trap without hiding spatial context completely. |
| **Disabled Control Surface** | `0.38 – 0.50` (or explicit opaque token) | Prefer explicit solid desaturated tokens over CSS `opacity` so stacked child elements do not bleed through each other. |
| **Hover / Active State Overlay** | `0.06 – 0.14` | Applied via `color-mix()` or translucent pseudo-element rather than mutating underlying base tokens. |

### 5.2 Controlled Glassmorphism Engineering Rules
`backdrop-filter: blur()` is valid for persistent navigation headers, floating media controls, and macOS/iOS-style sheets ONLY when all five constraints are satisfied:
1. **Sufficient Blur + Saturation:** Combine `blur(12px–20px)` with `saturate(150%–180%)` so underlying colors remain vibrant rather than muddy gray.
2. **Opaque-Enough Surface Tint:** Maintain at least `0.72–0.85` surface alpha in light mode (`oklch(0.99 0.005 260 / 0.78)`) and `0.68–0.80` in dark mode (`oklch(0.18 0.015 260 / 0.75)`) so text passes **WCAG 4.5:1 even over worst-case high-contrast photography or text scrolling beneath**.
3. **Specular 1px Edge Highlight:** Add a `1px` crisp translucent border (`oklch(1 0 0 / 0.35)` light, `oklch(1 0 0 / 0.14)` dark) to define the glass plane.
4. **GPU Compositing Budget:** Never apply `backdrop-filter` to dozens of scrolling list items simultaneously; limit to 1–3 persistent chrome surfaces to protect INP and frame rate.
5. **Mandatory Accessibility Fallback (`prefers-reduced-transparency`):**

```css
.glass-header {
  background-color: oklch(0.99 0.004 260 / 0.80);
  backdrop-filter: blur(16px) saturate(160%);
  -webkit-backdrop-filter: blur(16px) saturate(160%);
  border-bottom: 1px solid oklch(0.20 0.02 260 / 0.12);
}

@media (prefers-reduced-transparency: reduce) {
  .glass-header {
    background-color: oklch(0.99 0.004 260 / 1);
    backdrop-filter: none;
    -webkit-backdrop-filter: none;
  }
}
```

---

## 6. Surface Interaction State Overlays

Instead of authoring 40 bespoke hover/pressed hex codes, compute interactive states deterministically from the surface's semantic ink using CSS `color-mix()` in OKLCH:

| Interaction State | Luminance / Overlay Delta | CSS `color-mix()` Formula |
| :--- | :--- | :--- |
| **Rest** | `0%` | `var(--surface-bg)` |
| **Hover** | `+6%` to `+8%` ink mix | `color-mix(in oklch, var(--surface-bg), var(--surface-ink) 8%)` |
| **Focus** | `+10%` ink mix + `2px` ring | `color-mix(in oklch, var(--surface-bg), var(--surface-ink) 10%)` |
| **Pressed / Active** | `+12%` to `+16%` ink mix | `color-mix(in oklch, var(--surface-bg), var(--surface-ink) 14%)` |
| **Dragged** | `+16%` ink mix + `--elevation-4` | Elevated shadow + subtle `scale(1.02)` (suppressed under `prefers-reduced-motion`) |

---

## 7. Good vs. Bad Patterns & Failure Modes

| Dimension | Bad Pattern (Avoid) | Good Pattern (Standard) |
| :--- | :--- | :--- |
| **Dark mode elevation** | Copying light-mode black `box-shadow` onto `#121212` cards | Stepping dark surface lightness `+0.04` OKLCH `L` + `1px` `white/10%` border |
| **Nested radii** | Outer card `16px`, padding `12px`, inner button `16px` | Concentric `R_inner = R_outer - P = 4px` (or `8px` inside `20px` card) |
| **Focus rings** | `outline: none; box-shadow: 0 0 0 2px blue;` | `outline: 2px solid var(--color-focus-ring); outline-offset: 2px;` |
| **Glassmorphism** | `background: rgba(255,255,255,0.15); backdrop-filter: blur(4px);` | `alpha >= 0.75`, `blur(16px) saturate(160%)`, `prefers-reduced-transparency` fallback |

### Critical Failure Modes
1. **Shadow Soup:** Applying `--elevation-3` shadows to every static card on a dashboard flattens visual hierarchy—when everything floats, nothing floats. Reserve elevation tiers 3–5 strictly for transient overlays and modals.
2. **Z-Index Arms Race:** Fixing an overlapping dropdown by setting `z-index: 999999` creates unmaintainable stacking bugs. Fix: enforce the closed `z.*` token table and native `<dialog>` / Popover API top-layer primitives.
3. **Vanishing Controls in `forced-colors`:** Borderless buttons that rely solely on background fills or `box-shadow` lose their shape in Windows High Contrast Mode. Always reserve `border: 1px solid transparent`.
4. **Unreadable Frosted Glass Over Busy Media:** Low-alpha glass panels (`alpha < 0.5`) fail WCAG 4.5:1 whenever bright text or photography scrolls underneath. Always test worst-case pure white and pure black backdrops behind glass surfaces.

---

## Canonical References
- Google Material Design 3 (2023). *Elevation & Tonal Surface Color Roles*. https://m3.material.io/styles/elevation/overview
- Comeau, J. W. (2021). *Designing Beautiful Shadows in CSS*. https://www.joshwcomeau.com/css/designing-shadows/
- W3C (2023). *WCAG 2.2* — SC 1.4.11 (Non-Text Contrast), SC 2.4.11 (Focus Not Obscured), SC 2.4.13 (Focus Appearance).
- W3C CSS Working Group (2024). *Media Queries Level 5 (`prefers-reduced-transparency`, `forced-colors`)* & *CSS Color 5 (`color-mix()`)*.
