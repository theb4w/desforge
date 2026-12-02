# Logo Systems & Geometric Construction Engineering

> **Layer:** Layer 4 — Brand Assets & Visual Systems
> **Discipline:** Logo Systems, Optical Geometry, Lockup Architecture & Platform Manifests
> **Primary Standards:** ISO/IEC 15938 Visual Descriptors, W3C Web App Manifest Specification (Maskable Icons), W3C SVG 2, WCAG 2.2 SC 1.4.3 / SC 1.4.11, Swiss International Typographic Grid Theory (Josef Müller-Brockmann, Massimo Vignelli)

---

## 1. Geometric Construction & Optical Corrections

Mathematical precision alone produces visually flawed marks. Human visual perception exhibits systematic geometric illusions—the Müller-Lyer illusion, horizontal-vertical illusion, and irradiation effect—that cause geometrically "equal" shapes to look unbalanced. Every production logomark MUST combine a strict modular construction grid with explicit optical compensations.

### 1.1 Modular Construction Grids & Circle-Tangent Geometry
Construct logomarks on an explicit integer base grid (e.g., `64 × 64` or `100 × 100` coordinate units) so every anchor point, tangent, and stroke thickness derives from a single modular unit $u$:

- **Modular Unit ($u$)**: Define $u$ as the primary stem thickness or cap-height fraction (e.g., $u = H / 8$ for an 8-unit tall mark). All internal gaps, bevels, and negative-space counters MUST be rational multiples of $u$ (`0.5u`, `1u`, `2u`, `3u`) so strokes scale coherently across responsive size tiers.
- **Golden Ratio ($\varphi$) Proportions**: When constructing nested circles, spirals, or symbol-to-wordmark ratios, use $\varphi = \frac{1 + \sqrt{5}}{2} \approx 1.6180339887$. For example, if a logomark's outer container circle has radius $R = 32u$, a harmonic inner circle uses $r_1 = R / \varphi \approx 19.78u$ (snapped to `20u` on an integer grid) and $r_2 = r_1 / \varphi \approx 12.22u$ (`12u`).
- **Circle-Tangent Construction**: Smooth curves between straight segments and arcs MUST enforce $G^1$ (tangent continuity) or $G^2$ (curvature continuity, superellipse/squircle transitions) rather than abrupt circular fillets. Use cubic Bézier handle lengths of $k = \frac{4(\sqrt{2}-1)}{3} \approx 0.55228475 \times r$ for quarter-circle approximations, and extend handles to `0.62–0.65 × r` for Apple-style continuous-curvature squircles.

### 1.2 Optical Overshoot (Curved & Pointed Terminals)
A circle or apex triangle drawn to the exact same mathematical height as a square appears smaller because only a single tangent point touches the baseline and cap-line, whereas a square fills the full horizontal edge.

| Geometry Type | Mathematical Bound | Required Optical Overshoot | Engineering Formula (Height $H$) |
| :--- | :--- | :--- | :--- |
| **Flat horizontal terminal** (Square, H, E) | `0.00%` | `0.00%` (Reference baseline/cap-line) | $y_{\text{top}} = 0,\; y_{\text{bottom}} = H$ |
| **Circular / curved terminal** (Circle, O, S, C) | Flush at $0$ and $H$ | **`1.5% – 2.5%`** past flat bounds | $H_{\text{optical}} = H \times 1.03$ (`+1.5%` top, `+1.5%` bottom) |
| **Pointed apex terminal** (Triangle, A, V, Diamond) | Flush at $0$ and $H$ | **`2.5% – 3.5%`** past flat bounds | $H_{\text{optical}} = H \times 1.06$ (`+3.0%` apex extension) |

> **Rule:** Never clip optical overshoot inside a tight `viewBox`. Reserve at least `2%` vertical bleed in the SVG `viewBox` so curved and pointed terminals render cleanly without anti-aliasing decapitation.

