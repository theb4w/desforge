# Color Theory, OKLCH Engineering & Functional Contrast

Color in interface engineering is a perceptual signal system governed by human photobiology, opponent-process neurology, display gamut physics, and measurable luminance contrast. Treating color as decorative paint produces inaccessible interfaces, incoherent dark modes, and broken brand consistency across displays. This manual establishes the mathematical and engineering standards for constructing color systems in OKLCH, verifying contrast with WCAG 2.2 and APCA, and designing resilient semantics across cultures and color vision deficiencies.

---

## 1. Physics and Human Perception of Color

### 1.1 Visible Spectrum and Trichromatic Photoreception
Human color vision operates over electromagnetic wavelengths between **380 nm** (violet) and **700 nm** (red). The retina contains approximately 6 million cone photoreceptors divided into three spectral sensitivity classes (Young-Helmholtz trichromatic theory):

| Cone Type | Peak Sensitivity ($\lambda_{\max}$) | Approximate Spectral Band | Relative Retinal Population | Primary Perceptual Contribution |
| :--- | :--- | :--- | :--- | :--- |
| **S-cones** (Short) | ~420 nm | 380–500 nm (Blue-Violet) | ~2% | Chromatic blue-yellow axis; negligible luminance contribution |
| **M-cones** (Medium) | ~534 nm | 450–630 nm (Green-Yellow) | ~32% | High luminance sensitivity and red-green discrimination |
| **L-cones** (Long) | ~564 nm | 500–700 nm (Yellow-Red) | ~64% | Dominant luminance sensitivity and red-green discrimination |

Because S-cones represent roughly 2% of the cone population and are absent from the central foveola, pure blue text on black backgrounds exhibits poor spatial acuity and low perceived luminance. Green and yellow wavelengths excite both M- and L-cones simultaneously, which is why the photopic luminosity function $V(\lambda)$ peaks at **555 nm** (yellow-green).

### 1.2 Hering Opponent-Process Theory
Ewald Hering (1878) demonstrated that retinal ganglion cells re-encode raw L/M/S cone outputs into three antagonistic neural channels before transmitting signals to the visual cortex:

1. **Achromatic Luminance Channel ($L + M$):** Encodes lightness vs. darkness (Black–White). This channel drives edge detection, typography legibility, and spatial resolution.
2. **Red–Green Opponent Channel ($L - M$):** Encodes redness against greenness. Humans cannot perceive a "reddish-green" hue because the channel fires in opposite polarity.
3. **Blue–Yellow Opponent Channel ($S - (L + M)$):** Encodes blueness against yellowness. Humans cannot perceive a "bluish-yellow" hue.

**Engineering implication:** Luminance contrast ($L + M$) is processed at significantly higher spatial frequency than chromatic contrast. Fine details such as body text, 1px borders, and micro-icons must rely on luminance separation rather than hue separation alone.

### 1.3 Simultaneous Contrast (Josef Albers)
In *Interaction of Color* (1963), Josef Albers proved that color perception is strictly relational: the human visual system continuously recalibrates local chromaticity and lightness against surrounding surfaces.

- **Lightness induction:** A mid-gray surface (`oklch(0.55 0 0)`) appears noticeably darker when surrounded by a white canvas (`oklch(0.98 0 0)`) and noticeably lighter when surrounded by a near-black canvas (`oklch(0.15 0 0)`).
- **Chromatic induction:** A neutral gray placed on a saturated blue background induces a subtle warm yellow cast in the gray through opponent-channel adaptation.
- **Design system consequence:** A single static hex token for a brand accent or border cannot behave identically across light and dark surfaces. Semantic tokens must adjust lightness and chroma per surface polarity to preserve perceived weight and contrast.

---

## 2. Color Spaces and Display Gamuts

### 2.1 Gamuts: sRGB vs. Display-P3
- **sRGB (IEC 61966-2-1):** The universal baseline gamut covering approximately 35.9% of the CIE 1931 chromaticity diagram. Required as a guaranteed fallback for legacy displays, SDR projectors, and non-color-managed browsers.
- **Display-P3:** Wide-gamut standard using DCI-P3 primaries with a D65 white point and sRGB transfer curve. Covers approximately 45.5% of CIE 1931 (~25% more color volume than sRGB), unlocking higher chroma in greens, reds, and oranges on modern OLED and Retina displays.

