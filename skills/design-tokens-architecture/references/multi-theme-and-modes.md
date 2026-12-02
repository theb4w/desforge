# Multi-Theme & Adaptive Mode Engineering

## 1. Architectural Principle: Theme Switching Lives Exclusively at Tier 2

A resilient multi-theme system never duplicates component stylesheets and never forces engineers to write conditional dark-mode branches inside components. Instead, **Tier 2 Semantic Tokens** (`assets/semantic.tokens.json`) act as the sole runtime switchboard:

- **Tier 1 Primitives** remain invariant across modes (the complete palette of available options).
- **Tier 2 Semantic Tokens** re-alias to different Tier 1 primitives depending on the active mode (`light`, `dark`, `high-contrast`, `brand-b`, `compact`).
- **Tier 3 Component Tokens** remain untouched—because `button.primary.bg-default` points to `var(--ds-action-primary-bg)`, flipping the Tier 2 custom property updates every button instantaneously.

---

## 2. Light Mode vs. Perceptual Dark Mode Engineering

Dark mode is **NOT** a mathematical color inversion of light mode. Applying `filter: invert(1)` or naively swapping white for `#000000` causes severe visual fatigue, optical halation, and broken elevation cues.

### 2.1 Four Perceptual Rules for Dark Mode
1. **Avoid Pure `#000000` Canvas & Pure `#FFFFFF` Body Ink (Halation Control)**:
   - On OLED and high-DPI displays, pure white (`#FFFFFF`) text on pure black (`#000000`) causes **halation**—bright letters bleed into surrounding dark pixels for the ~33–50% of users with astigmatism.
   - Use a deep tinted neutral canvas (`#090d16` / `oklch(15.2% 0.025 264.10)`) paired with off-white primary ink (`#f8fafc` / `oklch(98.4% 0.003 247.86)`). This retains `> 16:1` WCAG AAA contrast while eliminating harsh glow.
2. **Tonal Surface Elevation Replaces Drop Shadows**:
   - In light mode, depth is signaled by dark drop shadows against a bright canvas. In dark mode, black shadows vanish against dark surfaces.
   - Signal elevation in dark mode by **stepping surface lightness upward** in OKLCH (`L` increases with altitude), optionally reinforced by a crisp `1px` top-edge hairline border (`border.subtle` -> `neutral.800`):
     - **Level 0 (`surface.canvas`)**: `neutral.950` (`#090d16`, `L=15.2%`)
     - **Level 1 (`surface.subtle`)**: `neutral.900` (`#0f172a`, `L=20.8%`)
     - **Level 2 (`surface.elevated`)**: `neutral.800` (`#1e293b`, `L=27.9%`)
3. **Reduce High-Chroma Saturation in OKLCH to Prevent Optical Vibration**:
   - Highly saturated accents (for example, `#4f46e5`, `C=0.262`) look crisp on white but vibrate painfully against dark backgrounds and fail WCAG 2.2 AA contrast.
   - In dark mode, shift interactive accents **higher in lightness (`L=67–80%`) and lower in chroma (`C=0.11–0.18`)**: `action.primary.bg` shifts from `brand.600` (`#4f46e5`) to `brand.400` (`#818cf8`), while `action.primary.fg` flips from `neutral.0` (`#ffffff`) to `neutral.950` (`#090d16`) to preserve `>= 6.5:1` contrast.
4. **Verify Every Semantic Pair in Both Modes**:
   - Never assume light-mode passing ratios survive dark mode. Run `python -B skills/visual-foundations-semiotics/scripts/check_color_contrast.py` against both light and dark resolved pairs in CI.

---

## 3. High Contrast & Forced Colors Mode (WCAG & Windows HCM)

Users with low vision, photophobia, or cognitive disabilities rely on OS-level contrast preferences and Windows Forced Colors Mode.

### 3.1 `@media (prefers-contrast: more)`
When the user requests increased contrast without forcing system colors, tighten borders, eliminate translucent fills, and elevate muted text to full primary contrast:

```css
@media (prefers-contrast: more) {
  :root {
    --ds-text-secondary: var(--ds-color-neutral-900);
    --ds-text-muted: var(--ds-color-neutral-800);
    --ds-border-subtle: var(--ds-color-neutral-600);
    --ds-border-default: var(--ds-color-neutral-900);
    --ds-elevation-focus: 0 0 0 3px var(--ds-color-neutral-950);
  }

  [data-theme="dark"] {
    --ds-text-secondary: var(--ds-color-neutral-0);
    --ds-text-muted: var(--ds-color-neutral-100);
    --ds-border-subtle: var(--ds-color-neutral-400);
    --ds-border-default: var(--ds-color-neutral-0);
  }
}
```

