# Editorial Typography, Modular Scales & Fluid Type Engineering

> **Canonical Sources**: Robert Bringhurst (*The Elements of Typographic Style*, 4th ed., 2012), Ellen Lupton (*Thinking with Type*, 3rd ed., 2024), Emil Ruder (*Typographie*, 1967), Tim Brown (*Flexible Typesetting*, 2018), W3C WCAG 2.2 SC 1.4.4 (Resize Text) & SC 1.4.12 (Text Spacing), OpenType Specification 1.9.

Typography carries `85%–95%` of the informational payload in modern digital products. Editorial craft and mathematical precision—not ad-hoc pixel sizes—determine reading velocity, scanning accuracy, brand voice, and accessibility compliance. Every typographic scale specified with this manual MUST be verified deterministically using `scripts/generate_type_scale.py`.

---

## 1. Complete Type Anatomy (16 Canonical Metrics)

Understanding letterform anatomy enables objective typeface evaluation and prevents clipping, vertical misalignment, and poor legibility at small UI sizes (`11px–14px`).

| Term | Anatomical Definition | UI / CSS Engineering Impact |
| :--- | :--- | :--- |
| **1. Baseline** | Invisible horizontal line upon which the flat bottoms of uppercase and lowercase glyphs sit. | Primary alignment rail for inline icons, badges, inputs, and `align-items: baseline`. |
| **2. Cap Height** | Distance from baseline to the flat top of uppercase letters (`H`, `E`). | Determines optical vertical centering inside single-line buttons and chips (`text-box-trim` / `cap` unit). |
| **3. x-Height** | Distance from baseline to the top of lowercase `x` (mean line). | Strongest predictor of small-size UI legibility; target `x-height / cap-height` ratio of `0.50–0.55` for UI sans-serifs. |
| **4. Ascender** | Vertical stroke of lowercase letters (`b`, `d`, `h`, `k`, `l`) rising above the x-height (often slightly above cap height). | Governs top line-height clearance; tight leading causes ascenders to collide with descenders on the line above. |
| **5. Descender** | Portion of lowercase letters (`g`, `j`, `p`, `q`, `y`) dropping below the baseline. | Requires sufficient bottom padding in `overflow: hidden` single-line containers and `text-underline-offset: 0.15em`. |
| **6. Counter** | Fully enclosed negative space inside a glyph (`o`, `p`, `e`, `a`, `d`). | Generous counters prevent ink-trapping and pixel mushing on low-DPI (`1x`) monitors. |
| **7. Aperture** | Partially open negative space where a counter opens to the exterior (`c`, `e`, `s`, `a`, `3`, `6`, `9`). | Open apertures prevent `c`/`e`/`o` and `3`/`8` confusion at `12px–14px`. |
| **8. Bowl** | Curved closed stroke forming a counter (`b`, `d`, `p`, `B`, `R`). | Controls perceived warmth and horizontal glyph width. |
| **9. Stem** | Primary vertical or diagonal structural stroke of a letter (`I`, `H`, `N`). | Defines stroke weight (`wght`) and subpixel grid-fitting crispness. |
| **10. Crossbar** | Horizontal stroke connecting two stems (`H`, `A`) or crossing a stem (`t`, `f`, `e`). | High crossbars increase lower-counter volume and improve lowercase `e` clarity. |
| **11. Terminal** | End of any stroke that does not terminate in a serif (ball, teardrop, sheared, flat). | Sheared/angled terminals widen apertures; flat horizontal terminals close them. |
| **12. Serif** | Small structural projection finishing the end of a main stroke. | Guides horizontal saccadic flow in long-form print/high-DPI editorial reading. |
| **13. Bracket** | Curved or wedged fillet joining a serif to its main stem. | Bracketed serifs survive screen rendering better than hairline unbracketed serifs. |
| **14. Stress Axis** | Angle of the thinnest-to-thickest stroke transition inside curved bowls (diagonal in Humanist/Garalde; vertical in Didone/Modern). | Vertical stress with extreme thin strokes creates sparkle at display sizes but breaks up below `18px`. |
| **15. Overshoot** | Deliberate vertical extension (`1.5%–3%`) of curved (`O`, `S`) and pointed (`A`, `V`) apexes past the flat cap/baseline. | Compensates for optical illusion so round glyphs appear equal in height to square glyphs (`H`). |
| **16. Em-Square** | Virtual coordinate grid (`1000` or `2048` UPM) housing a glyph's design space; equals `1em` in CSS `font-size`. | Two fonts set at `16px` can appear `15%` different in size due to differing cap-height/x-height fill within the em-square. |