### 2.2 Why HSL and HSV Fail Perceptual Lightness
HSL (Hue, Saturation, Lightness) and HSV (Hue, Saturation, Value) are cylindrical rearrangements of the sRGB cube. They ignore human cone sensitivity:

| Color | Hex | HSL | WCAG Relative Luminance ($L$) | OKLCH |
| :--- | :--- | :--- | :--- | :--- |
| Pure Yellow | `#FFFF00` | `hsl(60, 100%, 50%)` | `0.9278` (very bright) | `oklch(0.968 0.211 109.8)` |
| Pure Cyan | `#00FFFF` | `hsl(180, 100%, 50%)` | `0.7874` (bright) | `oklch(0.905 0.155 194.8)` |
| Pure Red | `#FF0000` | `hsl(0, 100%, 50%)` | `0.2126` (dark-mid) | `oklch(0.628 0.258 29.2)` |
| Pure Blue | `#0000FF` | `hsl(240, 100%, 50%)` | `0.0722` (very dark) | `oklch(0.452 0.313 264.1)` |

All four colors share `L = 50%` in HSL, yet yellow has **12.8x** the relative luminance of blue. Generating semantic badges or status pills by rotating HSL hue while holding `S` and `L` constant produces illegible white text on yellow and illegible dark text on blue.

### 2.3 CIE XYZ, CIE LAB, CIE LCH, and OKLCH
- **CIE XYZ (1931):** Device-independent tristimulus model derived from human color-matching experiments; linear in light energy, non-uniform in perception.
- **CIE LAB / LCH (1976):** Attempted perceptual uniformity, but exhibits severe hue-nonlinearity in the blue region (260°–310°): reducing chroma in CIE LCH blue shifts perceived hue toward purple.
- **OKLCH (Björn Ottosson, 2020):** Polar form of the OKLab perceptual color space, optimized via least-squares fitting against CAM16 and OSA-UCS perceptual datasets.
  - **`L` (Perceptual Lightness):** `0` (pure black) to `1` (pure white), or `0%` to `100%`. Equal `L` across any hue guarantees closely matched perceived lightness and predictable contrast ratios.
  - **`C` (Chroma):** `0` (achromatic gray) to ~`0.4` (theoretical maximum; sRGB typically caps between `0.08` and `0.32` depending on hue and lightness).
  - **`H` (Hue Angle):** `0°` to `360°` (0°/360° pink-red, ~30° red-orange, ~90° yellow, ~145° green, ~200° cyan, ~260° blue, ~310° violet).

### 2.4 CSS Color Level 4 `oklch()` Syntax and sRGB Fallback
Every OKLCH token intended for production must either stay within the sRGB gamut or declare an explicit sRGB fallback before enhancing to Display-P3 via `@supports`:

```css
:root {
  /* sRGB-safe fallback declared first */
  --color-brand-primary: #2563eb;
  --color-brand-surface: #eff6ff;
}

@supports (color: oklch(0.55 0.22 262)) {
  :root {
    --color-brand-primary: oklch(0.546 0.215 262.88);
    --color-brand-surface: oklch(0.970 0.014 254.60);
  }
}

/* Optional wide-gamut P3 enhancement for vibrant brand accents */
@media (color-gamut: p3) {
  @supports (color: oklch(0.55 0.26 262)) {
    :root {
      --color-brand-primary: oklch(0.546 0.255 262.88);
    }
  }
}
```

When mapping an out-of-gamut OKLCH color into sRGB, always preserve `L` and `H` while reducing `C` via binary search until all linear RGB channels lie within $[0, 1]$. Clipping raw RGB channels distorts both hue and lightness.

---

## 3. Complete Chromatic Harmonies in OKLCH

Because OKLCH hue angles are perceptually uniform, harmonic relationships translate directly into deterministic angular offsets $\Delta H \pmod{360^\circ}$ around a base hue $H_0$ (example below uses $H_0 = 260^\circ$, Cobalt Blue):