### 1.3 Visual Center of Gravity vs. Mathematical Bounding-Box Center
Centering an asymmetric logomark inside a circular avatar, app icon, or square button using its bounding-box midpoint `(x_min + x_max) / 2` makes the mark appear visibly off-center toward its heavier mass.

- **Equilateral Triangle / Play-Button Centroid Math**:
  For a right-pointing equilateral triangle of width $w$ (from $x = 0$ to $x = w$), the bounding-box center lies at $x_{\text{bbox}} = 0.50w$. However, its geometric centroid (center of mass) lies at one-third of the altitude from the vertical base:
  $$x_{\text{centroid}} = \frac{1}{3}w \approx 0.333w$$
  The discrepancy is $0.50w - 0.333w = 0.167w$. To align the triangle's center of mass with a circular container's center, shift the triangle rightward by approximately **half of the centroid-to-bbox delta** ($\Delta x \approx +0.083w$, or `8.3%` of the triangle's width; in a `24×24` container with a `12px`-wide play triangle, shift `+1.0px` right).
- **Asymmetric Marks (Flags, Speech Bubbles, L-Shapes)**: Compute the 2D area-weighted centroid $(\bar{x}, \bar{y}) = \left(\frac{\iint x\,dA}{\iint dA}, \frac{\iint y\,dA}{\iint dA}\right)$ of the filled silhouette and offset the mark inside circular/square badges by `50%–70%` of the vector from the bounding-box center to $(\bar{x}, \bar{y})$.

### 1.4 Optical Stroke-Weight Compensation
Because the human visual cortex overestimates horizontal thickness relative to vertical thickness (horizontal-vertical illusion) and perceives bright shapes on dark backgrounds as thicker than dark shapes on light backgrounds (irradiation illusion):

1. **Horizontal vs. Vertical Strokes**: In geometric marks and custom wordmarks, horizontal bars MUST be **`8% – 12%` thinner** than vertical stems (e.g., if vertical stem $S_v = 10\text{px}$, horizontal bar $S_h = 8.8\text{px} - 9.2\text{px}$) to appear visually identical in weight.
2. **Acute Junctions & Ink Traps**: Where two diagonal strokes meet at an angle `< 45°` (e.g., `M`, `N`, `W`, `V`, chevron marks), visual mass pools at the vertex. Taper the interior stroke width by `10% – 18%` near the apex or carve a subtle ink trap so small sizes (`16–24px`) do not form dark blobs.
3. **Dark-Surface Irradiation Compensation**: White marks on `#09090B` dark surfaces appear `5% – 8%` heavier than identical black marks on `#FFFFFF`. For high-craft display lockups, reduce reversed wordmark weight slightly (e.g., `font-weight: 500` -> `480` on variable fonts) or increase letter-spacing by `+0.01em` to preserve counter legibility.

---

## 2. Complete Logo Lockup System Matrix

A resilient brand identity never ships a single logo file. It ships a deterministic **9-variant lockup system** plus **4 responsive detail tiers** so every surface—from a `16px` browser tab to a `1200×630` social card—receives an engineered asset.

| Lockup Variant | Composition | Primary Use Cases | Aspect Ratio Target | Minimum Width (Digital) |
| :--- | :--- | :--- | :--- | :--- |
| **1. Primary Lockup** | Symbol + Wordmark (brand's canonical orientation, typically horizontal) | Website header, documentation hero, legal footer, pitch decks | `3.2:1` to `4.5:1` | `112px` |
| **2. Horizontal Lockup** | Left-aligned Symbol + single-line Wordmark (`gap = 0.5x` to `0.75x`) | Top navigation bars (`48–64px` height), email signatures, wide banners | `3.5:1` to `5.0:1` | `96px` |
| **3. Stacked / Vertical Lockup** | Centered Symbol above Wordmark (`gap = 0.5x`) | Auth modals, splash screens, square print packaging, centered footers | `1:1` to `1.4:1` | `64px` |
| **4. Standalone Symbol (Logomark)** | Pure geometric mark without typography | App icons, favicons, collapsed sidebars, social avatars, loading spinners | `1:1` (optical square) | `24px` (`16px` micro) |
| **5. Monogram / Initial Mark** | 1–2 stylized brand initials inside or without container | Compact avatars, watermarks, enterprise sub-product badges | `1:1` | `24px` |
| **6. Wordmark-Only (Logotype)** | Custom typographic brand name without symbol | Ultra-low-height headers (`< 28px`), partner logo walls, editorial mastheads | `3.0:1` to `6.0:1` | `72px` |
| **7. Monochrome (1-Color Black)** | `#000000` flat solid fill (zero gradients/opacity) | Legal invoices, monochrome print, fax, embossing, high-contrast light mode | Inherits lockup | Inherits lockup |
| **8. Monochrome (1-Color White)** | `#FFFFFF` flat solid fill (zero gradients/opacity) | Dark photography overlays, laser etching, single-color merchandise | Inherits lockup | Inherits lockup |
| **9. Reversed / Negative Lockup** | Brand-tuned light symbol + white wordmark on dark UI surfaces | Dark mode headers (`#0B0D12`–`#18181B`), dark hero banners, dark email templates | Inherits lockup | Inherits lockup |

### 2.1 Responsive Size Tiers (Progressive Detail Simplification)
Never scale a complex hero illustration-grade logo down to `16px`. Define four discrete responsive tiers with deterministic breakpoints:

| Tier | Rendered Dimension | Structural Simplification Rules |
| :--- | :--- | :--- |
| **Tier 1: Large / Display** | `>= 240px` width | Full Primary Lockup; subtle multi-stop brand gradients, tagline/descriptor (if applicable), and fine secondary details permitted. |
| **Tier 2: Medium / Standard UI** | `96px – 239px` width | Horizontal or Stacked Lockup; strip taglines and fine micro-lines (`< 1.5px` at rendered scale); use flat semantic fills. |
| **Tier 3: Small / Compact UI** | `32px – 95px` width | Standalone Symbol or Monogram only; drop wordmark entirely; simplify internal counters so every gap is `>= 2px`. |
| **Tier 4: Micro / Favicon** | `16px – 31px` width | Dedicated pixel-snapped micro-symbol SVG (`viewBox="0 0 16 16"` or `0 0 32 32`); reduce stroke count to `<= 3` primitive shapes; boost stroke weight by `+15%` to prevent subpixel fade. |

---

## 3. Clear Space (Exclusion Zone) Formulas

Clear space prevents UI chrome, viewport edges, partner logos, and copy from crowding the brand mark and degrading pre-attentive recognition.

### 3.1 Parameterized Intrinsic Unit (`x`)
Anchor clear space to an immutable geometric dimension inside the logo itself—never to an arbitrary pixel constant that breaks when the logo resizes:

- **Preferred Unit Definitions**:
  - `x = cap-height` of the primary wordmark (ideal for Horizontal and Wordmark lockups), OR
  - `x = 0.5 × H_symbol` (half the height of the standalone symbol—ideal for Symbols and Stacked lockups), OR
  - `x = 2 × S_stem` (twice the primary geometric stem width for abstract monograms).
- **Minimum Exclusion Zone Ratios**:
  - **Compact Digital UI (Headers, Navbars, Buttons)**: `>= 0.5x` vertical, `>= 0.75x` horizontal (strict floor: never less than `8px` on any side).
  - **Standard Digital & Marketing Layouts**: `>= 1.0x` on all four sides (`top`, `right`, `bottom`, `left`).
  - **Co-Branding & Partner Lockups**: Place a `1px` vertical divider at `1.0x` from the primary logo, followed by another `1.0x` gap before the partner mark (total separation `2.0x`), matching optical height rather than raw pixel width.
  - **Print & Out-of-Home Signage**: `>= 1.5x` to `2.0x` on all four sides.

### 3.2 Enforcing Clear Space via CSS Custom Properties
Encode clear space directly into the component wrapper so engineers cannot violate exclusion zones in navigation bars or cards:

```css
/* Layer 4 Brand Logo Clear-Space Contract */
.brand-logo {
  --logo-height: 2rem; /* 32px default navbar height */
  --logo-unit-x: calc(var(--logo-height) * 0.5); /* x = 0.5 * symbol height */
  --logo-clear-space-y: max(0.5rem, calc(var(--logo-unit-x) * 0.5));
  --logo-clear-space-x: max(0.75rem, calc(var(--logo-unit-x) * 0.75));

  display: inline-flex;
  align-items: center;
  padding-block: var(--logo-clear-space-y);
  padding-inline: var(--logo-clear-space-x);
  line-height: 0;
  flex-shrink: 0;
}

.brand-logo--hero {
  --logo-height: 3rem;
  --logo-clear-space-y: var(--logo-unit-x);
  --logo-clear-space-x: var(--logo-unit-x);
}

.brand-logo__svg {
  display: block;
  height: var(--logo-height);
  width: auto; /* Preserves intrinsic aspect ratio; prohibits stretching */
}
```

---

## 4. Minimum Sizes & Stroke-Collapse Rules

Below a physical or pixel threshold, counters plug with ink (print dot gain) or dissolve into grey anti-aliased haze (LCD subpixel rendering).

| Asset Variant | Digital Minimum (`px` @ 1x CSS px) | Print Minimum (`mm`) | Stroke / Counter Collapse Rule |
| :--- | :--- | :--- | :--- |
| **Horizontal Full Lockup** | `96px` width (`24px` height) | `25 mm` width | Wordmark x-height MUST remain `>= 7px` digital / `1.8 mm` print. |
| **Stacked / Vertical Lockup** | `64px` width | `18 mm` width | Wordmark width MUST stay `>= 64px`; switch to Symbol-only below this floor. |
| **Wordmark-Only** | `72px` width | `20 mm` width | Letter-spacing opens `+0.02em` at minimum size to prevent glyph collision. |
| **Standalone Symbol** | `24px × 24px` | `8 mm × 8 mm` | Internal negative-space gaps MUST remain `>= 1.5px` digital / `0.4 mm` print. |
| **Micro Favicon Symbol** | `16px × 16px` | N/A (Digital only) | Dedicated simplified micro-SVG; zero strokes `< 1.0px`; snapped to integer pixel grid. |

### 4.1 Stroke-Collapse Math
- **Digital Screens**: Any rendered stroke thinner than `0.85 CSS px` on a 1x display (`96 DPI`) loses luminance contrast due to subpixel coverage averaging and falls below WCAG 2.2 SC 1.4.11 (`3:1`). Enforce:
  $$S_{\text{rendered}} = S_{\text{viewBox}} \times \frac{W_{\text{rendered}}}{W_{\text{viewBox}}} \ge 1.0\text{px}$$
- **Offset / Digital Print**: Standard offset lithography exhibits `12%–18%` dot gain on uncoated stock. Minimum positive stroke weight is `0.25 pt` (`0.088 mm`), and minimum knocked-out (reversed white-on-black) stroke weight is `0.5 pt` (`0.176 mm`) to prevent ink bleed from closing the stroke.

---

## 5. Favicon, App Icon & Web Manifest Matrix

Modern browsers, iOS, Android PWAs, and social crawlers require a deterministic multi-format icon suite. Shipping only a legacy `favicon.ico` causes blurry home-screen icons, broken dark-mode browser tabs, and cropped Android adaptive icons.

| Asset File | Exact Dimensions | Format & Color | Purpose & Specification Notes |
| :--- | :--- | :--- | :--- |
| `favicon.ico` | `16×16` + `32×32` (multi-layer ICO) | 32-bit PNG-compressed ICO | Legacy browser fallback, RSS readers, enterprise bookmarks. |
| `favicon.svg` | Scalable (`viewBox="0 0 32 32"`) | Vector SVG + embedded CSS | Modern browsers; adapts automatically to OS Light/Dark tab chrome via `prefers-color-scheme`. |
| `apple-touch-icon.png` | `180×180` | Opaque PNG-24 (no alpha) | iOS/iPadOS Safari Home Screen; iOS applies its own squircle mask (`~22.37%` radius) and fills transparent pixels with black. Include `18px` (`10%`) internal padding. |
| `icon-192.png` | `192×192` | PNG-24 (`purpose: "any"`) | Android Chrome PWA launcher & task switcher. |
| `icon-512.png` | `512×512` | PNG-24 (`purpose: "any"`) | Android PWA splash screen & install banner. |
| `icon-maskable-512.png` | `512×512` (opaque full-bleed) | PNG-24 (`purpose: "maskable"`) | W3C Web App Manifest adaptive icon. Critical logo geometry MUST sit inside the **inner 80% safe circle** (`r = 0.40 × 512 = 204.8px`, diameter `409.6px`, `51.2px` bleed margin on every edge) so circles, squircles, teardrops, and rounded squares never clip the mark. |
| `og-image.png` | `1200×630` (`1.905:1`) | PNG or WebP (`< 300 KB`) | Open Graph / X / LinkedIn / Slack link unfurls. Keep logo and headline inside a centered `1040×510` safe frame to survive square/tight platform crops. |

### 5.1 Adaptive Dark-Mode SVG Favicon (`favicon.svg`)
```xml
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="32" height="32">
  <style>
    .brand-bg { fill: #111827; }
    .brand-fg { fill: #F9FAFB; }
    @media (prefers-color-scheme: dark) {
      .brand-bg { fill: #F9FAFB; }
      .brand-fg { fill: #111827; }
    }
  </style>
  <rect class="brand-bg" x="2" y="2" width="28" height="28" rx="7" />
  <path class="brand-fg" d="M10 9h7.5a5.5 5.5 0 0 1 0 11H14v3h-4V9Zm4 4v3h3.5a1.5 1.5 0 0 0 0-3H14Z" />
</svg>
```

### 5.2 Production HTML `<head>` & `manifest.webmanifest`
```html
<!-- Canonical Favicon & Social Metadata -->
<link rel="icon" href="/favicon.ico" sizes="32x32" />
<link rel="icon" href="/favicon.svg" type="image/svg+xml" />
<link rel="apple-touch-icon" href="/apple-touch-icon.png" />
<link rel="manifest" href="/manifest.webmanifest" />
<meta name="theme-color" content="#FFFFFF" media="(prefers-color-scheme: light)" />
<meta name="theme-color" content="#0B0D12" media="(prefers-color-scheme: dark)" />
<meta property="og:image" content="https://example.com/assets/og-image.png" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta property="og:image:alt" content="Acme Platform — Deterministic Design System Engineering" />
```

```json
{
  "name": "Acme Platform",
  "short_name": "Acme",
  "start_url": "/",
  "display": "standalone",
  "background_color": "#0B0D12",
  "theme_color": "#0B0D12",
  "icons": [
    { "src": "/icons/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any" },
    { "src": "/icons/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any" },
    { "src": "/icons/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable" }
  ]
}
```

---

## 6. Prohibited Usages & Clean SVG Markup

### 6.1 Complete Prohibited Usages List
Every brand guidelines document and PR review gate MUST explicitly forbid these ten violations:

| # | Prohibited Modification | Why It Fails Brand & Engineering Integrity |
| :-: | :--- | :--- |
| 1 | **Non-uniform scaling / stretching** | Destroys modular ratios, circle tangents, and optical stroke compensation. |
| 2 | **Arbitrary rotation or skewing** | Breaks horizontal baseline alignment and visual stability. |
| 3 | **Off-palette recoloring** | Dilutes brand memory structures and frequently breaks WCAG contrast. |
| 4 | **Unapproved drop shadows, glows, bevels, or outlines** | Corrupts silhouette recognition and introduces muddy edges at small sizes. |
| 5 | **Placing over low-contrast or high-frequency noisy imagery** | Fails WCAG 2.2 SC 1.4.11 (`>= 3:1` non-text contrast) without an engineered scrim. |
| 6 | **Invading the clear-space exclusion zone** | Causes visual crowding with nav links, borders, or partner badges. |
| 7 | **Recreating the wordmark with a system or web font** | Loses custom kerning pairs, optical overshoot, and bespoke terminals. |
| 8 | **Rearranging lockup proportions or symbol-to-wordmark gap** | Breaks the ratified `x`-unit relationship between symbol and logotype. |
| 9 | **Using transparent `apple-touch-icon` or unpadded maskable PNGs** | Causes black backgrounds on iOS and clipped edges on Android adaptive launchers. |
| 10 | **Applying arbitrary opacity (`opacity: 0.4`) to full-color lockups** | Produces washed-out midtones that fail contrast; use Monochrome variant instead. |

### 6.2 Good vs. Bad HTML/SVG Logo Implementation

**Bad (Inaccessible, Stretch-Prone, Non-Adaptive):**
```html
<!-- Fails: fixed distorted dimensions, no accessible link label, hardcoded raster PNG -->
<a href="/">
  <img src="/logo-raw.png" width="140" height="48" alt="logo" />
</a>
```

**Good (Semantic, Aspect-Locked, Accessible, Theme-Aware):**
```html
<a href="/" class="brand-logo" aria-label="Acme Home">
  <svg
    class="brand-logo__svg"
    viewBox="0 0 144 32"
    fill="none"
    aria-hidden="true"
    focusable="false"
  >
    <rect x="2" y="2" width="28" height="28" rx="7" fill="var(--color-brand-primary)" />
    <path d="M10 9h7.5a5.5 5.5 0 0 1 0 11H14v3h-4V9Zm4 4v3h3.5a1.5 1.5 0 0 0 0-3H14Z" fill="var(--color-brand-on-primary)" />
    <path d="M44 23V9h14v3.2h-9.8v2.4h8.6v3h-8.6v2.2H58V23H44Z" fill="currentColor" />
  </svg>
</a>
```

---

## 7. Anti-Patterns & Failure Modes

| Failure Mode | Observable Symptom | Root Cause | Deterministic Fix |
| :--- | :--- | :--- | :--- |
| **Bounding-Box Centering Drift** | Play button or triangular logomark looks shifted left inside a circular avatar or button. | Centered by raw bounding box instead of area-weighted visual centroid. | Apply `+(1/12)w` (`~8.3%`) rightward optical offset for equilateral triangles; verify visually inside a circle overlay. |
| **Dark-Tab Invisible Favicon** | Black SVG/PNG favicon disappears completely on macOS/Windows dark-mode browser tabs. | Single hardcoded `#000000` fill with transparent background and no media query. | Ship `favicon.svg` with embedded `@media (prefers-color-scheme: dark)` color switch or high-contrast container pill. |
| **Android Maskable Icon Clipping** | Corner vertices of the logomark are sliced off on Pixel/Samsung home screens. | Reused standard `icon-512.png` with `purpose: "any maskable"` without an `80%` safe zone. | Author a dedicated full-bleed `icon-maskable-512.png` keeping all logo geometry inside the inner `409.6px` diameter circle (`51.2px` margin). |
| **Stroke Collapse in Compact Navbars** | Wordmark counters fill in and thin symbol strokes vanish into grey blur at `24px`. | Scaled Tier 1 display lockup down to micro sizes without switching variants. | Enforce Responsive Size Tiers: swap Horizontal Lockup for Standalone Symbol below `96px` width, and Micro SVG below `32px`. |
| **Redundant Screen-Reader Announcement** | VoiceOver announces `"Acme logo, graphic, link, Acme"` on header navigation. | Putting both `alt="Acme logo"` on the image/SVG and visible text or `aria-label` on the parent `<a>`. | Set `aria-label="Acme Home"` on the `<a>` element and mark the decorative `<svg>` with `aria-hidden="true" focusable="false"`. |