---

## 2. Typographic Classification (Complete Vox-ATypI Taxonomy) & UI Legibility

| Vox-ATypI Class | Defining Traits | Canonical Examples | UI / Editorial Suitability |
| :--- | :--- | :--- | :--- |
| **1. Humanist / Venetian Serif** | Calligraphic diagonal stress, sloped `e` crossbar, low stroke contrast, heavy bracketed serifs. | Centaur, Adobe Jenson | Long-form literary/editorial headers; warm historical brand authority. |
| **2. Garalde / Old-Style Serif** | Diagonal stress, moderate contrast, refined bracketed serifs, crisp proportions. | Garamond, Caslon, Newsreader | High-DPI editorial articles, publishing platforms, luxury/heritage brands. |
| **3. Transitional Serif** | Near-vertical stress, sharper contrast, crisp horizontal serifs. | Baskerville, Georgia, Source Serif 4 | Long-form reading, legal/financial reports, authoritative landing headlines. |
| **4. Didone / Modern Serif** | Strict vertical stress, extreme thick/thin hairline contrast, unbracketed flat serifs. | Bodoni, Didot, Playfair Display | **Display only (`>= 32px`)**; hairlines vanish at body sizes (never use for UI body). |
| **5. Slab Serif / Mechanistic** | Thick rectangular serifs, low contrast, sturdy geometric or humanist skeletons. | Rockwell, Roboto Slab, Zilla Slab | Technical editorial branding, bold hero headlines, industrial/hardware products. |
| **6. Grotesque Sans** | Early industrial sans-serifs, slight stroke modulation, spurred `G`, double-story `a`/`g`. | Franklin Gothic, Akzidenz-Grotesk, Space Grotesk | Expressive editorial UI, bold headings, distinctive technical products. |
| **7. Neo-Grotesque Sans** | Neutral uniform stroke weight, tight apertures, single-story `g`, Swiss Style neutrality. | Helvetica, Neue Haas Grotesk, Inter | Universal UI workhorse—**audit homoglyphs** (`Inter` requires `cv05`/`cv11` or careful sizing for `I/l/1`). |
| **8. Geometric Sans** | Constructed from pure circles and triangles, monolinear strokes, circular `O`/`a`. | Futura, Avenir, Plus Jakarta Sans, DM Sans | Display headings, geometric brand marks, marketing heroes; watch `I/l/1` ambiguity in dense UI tables. |
| **9. Humanist Sans** | Calligraphic proportions, wide open apertures, distinct `I`/`l`/`1`, varied widths. | Frutiger, Myriad, IBM Plex Sans, Source Sans 3, Atkinson Hyperlegible | **Gold standard for UI legibility**, dashboards, forms, healthcare, and accessibility-critical apps. |
| **10. Monospace** | Fixed advance width across all glyphs; unmistakable `0` (slashed/dotted), `1`, `l`, `I`. | JetBrains Mono, IBM Plex Mono, Fira Code | Code editors, API docs, terminal output, financial tickers, tabular IDs/hashes. |
| **11. Display & Script** | High-personality, decorative, calligraphic, or ultra-condensed forms. | Fraunces (display opsz), Pacifico | Short hero accents (`<= 6` words) strictly above `36px`; prohibited for UI controls or body text. |