| Harmony | Hue Offsets ($\Delta H$) | Example Angles ($H_0 = 260^\circ$) | Visual Tension & Engineering Use Case |
| :--- | :--- | :--- | :--- |
| **1. Monochromatic** | $0^\circ$ | $260^\circ$ | Lowest chromatic noise; relies on lightness (`L`) and chroma (`C`) steps. Ideal for enterprise SaaS, financial dashboards, and dense workflows. |
| **2. Analogous** | $0^\circ, -30^\circ, +30^\circ$ | $260^\circ, 230^\circ, 290^\circ$ | Cohesive, low-friction visual flow. Ideal for gradients, multi-series related data, and calm editorial surfaces. |
| **3. Complementary** | $0^\circ, +180^\circ$ | $260^\circ, 80^\circ$ | Maximum chromatic opposition. Use sparingly: assign 90% visual weight to $H_0$ and reserve $+180^\circ$ for isolated primary CTAs or critical alerts. |
| **4. Split-Complementary** | $0^\circ, +150^\circ, +210^\circ$ | $260^\circ, 50^\circ, 110^\circ$ | Retains strong focal contrast without the harsh vibrating edge of pure complements. Effective for marketing hero sections and secondary accents. |
| **5. Triadic** | $0^\circ, +120^\circ, +240^\circ$ | $260^\circ, 20^\circ, 140^\circ$ | Balanced three-way separation. Ideal for categorical data visualization and distinct workspace roles when chroma is moderated ($C \le 0.16$). |
| **6. Tetradic (Double-Complementary)** | Square: $0^\circ, +90^\circ, +180^\circ, +270^\circ$<br>Rectangle: $0^\circ, +60^\circ, +180^\circ, +240^\circ$ | Square: $260^\circ, 350^\circ, 80^\circ, 170^\circ$<br>Rect: $260^\circ, 320^\circ, 80^\circ, 140^\circ$ | Highest complexity; requires strict dominance hierarchy (60% neutral canvas, 30% primary/secondary, 10% remaining accents) to avoid visual chaos. |

```css
/* Deterministic OKLCH Relative Color Harmony Tokens */
:root {
  --hue-base: 260;
  --color-primary: oklch(0.55 0.20 var(--hue-base));
  --color-analogous-cool: oklch(0.55 0.16 calc(var(--hue-base) - 30));
  --color-analogous-warm: oklch(0.55 0.16 calc(var(--hue-base) + 30));
  --color-complementary: oklch(0.70 0.16 calc(var(--hue-base) + 180));
  --color-split-comp-a: oklch(0.65 0.18 calc(var(--hue-base) + 150));
  --color-split-comp-b: oklch(0.68 0.16 calc(var(--hue-base) + 210));
  --color-triadic-a: oklch(0.60 0.18 calc(var(--hue-base) + 120));
  --color-triadic-b: oklch(0.60 0.16 calc(var(--hue-base) + 240));
}
```

---

## 4. Cultural Color Psychology and Cross-Cultural Semantics

Color symbolism is culturally learned rather than biologically universal. Global products must never rely on raw color associations to communicate domain meaning without explicit textual, numeric, or iconic reinforcement.

| Hue | Western Semantics | East Asian Semantics | Middle East / South Asia | UI Engineering Rule |
| :--- | :--- | :--- | :--- | :--- |
| **Red** | Danger, error, debt, stop, urgency | Prosperity, celebration, **stock market gains** (China, Japan, Korea) | Purity, celebration (India); caution | Always pair red with directional arrows (`+` / `-`), explicit labels, and status icons. Allow locale-aware financial polarity overrides. |
| **Green** | Success, growth, go, safety, eco | Nature, youth, **stock market losses** (China, Taiwan, Japan) | Vitality, sacred heritage | Never use green alone to signify positive delta in global fintech UIs. |
| **White** | Purity, minimalism, cleanliness | Mourning, funerary rites (traditional contexts) | Peace, clarity | Treat white as a structural canvas surface rather than a symbolic badge. |
| **Yellow / Amber** | Warning, caution, optimism | Imperial authority, honor, sacredness | Auspiciousness, commerce | Ensure dark ink on yellow surfaces (`L_ink <= 0.25`); yellow fails contrast against white. |
| **Blue** | Trust, corporate stability, calm | Immortality, healing, technology | Protection, spirituality | Safest cross-cultural default for primary interactive actions and links. |