### 3.2 `@media (forced-colors: active)` (Windows High Contrast)
In Forced Colors Mode, the browser strips `background-color` and `box-shadow` on almost all elements and substitutes OS system colors (`Canvas`, `CanvasText`, `LinkText`, `Highlight`, `HighlightText`, `ButtonFace`, `ButtonText`, `GrayText`).

- **Critical Failure Mode**: Borderless filled buttons (`background: var(--ds-button-primary-bg-default); border: none;`) and shadow-only focus rings (`box-shadow: var(--ds-elevation-focus); outline: none;`) become **completely invisible** in Forced Colors Mode.
- **Mandatory Engineering Pattern**:
  1. Always apply `border: 1px solid transparent;` on filled buttons, cards, badges, and dialogs—transparent borders are invisible in standard mode but snap to `ButtonText` / `CanvasText` in Forced Colors Mode.
  2. Always use `outline: 2px solid transparent; outline-offset: 2px;` alongside custom focus shadows so keyboard focus rings remain visible under Forced Colors.
  3. Never set `forced-color-adjust: none` globally; restrict it strictly to color swatches or brand logos where exact hue is informational.

```css
.ds-button {
  background-color: var(--ds-button-primary-bg-default);
  color: var(--ds-button-primary-fg-default);
  border: 1px solid transparent;
}

.ds-button:focus-visible {
  outline: 2px solid transparent;
  outline-offset: 2px;
  box-shadow: var(--ds-button-focus-shadow);
}

@media (forced-colors: active) {
  .ds-button {
    border-color: ButtonText;
    color: ButtonText;
    background-color: ButtonFace;
  }

  .ds-button:focus-visible {
    outline: 3px solid Highlight;
  }
}
```

---

## 4. Multi-Brand & White-Label Theming

When a single design system powers multiple brands or white-label enterprise tenants, **isolate brand-mutable slots from invariant structural/accessibility tokens**.

| Token Category | Multi-Brand Mutability | Examples |
| :--- | :--- | :--- |
| **Brand-Mutable Slots** | Overridden per brand/tenant JSON layer | `color.brand.*`, `font.family.display`, `shape.control`, `shape.container`, `action.primary.*`, `text.brand`, `border.focus` |
| **Invariant Accessibility & Feedback Slots** | Locked across all brands (WCAG safety) | `feedback.danger.*`, `feedback.success.*`, `feedback.warning.*`, `size.target-min` (`24px`), `size.touch-min` (`44px`), `font.line-height.normal` (`1.5`) |
| **Structural Spacing & Motion Grid** | Shared baseline; overridden only via explicit Density Mode | `space.*`, `motion.duration.*`, `motion.easing.*` |

### Multi-Brand Layering Cascade
```text
1. primitives.base.tokens.json       (shared neutral, feedback, spacing, motion)
2. primitives.brand-acme.tokens.json (overrides color.brand.*, font.family.display, radius.*)
3. semantic.tokens.json              (maps intent roles -> primitives + dark mode)
4. component.tokens.json             (maps component contracts -> semantic)
```
Expose brand selection via a separate orthogonal attribute (`<html data-brand="acme" data-theme="dark" data-density="comfortable">`) so Theme, Brand, and Density compose cleanly without combinatorial CSS explosion (`N + M + K` blocks instead of `N * M * K`).

---

## 5. Density Modes (`compact`, `comfortable`, `spacious`)

Enterprise dashboards, trading consoles, and editorial surfaces require adjustable information density without breaking accessibility.

| Density Mode | Spacing Multiplier | Control Height (`md`) | Padding (`inset-sm` / `inset-md`) | Mandatory Accessibility Floor |
| :--- | :---: | :---: | :---: | :--- |
| **`compact`** | `0.75x` | `32px` (`2rem`) | `6px` / `12px` | Interactive targets MUST NEVER drop below **`24x24px`** (WCAG 2.2 SC 2.5.8 Target Size Minimum). |
| **`comfortable`** (Default) | `1.0x` | `40px` (`2.5rem`) | `8px` / `16px` | Balanced desktop & responsive default. |
| **`spacious`** | `1.25x` | `48px` (`3rem`) | `12px` / `20px` | Exceeds **`44x44px`** mobile touch target ergonomics floor. |