### Mandatory 5-Point UI Legibility Gate (Pre-Selection Test)
Before approving any primary UI typeface, render this diagnostic string at `12px`, `14px`, and `16px`:
`Il1 | O0Q | rn m | c e o s a | 123,456.78 vs 888,999.00`
1. **x-Height Ratio**: `x-height / cap-height` lies between `0.50` and `0.55`.
2. **Open Apertures**: `c`, `e`, `s`, `a`, `6`, `9` remain clearly open at `12px`.
3. **Homoglyph Disambiguation**: `I` (uppercase i), `l` (lowercase L), and `1` (digit one) are visually distinct; `O` and `0` are unambiguous.
4. **Kerning Pairs**: `r` + `n` never collapses into `m`.
5. **Tabular Numerals**: Font ships native `tnum` (tabular lining figures) so financial columns align vertically.

---

## 3. Microtypography vs. Macrotypography

### 3.1 Microtypography (Character & Line-Level Craft)
- **Optical Kerning**: Always enable `font-kerning: normal;` (default in modern browsers, explicit in reset) for proportional text.
- **Inverse Tracking (Letter-Spacing Curve)**: Human perception requires tighter tracking as font size grows and looser tracking as font size shrinks (especially in uppercase). Never apply uniform `letter-spacing: 0` across a `11px` eyebrow and a `64px` hero headline:
  - Display (`>= 48px`): `-0.025em` to `-0.03em`
  - Large Headings (`28px–44px`): `-0.015em` to `-0.02em`
  - Body (`16px–20px`): `0em` (or `-0.005em` for Neo-Grotesques)
  - Small UI (`12px–14px`): `+0.005em` to `+0.01em`
  - All-Caps Eyebrows / Badges (`10px–12px`): `+0.06em` to `+0.08em` (Bringhurst: "Never set lowercase with wide tracking, and always letterspace strings of capitals.")
- **Optical Margin Alignment & Hanging Punctuation**: Use `hanging-punctuation: first allow-end last;` where supported so opening quotes and bullets hang outside the vertical text rail, preserving a razor-sharp left edge.
- **Line Wrapping, Widows & Orphans**:
  - Apply `text-wrap: balance;` on headings (`h1`–`h4`, max `<= 4` lines) to eliminate awkward single-word last lines (widows).
  - Apply `text-wrap: pretty;` on body paragraphs (`p`) to optimize rag rhythm and prevent orphan words at paragraph ends.
  - Enable `hyphens: auto;` only on narrow multi-column editorial containers (`< 35ch`) with explicit `lang` attributes on `<html>`.

### 3.2 Macrotypography (Page-Level Structural Architecture)
- **Alignment**: Default to **flush-left, ragged-right** (`text-align: start`) for LTR UI and editorial reading. Reserve centered text strictly for short symmetric hero blocks (`<= 3` lines). **Prohibit `text-align: justify`** on web columns narrower than `60ch` without hyphenation—it creates distracting vertical whitespace "rivers" and harms dyslexic readers (WCAG AAA SC 1.4.8).
- **Hierarchy Separation**: Combine at least **two** typographic variables (e.g., `size + weight` or `size + luminance`) to distinguish heading levels cleanly without over-relying on weight alone.

---

## 4. Optimal Measure, Leading Formulas & 4px/8px Baseline Grid

### 4.1 Optimal Line Measure (Characters per Line)
Robert Bringhurst defines the comfortable single-column reading measure as **45 to 75 characters** (including spaces), with **66 characters** as the ideal center. Lines exceeding `80ch` cause return-sweep errors (users re-read the same line or skip a line); lines under `35ch` cause exhausting rhythmic chopping.
- **CSS Enforcement**: `max-width: 65ch;` on editorial prose containers (`p`, `article`, documentation body).

### 4.2 Leading (Line-Height) Scaling Formulas
Leading is NOT a fixed constant; it must increase with **longer line measures** and **larger x-heights**, and decrease as **font size increases**:

| Typographic Role | Font Size Range | Target Ratio | Rationalized Behavior |
| :--- | :--- | :--- | :--- |
| **Display / Hero** | `36px–72px` | `1.05–1.18` | Large glyphs already carry ample internal negative space; loose leading breaks multi-line headlines apart. |
| **Section Headings** | `20px–32px` | `1.20–1.30` | Tight cohesion so multi-line headings read as one perceptual unit. |
| **Compact UI Controls** | `12px–16px` | `1.25–1.40` | Single-line buttons, nav items, table cells, and badges. |
| **Editorial / Body Copy** | `15px–18px` | `1.45–1.60` | Generous horizontal channels guiding return sweeps across `60–66ch` measures (WCAG SC 1.4.12 requires resilience up to `>= 1.5`). |

### 4.3 4px / 8px Baseline Grid Snapping Math
To preserve strict vertical rhythm across a 4px spatial system, snap every computed `line-height` upward to the nearest `4px` multiple:

$$\text{lh}_{\text{px}} = 4 \cdot \left\lceil \frac{s_{\text{px}} \cdot r_{\text{target}}}{4} \right\rceil$$

*Examples*:
- Body `16px` at target `1.50` -> `16 * 1.50 = 24px` (exact `4px` and `8px` multiple -> `line-height: 1.5`).
- Subheading `20px` at target `1.30` -> `20 * 1.30 = 26px` -> snaps to `28px` (`line-height: 1.4`).
- Display `48px` at target `1.10` -> `48 * 1.10 = 52.8px` -> snaps to `56px` (`line-height: 1.1667`).

---

## 5. Modular Type Scales (Tim Brown)

Tim Brown's modular scale generates every type step from a single root base ($s_0$, typically `16px` / `1rem`) and a geometric ratio ($r$):

$$s_n = s_0 \cdot r^n$$

### 5.1 All 8 Canonical Modular Scale Ratios

| Ratio ($r$) | Musical / Mathematical Name | Scale Character | Optimal Product Domain |
| :--- | :--- | :--- | :--- |
| **`1.067`** | Minor Second (`15:16`) | Ultra-compact | High-density enterprise trading terminals, data-heavy admin tables. |
| **`1.125`** | Major Second (`8:9`) | Compact, crisp | Mobile viewports, dense SaaS dashboards, developer IDEs. |
| **`1.200`** | Minor Third (`5:6`) | Balanced, pragmatic | General-purpose SaaS web apps, documentation portals, mobile-first systems. |
| **`1.250`** | Major Third (`4:5`) | Clear editorial rhythm | Desktop SaaS, B2B marketing + app hybrid design systems (most versatile default). |
| **`1.333`** | Perfect Fourth (`3:4`) | Expressive, assertive | Content-led marketing sites, blogs, editorial publications. |
| **`1.414`** | Augmented Fourth ($\sqrt{2}$) | Architectural, bold | Portfolio showcases, architectural/editorial layouts (matches ISO paper ratio). |
| **`1.500`** | Perfect Fifth (`2:3`) | Dramatic contrast | High-impact brand launches, luxury/fashion lookbooks (desktop only). |
| **`1.618`** | Golden Ratio ($\phi$) | Extreme monumental | Experimental editorial spreads and oversized hero posters (never for mobile). |

### 5.2 Responsive Viewport Ratio Pairing
A `1.333` or `1.414` scale that looks authoritative on a `1440px` desktop overflows and breaks words on a `375px` mobile screen (`s_5 = 16 * 1.333^5 = 67.3px`). Pair a **tighter mobile ratio** with a **wider desktop ratio**:
- **SaaS Application**: Mobile `1.125` (`375px`) -> Desktop `1.250` (`1280px`).
- **Editorial / Marketing**: Mobile `1.200` (`375px`) -> Desktop `1.333` (`1440px`).

---

## 6. Fluid Typography with CSS `clamp()` — Exact Linear Algebra & WCAG Zoom Proof