---

## 5. 50–950 Tonal Ramp Engineering in OKLCH

A production color ramp maps 11 standardized steps (`50, 100, 200, 300, 400, 500, 600, 700, 800, 900, 950`) across perceptual lightness `L` with a **parabolic chroma envelope**:

$$C(L) = C_{\max} \cdot \left(1 - \left(\frac{L - L_{\text{peak}}}{w}\right)^2\right)_+$$

where $L_{\text{peak}} \approx 0.58$ and $C$ tapers smoothly toward `0.01–0.02` at `50` ($L \approx 0.97$) and `950` ($L \approx 0.18$). Tapering chroma at extreme lightness values prevents sRGB gamut clipping and avoids garish neon tints on light backgrounds or muddy oversaturation in dark shadows.

### 5.1 Canonical Blue Tonal Ramp (sRGB-Verified OKLCH)

| Step | OKLCH Specification | Hex Fallback | WCAG vs. White (`#FFFFFF`) | WCAG vs. Near-Black (`#0A0F1E`) | Primary Role |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `50` | `oklch(0.970 0.014 255)` | `#EFF6FF` | 1.09:1 | 17.5:1 | Subtle tinted canvas / banner bg |
| `100` | `oklch(0.932 0.032 256)` | `#DBEAFE` | 1.24:1 | 15.4:1 | Hover surface / badge fill |
| `200` | `oklch(0.865 0.068 256)` | `#BFDBFE` | 1.54:1 | 12.4:1 | Subtle border / active highlight |
| `300` | `oklch(0.775 0.115 258)` | `#93C5FD` | 2.02:1 | 9.45:1 | Dark-mode focus ring / icon |
| `400` | `oklch(0.675 0.168 260)` | `#60A5FA` | 2.75:1 | 6.95:1 | Dark-mode link / interactive ink |
| `500` | `oklch(0.585 0.205 262)` | `#3B82F6` | 3.68:1 | 5.19:1 | Brand fill (UI >= 3:1; large text) |
| `600` | `oklch(0.505 0.210 263)` | `#2563EB` | **5.17:1 (AA)** | 3.70:1 | Light-mode primary button / link |
| `700` | `oklch(0.435 0.185 264)` | `#1D4ED8` | **6.96:1 (AA+)** | 2.74:1 | Hover primary / high-contrast link |
| `800` | `oklch(0.365 0.145 264)` | `#1E40AF` | **9.40:1 (AAA)** | 2.03:1 | Pressed primary / dark badge ink |
| `900` | `oklch(0.295 0.105 265)` | `#1E3A8A` | **11.9:1 (AAA)** | 1.60:1 | High-emphasis tinted ink |
| `950` | `oklch(0.210 0.065 265)` | `#172554` | **15.1:1 (AAA)** | 1.26:1 | Deepest brand surface |

### 5.2 Deterministic Step-Delta Contrast Guarantees
When lightness steps are spaced uniformly in OKLCH across all hues:
- **$\Delta\text{step} \ge 400$** (e.g., `100` on `500`, or `500` on `900`): guarantees **$\ge 3.0:1$** (WCAG AA UI components and large text).
- **$\Delta\text{step} \ge 500$** (e.g., `50` on `600`, or `200` on `700`): guarantees **$\ge 4.5:1$** (WCAG AA normal body text).
- **$\Delta\text{step} \ge 600$** (e.g., `50` on `700`, or `100` on `800`): guarantees **$\ge 7.0:1$** (WCAG AAA enhanced text contrast).

---

## 6. Semantic Color Roles

Raw palette steps (`blue.600`, `slate.900`) must never be referenced directly in component styles. Map primitives into six semantic role categories:

| Semantic Role | Purpose | Engineering Rules |
| :--- | :--- | :--- |
| **Brand / Accent** | Primary CTAs, active tabs, selected states, links | Reserve for interactive affordances; keep <= 10% of viewport area to preserve pre-attentive pop-out. |
| **Neutral / Gray** | Surfaces, body text, muted metadata, structural dividers | Prefer **tinted neutrals** (`C = 0.006–0.014` aligned with brand hue) for warmth/cohesion, or pure neutral (`C = 0`) for color-critical photo/design editors. |
| **Surface / Canvas** | Page background, cards, modals, popovers | Define 4–5 elevation tiers (`surface.canvas`, `surface.default`, `surface.raised`, `surface.overlay`). |
| **Text / Icon Ink** | Primary, secondary, muted, inverse, and on-accent typography | Never drop secondary text below 4.5:1 (`AA`). Inverse ink must be paired exclusively with dark/accent fills. |
| **Border / Divider** | Structural hairlines, input outlines, focus rings | Interactive input borders require **>= 3:1** contrast against adjacent surfaces (WCAG 1.4.11). Decorative dividers may sit at 1.5:1–2.5:1. |
| **Feedback** | `success` (green ~145°), `warning` (amber ~75°), `danger` (red ~25°), `info` (blue ~255°) | Each feedback role requires four tokens: `surface` (subtle fill), `border` (3:1 boundary), `ink` (4.5:1 text), and `solid` (high-emphasis badge/icon). |

---

## 7. Functional Contrast Verification

### 7.1 WCAG 2.1 / 2.2 Relative Luminance and Contrast Ratio
Given 8-bit sRGB channels $R_{8}, G_{8}, B_{8} \in [0, 255]$, normalize $C_{\text{sRGB}} = C_8 / 255$ and linearize each channel:

$$C_{\text{lin}} = \begin{cases} \dfrac{C_{\text{sRGB}}}{12.92} & \text{if } C_{\text{sRGB}} \le 0.04045 \\[8pt] \left(\dfrac{C_{\text{sRGB}} + 0.055}{1.055}\right)^{2.4} & \text{if } C_{\text{sRGB}} > 0.04045 \end{cases}$$

Compute relative luminance $L \in [0, 1]$:

$$L = 0.2126 \cdot R_{\text{lin}} + 0.7152 \cdot G_{\text{lin}} + 0.0722 \cdot B_{\text{lin}}$$

Compute contrast ratio $CR \in [1, 21]$ where $L_1 = \max(L_{\text{fg}}, L_{\text{bg}})$ and $L_2 = \min(L_{\text{fg}}, L_{\text{bg}})$:

$$CR = \frac{L_1 + 0.05}{L_2 + 0.05}$$

| WCAG 2.2 Level | Normal Text (`< 18pt / 24px` or `< 14pt / 18.67px` bold) | Large Text (`>= 18pt / 24px` or `>= 14pt / 18.67px` bold) | UI Components & Graphical Objects (SC 1.4.11) |
| :--- | :--- | :--- | :--- |
| **AA (Minimum Release Gate)** | **>= 4.5:1** | **>= 3.0:1** | **>= 3.0:1** |
| **AAA (Enhanced Legibility)** | **>= 7.0:1** | **>= 4.5:1** | **>= 3.0:1** (recommended >= 4.5:1) |

### 7.2 APCA (Accessible Perceptual Contrast Algorithm — W3 0.0.98G-4g)
WCAG 2.x contrast ratios are polarity-blind and overestimate legibility for dark-mode pairs while underestimating saturated white-on-accent buttons. **APCA** (Andrew Somers, W3C WCAG 3.0 working draft) models human contrast sensitivity as a function of polarity, spatial frequency, and screen luminance adaptation.