```css
:root,
[data-density="comfortable"] {
  --ds-layout-inset-sm: var(--ds-space-2);
  --ds-layout-inset-md: var(--ds-space-4);
  --ds-layout-gap-md: var(--ds-space-4);
  --ds-control-min-height: var(--ds-size-control-md);
}

[data-density="compact"] {
  --ds-layout-inset-sm: 0.375rem;
  --ds-layout-inset-md: var(--ds-space-3);
  --ds-layout-gap-md: var(--ds-space-3);
  --ds-control-min-height: max(var(--ds-size-control-sm), var(--ds-size-target-min));
}

[data-density="spacious"] {
  --ds-layout-inset-sm: var(--ds-space-3);
  --ds-layout-inset-md: var(--ds-space-5);
  --ds-layout-gap-md: var(--ds-space-6);
  --ds-control-min-height: max(var(--ds-size-control-lg), var(--ds-size-touch-min));
}

@media (pointer: coarse) {
  [data-density="compact"] {
    /* Protect 44x44px touch ergonomics on coarse pointer devices */
    --ds-control-min-height: var(--ds-size-touch-min);
  }
}
```

---

## 6. CSS Implementation Patterns & Zero-FOUC Bootstrap

### 6.1 Dual-Source Theme Activation (`[data-theme]` + `prefers-color-scheme`)
Support OS preference automatically on first visit while allowing an explicit user toggle that persists cleanly:

```css
:root {
  color-scheme: light dark;
  --ds-surface-canvas: var(--ds-color-neutral-0);
  --ds-text-primary: var(--ds-color-neutral-900);
}

@media (prefers-color-scheme: dark) {
  :root:not([data-theme="light"]) {
    --ds-surface-canvas: var(--ds-color-neutral-950);
    --ds-text-primary: var(--ds-color-neutral-50);
  }
}

:root[data-theme="dark"] {
  color-scheme: dark;
  --ds-surface-canvas: var(--ds-color-neutral-950);
  --ds-text-primary: var(--ds-color-neutral-50);
}
```

### 6.2 Modern CSS `light-dark()` Function
Where browser baselines support CSS Color Module Level 5 (`light-dark()`), semantic color tokens can collapse light and dark definitions into a single declaration driven by `color-scheme`:

```css
:root {
  color-scheme: light;
  --ds-surface-canvas: light-dark(var(--ds-color-neutral-0), var(--ds-color-neutral-950));
  --ds-text-primary: light-dark(var(--ds-color-neutral-900), var(--ds-color-neutral-50));
}

:root[data-theme="dark"] {
  color-scheme: dark;
}
```

### 6.3 Zero-FOUC Theme Bootstrap Script
To eliminate the Flash of Unstyled / Wrong Theme (FOUC) before hydration in SSR/SPA apps, inline a tiny synchronous script inside `<head>` before any stylesheet paints:

```html
<script>
  (function () {
    try {
      var stored = localStorage.getItem("desforge-theme");
      var prefersDark = window.matchMedia("(prefers-color-scheme: dark)").matches;
      var theme = stored === "light" || stored === "dark" ? stored : (prefersDark ? "dark" : "light");
      document.documentElement.setAttribute("data-theme", theme);
      document.documentElement.style.colorScheme = theme;
    } catch (e) {
      document.documentElement.setAttribute("data-theme", "light");
    }
  })();
</script>
```

---

## 7. Anti-Patterns & Failure Modes

| Anti-Pattern | Failure Mode | Required Remediation |
| :--- | :--- | :--- |
| **`html.dark { filter: invert(1) hue-rotate(180deg); }`** | Destroys photography, brand logos, elevation shadows, and contrast ratios; causes GPU compositing jank. | Map Tier 2 semantic tokens cleanly to dark-mode Tier 1 primitives. |
| **Pure `#000000` background + `#FFFFFF` text** | Triggers astigmatism halation and eye strain; leaves zero headroom for sunken surfaces. | Use tinted dark slate (`#090d16`) + off-white ink (`#f8fafc`) and tonal elevation steps. |
| **Omitting `color-scheme: dark` on `:root[data-theme="dark"]`** | Native scrollbars, `<select>` popups, date pickers, and form controls render glaring white in dark mode. | Always synchronize `color-scheme: light` / `dark` with `[data-theme]`. |
| **Shadow-only focus rings and borderless buttons** | Completely vanish in Windows Forced Colors Mode (`forced-colors: active`). | Pair with `1px solid transparent` borders and `outline: 2px solid transparent`. |
| **Applying theme in React `useEffect` only** | Produces a blinding white flash on every page reload for dark-mode users (FOUC). | Resolve `data-theme` synchronously in `<head>` or via SSR cookie header. |
| **Shrinking `compact` mode controls below `24px`** | Violates WCAG 2.2 SC 2.5.8 (AA) and causes mis-taps on touchscreens. | Clamp compact targets with `max(..., var(--ds-size-target-min))` and `44px` under `@media (pointer: coarse)`. |