Fluid typography interpolates smoothly between a minimum font size $y_{\min}$ at minimum viewport width $x_{\min}$ and a maximum font size $y_{\max}$ at maximum viewport width $x_{\max}$ (all expressed in `rem`, where `1rem = 16px`).

### 6.1 Exact Linear Interpolation Equations

1. **Viewport Slope ($v$, in `vw`)**:
   $$v = 100 \cdot \frac{y_{\max} - y_{\min}}{x_{\max} - x_{\min}}$$
2. **Y-Intercept ($r$, in `rem`)**:
   $$r = y_{\min} - \frac{v \cdot x_{\min}}{100}$$
3. **Final CSS Declaration**:
   ```css
   font-size: clamp(y_min rem, r rem + v vw, y_max rem);
   ```

### 6.2 Worked Numerical Example (Hero `<h1>`)
- Target: $y_{\min} = 2.0\text{rem}$ (`32px`) at $x_{\min} = 23.4375\text{rem}$ (`375px`); $y_{\max} = 3.5\text{rem}$ (`56px`) at $x_{\max} = 80.0\text{rem}$ (`1280px`).
- Slope: $v = 100 \cdot \frac{3.5 - 2.0}{80.0 - 23.4375} = 100 \cdot \frac{1.5}{56.5625} = 2.6519\text{vw}$.
- Intercept: $r = 2.0 - \frac{2.6519 \cdot 23.4375}{100} = 2.0 - 0.6215 = 1.3785\text{rem}$.
- Output: `font-size: clamp(2rem, 1.3785rem + 2.6519vw, 3.5rem);`

### 6.3 WCAG 2.2 SC 1.4.4 (200% Browser Zoom) Safety Proof
Pure `vw` units (`font-size: 4vw;`) **fail WCAG 1.4.4** because zooming a page to `200%` halves the CSS viewport width without scaling `vw` relative to `rem`, preventing text from reaching `200%` of its initial size.
To guarantee 200% zoom compliance across all viewports (Adrian Beesley / Maxwell Barvian mathematical bound):
1. **Always include a positive `rem` intercept** (or verify at `200%` zoom that the scaled `rem` term plus half-width `vw` still yields `>= 2 * computed_at_100%` or hits `y_max >= 2 * y_min` only within safe bounds).
2. **Maximum Ratio Guardrail**: Keep $y_{\max} \le 2.5 \cdot y_{\min}$ (check: in our example $3.5 / 2.0 = 1.75 \le 2.5$ — **PASS**).
3. **Always run `scripts/generate_type_scale.py`** to compute and verify every `clamp()` expression automatically.

---

## 7. Variable Fonts & OpenType Feature Engineering

### 7.1 Five Standard Variable Font Axes
1. **`wght` (Weight, `100–900`)**: Continuous weight tuning (e.g., `450` optical body weight on dark mode to offset halation).
2. **`opsz` (Optical Size, `8–144`)**: Automatically thickens thin strokes and widens spacing at `12px` while sharpening elegance at `64px` (`font-optical-sizing: auto;`).
3. **`wdth` (Width, `75–125`)**: Condenses table headers or mobile navigation labels without dropping font size.
4. **`slnt` (Slant, `-15..0`)**: Continuous oblique angle for subtle emphasis.
5. **`GRAD` (Grade, `-50..150`)**: **Zero-Layout-Shift Boldness** — increases stroke thickness WITHOUT changing glyph advance width. Ideal for hover/active tab bolding (eliminating jittery nav-item reflow) and dark-mode contrast compensation (`GRAD: -25` on dark surfaces).

### 7.2 Essential OpenType CSS Features