1. **Luminance ($Y$):** $Y = 0.2126729 \cdot R^{2.4} + 0.7151522 \cdot G^{2.4} + 0.0721750 \cdot B^{2.4}$ (using normalized $R, G, B \in [0,1]$).
2. **Soft Black Clamp:** If $Y < 0.022$, apply $Y \leftarrow Y + (0.022 - Y)^{1.414}$.
3. **Polarity-Aware Power Curve:**
   - **Normal Polarity (Dark text on Light background, $Y_{\text{bg}} > Y_{\text{txt}}$):**
     $$S_{\text{APC}} = \left(Y_{\text{bg}}^{0.56} - Y_{\text{txt}}^{0.57}\right) \times 1.14$$
     $$L_c = \begin{cases} 0 & \text{if } S_{\text{APC}} < 0.1 \\ (S_{\text{APC}} - 0.027) \times 100 & \text{otherwise} \end{cases}$$
   - **Reverse Polarity (Light text on Dark background, $Y_{\text{bg}} \le Y_{\text{txt}}$):**
     $$S_{\text{APC}} = \left(Y_{\text{bg}}^{0.65} - Y_{\text{txt}}^{0.62}\right) \times 1.14$$
     $$L_c = \begin{cases} 0 & \text{if } S_{\text{APC}} > -0.1 \\ (S_{\text{APC}} + 0.027) \times 100 & \text{otherwise} \end{cases}$$

$L_c$ is **signed**: positive values (`+106.0` for `#000` on `#FFF`) indicate dark-on-light; negative values (`-107.9` for `#FFF` on `#000`) indicate light-on-dark.

| $|L_c|$ Threshold | Functional Use Case | Minimum Typography Guidance |
| :--- | :--- | :--- |
| **$\ge 90$** | Preferred fluent body text | 14px–16px Regular (400) long-form reading |
| **$\ge 75$** | Minimum fluent body text | 16px Regular (400) or 14px Medium (500) |
| **$\ge 60$** | Content text, labels, metadata | 18px Regular (400) or 14px–16px Bold (700) |
| **$\ge 45$** | Large headlines, display UI, icons | >= 24px Bold (700) or >= 36px Regular (400) |
| **$\ge 30$** | Spot text, placeholders, disabled controls | Non-critical UI chrome and inactive labels only |
| **$< 15$** | Invisible / decorative threshold | Fails perceptual separation for all functional content |

**Dual-Gate Policy:** Ship WCAG 2.2 AA as the legal compliance gate AND validate APCA $|L_c|$ to eliminate dark-mode halation and low-legibility mid-tone pairs.

---

## 8. Color Vision Deficiency (CVD) Engineering

Approximately **8% of males** and **0.5% of females** (~300 million people globally) experience congenital Color Vision Deficiency.

| CVD Condition | Affected Cone | Approximate Male Prevalence | Collapsed Spectral Axis | Simulation Model |
| :--- | :--- | :--- | :--- | :--- |
| **Deuteranomaly / Deuteranopia** | M-cone (shifted / absent) | ~5.0% / ~1.0% | Red–Green | Viénot et al. (1999) / Brettel et al. (1997) |
| **Protanomaly / Protanopia** | L-cone (shifted / absent) | ~1.0% / ~1.0% | Red–Green (plus darkened reds) | Viénot et al. (1999) / Brettel et al. (1997) |
| **Tritanomaly / Tritanopia** | S-cone (shifted / absent) | ~0.01% | Blue–Yellow | Brettel et al. (1997) two-plane projection |
| **Achromatopsia** | All cones absent | ~0.003% | All chromaticity (luminance only) | Photopic grayscale projection |

### 8.1 Viénot (1999) Linear sRGB Dichromacy Simulation Matrices
To test a palette deterministically, linearize sRGB $(R, G, B)$ and multiply by the $3 \times 3$ simulation matrix before re-encoding:

- **Protanopia:** `[[0.152286, 1.052583, -0.204868], [0.114503, 0.786281, 0.099216], [-0.003882, -0.048116, 1.051998]]`
- **Deuteranopia:** `[[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]]`

### 8.2 Mandatory Non-Color Redundancy (WCAG 1.4.1)
Color must never be the sole visual channel conveying state, error, or data category:
- **Form validation:** Pair error borders with an inline icon, explicit text message, and `aria-invalid="true"`.
- **Charts and DataViz:** Combine color-blind-safe palettes (Okabe-Ito or Viridis) with distinct line dash styles, marker shapes, and direct data labels.
- **Inline links:** Maintain an underline (`text-decoration: underline`) or guarantee both >= 3:1 contrast against surrounding body text AND a non-color hover/focus indicator.

---

## 9. Deterministic Verification Workflow (`check_color_contrast.py`)

Never eyeball contrast ratios. Run `scripts/check_color_contrast.py` in CI and during token authoring:

```bash
# Single pair check (supports hex, rgb(), and oklch())
python -B skills/visual-foundations-semiotics/scripts/check_color_contrast.py \
  --fg "oklch(0.505 0.210 263)" --bg "#FFFFFF" --min-wcag 4.5 --min-apca 60 --json

# Batch audit a semantic token pair manifest
python -B skills/visual-foundations-semiotics/scripts/check_color_contrast.py \
  --palette tokens/contrast-pairs.json --json

# Internal math verification against canonical WCAG/APCA vectors
python -B skills/visual-foundations-semiotics/scripts/check_color_contrast.py --self-test
```

---

## 10. Good vs. Bad Patterns & Failure Modes

### Good vs. Bad Engineering Comparison

| Dimension | Bad Pattern (Avoid) | Good Pattern (Standard) |
| :--- | :--- | :--- |
| **Palette generation** | Rotating HSL hue by 60° at fixed `S=80%, L=50%` | Generating 50–950 OKLCH ramps with matched `L` and parabolic chroma |
| **Dark mode conversion** | Applying CSS `filter: invert(1)` or swapping black/white blindly | Re-mapping semantic tokens to dark-calibrated OKLCH lightness and reduced chroma |
| **Disabled text** | Setting `opacity: 0.25` on muted text over a tinted surface | Explicit disabled token checked against APCA `|Lc| >= 30` when informational |
| **Error states** | Turning an input border red without icon or text | Red border (`>= 3:1`) + alert icon + error copy + `aria-describedby` |

### Critical Failure Modes
1. **The Yellow-on-White Trap:** Using brand yellow (`oklch(0.85 0.18 90)`) for white-text buttons or light-mode warning text. Yellow's high luminance (~0.70) yields `< 1.5:1` against white. Fix: pair yellow/amber backgrounds with dark ink (`step 950`) or shift warning text to deep ochre (`oklch(0.48 0.14 68)`).
2. **Dark-Mode Halation (Pure White on Pure Black):** `#FFFFFF` on `#000000` (`21:1`, `Lc -107.9`) causes astigmatic blooming and eye fatigue during extended reading. Fix: use off-black canvas (`oklch(0.16 0.01 260)`) with soft off-white ink (`oklch(0.93 0.006 260)`, `CR ~14:1`, `Lc ~-92`).
3. **Out-of-Gamut Chroma Clipping:** Authoring `oklch(0.65 0.32 145)` without fallback or gamut-mapping causes browsers to clip channels unpredictably, shifting hue and invalidating contrast calculations.
4. **HSL Gray Mud:** Desaturating brand colors to pure neutral (`C=0`) next to warm or cool surfaces makes grays look flat or unintentionally tinted via simultaneous contrast. Fix: inject `0.005–0.012` chroma from the brand hue into neutral ramps.

---

## Canonical References
- Albers, J. (1963). *Interaction of Color*. Yale University Press.
- Ottosson, B. (2020). *A Perceptual Color Space for Image Processing (OKLab)*. https://bottosson.github.io/posts/oklab/
- W3C (2023). *Web Content Accessibility Guidelines (WCAG) 2.2* — SC 1.4.1, 1.4.3, 1.4.6, 1.4.11.
- Somers, A. (2022–2024). *APCA Contrast Prediction (W3 0.0.98G-4g)* — W3C Silver / WCAG 3.0 Working Draft.
- Viénot, F., Brettel, H., & Mollon, J. D. (1999). *Digital Video Colourmaps for Checking the Legibility of Displays by Dichromats*. Color Research & Application, 24(4), 243–252.
- W3C CSS Working Group (2024). *CSS Color Module Level 4*.