```css
/* Data tables, KPIs, prices, countdowns, and aligned timestamps */
.numeric-tabular {
  font-variant-numeric: tabular-nums lining-nums;
}

/* Editorial prose with integrated lowercase-height numbers */
.editorial-prose {
  font-variant-numeric: proportional-nums oldstyle-nums;
  font-kerning: normal;
  text-wrap: pretty;
  max-width: 65ch;
}

/* Code, API keys, license IDs, and homoglyph-sensitive inputs */
.code-identifier {
  font-variant-numeric: tabular-nums slashed-zero;
  font-feature-settings: "zero" 1, "cv05" 1; /* Slashed zero + tailed lowercase l (Inter) */
}

/* Standard ligatures + contextual alternates for clean editorial display */
.display-heading {
  font-variant-ligatures: common-ligatures contextual;
  font-optical-sizing: auto;
  text-wrap: balance;
}

/* Zero-layout-shift hover emphasis using Variable Font Grade axis */
.nav-tab {
  font-variation-settings: "wght" 500, "GRAD" 0;
  transition: font-variation-settings 120ms ease-out;
}
.nav-tab[aria-current="page"],
.nav-tab:hover {
  font-variation-settings: "wght" 500, "GRAD" 80; /* Bolder appearance, 0px width shift */
}
```

---

## 8. Integration with `scripts/generate_type_scale.py`

Never hand-compute `rem`, `px`, `line-height`, or `clamp()` values in production specifications. Invoke the deterministic generator as a mandatory verification step:

```bash
python -B skills/visual-foundations-semiotics/scripts/generate_type_scale.py \
  --base 16 --ratio 1.25 --mobile-ratio 1.125 --steps-up 6 --steps-down 2 --format json
```

Map the emitted JSON directly into Layer 3 W3C DTCG typography composite tokens (`fontFamily`, `fontSize`, `fontWeight`, `letterSpacing`, `lineHeight`) in `../design-tokens-architecture/SKILL.md`.

---

## 9. Anti-Patterns & Failure Modes

| Failure Mode | Symptom | Root Cause | Remediation |
| :--- | :--- | :--- | :--- |
| **Pure-`vw` Zoom Lockout** | Text fails to enlarge when user zooms browser to `200%` (WCAG 1.4.4 violation). | Using `font-size: 3.5vw;` without a `rem` intercept inside `clamp()`. | Always generate `clamp(minRem, interceptRem + slopeVw, maxRem)` via `scripts/generate_type_scale.py` and keep $y_{\max} \le 2.5 \cdot y_{\min}$. |
| **Wall-of-Text Over-Measure** | Readers lose their place on line return sweeps on `1440px+` monitors. | Body paragraphs spanning `100%` of a wide container (`110ch–160ch`). | Constrain prose blocks with `max-width: 65ch;`. |
| **Jittery Numerical Columns** | Live counters, prices, and table columns shift horizontally every tick. | Using default proportional numerals (`pnum`) instead of tabular figures. | Apply `font-variant-numeric: tabular-nums lining-nums;` on all metrics, timers, and numeric table cells. |
| **Nav Reflow on Hover/Active** | Adjacent navigation tabs jump sideways by `2px–4px` when selected. | Switching `font-weight: 400 -> 600` on a standard font without reserving width. | Use variable font `GRAD` axis (`font-variation-settings: "GRAD" 80`) or reserve bold width via hidden pseudo-element. |
| **Didone Body Disintegration** | Thin strokes vanish or shimmer on `1x` displays and mobile screens. | Applying high-contrast Didone/Display serifs below `24px`. | Restrict Didone/Display faces strictly to `>= 32px` headings; pair with Humanist Sans or Transitional Serif for body. |
| **Dark-Mode Halation Bloom** | White text on dark backgrounds appears overly thick and blurry. | Light emission blooming into dark pixels makes `wght: 400` look like `500`. | Reduce font grade (`GRAD: -25`) or drop weight slightly (`350–380`) and increase tracking by `+0.01em` in dark mode. |
| **Uncompensated Uppercase Crowding** | `11px` ALL-CAPS labels look cramped and illegible. | Leaving `letter-spacing: 0` on uppercase strings. | Apply `letter-spacing: 0.06em` to `0.08em` on all uppercase eyebrows, table headers, and badges. |
