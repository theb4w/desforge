---
name: brand-assets-visual-systems
description: Layer 4 Brand Assets & Visual Systems specialist for desforge. Engineers geometrically constructed logo lockup systems with optical corrections, clear-space formulas, minimum sizes, adaptive SVG favicons, and PWA maskable icons; 16/20/24px optical icon grids with equal-mass keylines, pixel snapping, RTL mirroring, SVGO optimization, and accessible SVG delivery; token-driven vector illustration and WCAG-compliant colorblind-safe DataViz (Okabe-Ito, Paul Tol, Viridis); photography art direction with scrim contrast math, responsive picture/srcset, and CLS-zero framing; and earcon Web Audio API soundscapes paired with synchronized cross-platform haptic grammar. Invoke when building or auditing logos, favicons, icon systems, SVG pipelines, illustrations, charts, photography guidelines, or multimodal audio/haptic feedback.
license: MIT
metadata:
  layer: "Layer 4: Brand Assets & Visual Systems"
  disciplines: "Logo Systems, Iconography & SVG Engineering, Illustration, Photography, Sound & Haptic Systems"
  version: "1.0.0"
---

# Brand Assets & Visual Systems (`brand-assets-visual-systems`)

## 1. Role & Scope

`brand-assets-visual-systems` owns **Layer 4: Brand Assets & Visual Systems** of the `desforge` design system architecture. It translates Layer 1 brand identity, Layer 2 visual foundations, and Layer 3 design tokens into **production-ready visual and sensory asset systems** with deterministic geometric rules, accessible markup, and verifiable engineering contracts.

It covers two core disciplines across five specialized reference manuals:
1. **Logo Systems, Iconography & SVG Engineering**:
   - Modular logo construction grids, optical corrections (overshoot, visual centroid, stroke-weight compensation), lockup matrices, clear-space formulas, minimum sizes, prohibited usages, adaptive SVG favicons, PWA maskable safe zones, and Open Graph previews.
   - Optical icon grids (`16px`, `20px`, `24px`), equal-optical-mass keylines, stroke geometry and pixel snapping, outline vs. filled state semantics, RTL mirroring rules, SVGO sanitization pipelines, and accessible SVG delivery architectures.
2. **Illustration, Photography, Sound & Haptic Systems**:
   - Spot vs. hero vector illustration rules, orthographic/isometric/2.5D consistency, CSS custom-property theming, and accessible DataViz with colorblind-safe palettes and redundant encoding.
   - Photography art direction, lighting/color harmony, text-over-photo scrim contrast math, inclusive representation, focal-point responsive framing (`<picture>`/`srcset`/AVIF/WebP), and zero-CLS delivery.
   - Psychoacoustic UI earcons (`-18` to `-12 LUFS`, `< 300ms`), Web Audio API synthesis, opt-in/reduced-motion controls, and cross-platform haptic grammar synchronized within `<= 30ms`.

---

## 2. Non-Negotiable Constraints

1. **Optical Precision Over Naive Bounding-Box Math**: Never center asymmetric marks (triangles, play icons, speech bubbles) mathematically by bounding box alone, and never place curved/pointed logo terminals flush with flat baselines without optical overshoot (`1%–3%`). Enforce equal-optical-mass keylines across every icon family.
2. **Adaptive, Token-Driven Asset Architecture**: Icons MUST inherit color via `stroke="currentColor"` or `fill="currentColor"`, adaptive SVG favicons MUST embed `@media (prefers-color-scheme: dark)` rules, and vector illustrations MUST bind semantic CSS custom properties (`var(--color-illustration-*)`) rather than duplicating light/dark asset files.
3. **Strict WCAG 2.2 Non-Text Contrast & Multimodal Parity**:
   - All functional icons, chart marks, and focus indicators MUST meet WCAG 2.2 SC 1.4.11 (`>= 3:1` contrast against adjacent surfaces).
   - Text overlaid on photography MUST meet WCAG 2.2 SC 1.4.3 (`>= 4.5:1` normal text, `>= 3:1` large text) via deterministic scrim gradients.
   - DataViz MUST never rely on color alone (WCAG 1.4.1); pair colorblind-safe palettes with shapes, dash patterns, or direct labels.
   - Audio and haptic cues MUST NEVER be the sole feedback channel and MUST honor `prefers-reduced-motion` and user mute preferences.
4. **Zero Icon Fonts & Strict SVG Security**: Icon fonts (`@font-face` PUA glyphs) are prohibited due to screen-reader corruption, FOUT/tofu failures, and monochrome rendering limits. Every SVG asset MUST pass SVGO cleanup, preserve `viewBox`, and strip `<script>`, inline event handlers (`onload`, `onclick`), `<foreignObject>`, and external `<use>` references.
5. **Mandatory Leaf-Reference Reading**: Never author brand asset specifications from memory. Read the exact reference manual(s) in Section 4 before producing any logo, icon, illustration, photography, audio, or haptic deliverable.

---

## 3. Step-by-Step Execution Workflow

Execute Layer 4 asset engineering in six deterministic stages:

### Step 1: Upstream Brand & Token Lock
Read the ratified brand personality and visual constraints from `../brand-strategy-positioning/SKILL.md`, typographic/color scales from `../visual-foundations-semiotics/SKILL.md`, and semantic CSS custom properties from `../design-tokens-architecture/SKILL.md`. Lock brand corner radii, stroke cadence, and theme modes (`light`, `dark`, `high-contrast`).

### Step 2: Logo System, Lockups & Platform Icon Matrix
Read `references/logo-systems-and-construction.md`. Define the geometric construction grid, optical corrections, complete lockup matrix (Primary, Horizontal, Stacked, Symbol, Monogram, Wordmark, Monochrome, Reversed, Responsive Size Tiers), clear-space formula (`x`-unit CSS padding tokens), digital/print minimum sizes, prohibited usages, and the full Favicon / Apple Touch / PWA Maskable (`80%` safe zone) / Open Graph (`1200×630`) manifest matrix.

### Step 3: Iconography System & SVG Engineering Pipeline
Read `references/iconography-and-svg-engineering.md` and inspect `assets/icon-construction-grid-24x24.svg`. Lock the optical grid (`16px` / `20px` / `24px`), equal-optical-mass keylines, stroke weights, linecaps/joins, pixel-snapping alignment, outline vs. filled semantics, RTL mirroring flags, SVGO configuration, security sanitization rules, and accessible React/HTML delivery wrapper.

### Step 4: Illustration & Accessible DataViz Architecture
Read `references/illustration-and-graphics-systems.md`. Specify spot (`48–160px`) vs. hero (`240–600px+`) illustration rules, perspective system, CSS token bindings for multi-theme adaptation, DataViz chart selection matrix, colorblind-safe palettes (Okabe-Ito, Paul Tol, Viridis/Cividis), redundant encoding rules, and semantic `<table>` / keyboard accessibility fallbacks.

### Step 5: Photography, Sound & Haptic Systems
Read `references/photography-direction-and-art.md` and `references/sound-and-haptic-design.md`. Define lighting/color art direction, multi-stop text-over-photo scrim CSS recipes, inclusive representation standards, responsive `<picture>`/`srcset`/AVIF/WebP pipelines with explicit `width`/`height` for `CLS = 0`, psychoacoustic earcon budgets, and cross-platform haptic feedback patterns synchronized within `<= 30ms`.

### Step 6: Asset Manifest Packaging & Downstream Handoff
Populate `assets/asset-manifest.template.json` with every ratified asset's canonical metadata (dimensions, theme modes, clear space, RTL mirroring, accessible roles, licenses, and SHA-256 integrity pattern). Hand off deliverables explicitly:
- Component icon/media slots & Storybook visual regression -> `../ui-components-engineering/SKILL.md`
- Non-text contrast, alt-text, & keyboard chart verification -> `../accessibility-wcag-audit/SKILL.md`
- LCP hero image priority, AVIF budgets & CLS verification -> `../web-performance-analytics-ab/SKILL.md`

---

## 4. Reference Routing Matrix (Mandatory Leaf Reading)

| Task / Trigger Scenario | Mandatory Reference to Read First | Core Frameworks & Outputs |
| :--- | :--- | :--- |
| Constructing a logo system, lockups, clear space, minimum sizes, favicons, PWA maskable icons, or Open Graph cards | `references/logo-systems-and-construction.md` | Optical overshoot & centroid math, 9-variant lockup matrix, `x`-unit clear-space CSS tokens, digital `px`/print `mm` minimums, adaptive dark-mode SVG favicon, W3C maskable safe-zone math, prohibited usages |
| Designing or auditing an icon set, SVG build pipeline, RTL icon mirroring, or accessible icon components | `references/iconography-and-svg-engineering.md` | `16`/`20`/`24px` optical grids, equal-mass keylines (`314–321 px²`), stroke & `0.5px` snapping specs, outline/filled semantics, RTL mirroring table, SVGO config, XSS sanitization, WCAG 2.2 SC 1.4.11 & hit targets |
| Building brand illustrations, empty-state art, or accessible data visualization systems | `references/illustration-and-graphics-systems.md` | Spot vs. hero geometry, orthographic/isometric/2.5D rules, CSS token-driven multi-theme SVG, Tufte/Munzner/Few chart matrix, Okabe-Ito/Paul Tol/Viridis palettes, redundant encoding & screen-reader tables |
| Defining photography art direction, text-over-photo scrims, responsive image pipelines, or inclusive media guidelines | `references/photography-direction-and-art.md` | Lighting/Kelvin/lens matrix, dark-mode brightness dampening, multi-stop ease-out CSS scrims (`>= 4.5:1`), intersectional representation, aspect ratios, focal points, `<picture>`/AVIF/WebP & `CLS = 0` |
| Engineering UI sound effects (earcons), Web Audio API feedback, or cross-platform haptic patterns | `references/sound-and-haptic-design.md` | Psychoacoustic loudness (`-18` to `-12 LUFS`), `< 300ms` earcon envelopes, Web Audio synthesis, `<= 30ms` visual-haptic sync, iOS/Android/Web haptic grammar, cooldown throttling & reduced-motion opt-out |

---

## 5. Developer & Engineering Deliverables Catalog

Every completed Layer 4 engagement MUST produce or update the matching production assets in `assets/`:

| Deliverable Asset | File Path | Purpose & Engineering Consumer |
| :--- | :--- | :--- |
| **24×24 Optical Icon Construction Grid** | `assets/icon-construction-grid-24x24.svg` | Standalone, semantically layered SVG template (`viewBox="0 0 24 24"`) encoding the 1px pixel grid, 2px trim / 20×20 live area, center axes, 45° diagonals, and equal-optical-mass keylines (circle, square, vertical/horizontal rectangles). |
| **Brand Asset Manifest Template** | `assets/asset-manifest.template.json` | Machine-readable JSON schema tracking logos, icons, illustrations, photography, sound, and haptic assets with dimensions, aspect ratios, theme modes, clear-space units, RTL mirroring flags, ARIA roles, licenses, and SHA-256 integrity patterns. |

---

## 6. Verification Checklist

Before declaring any Layer 4 deliverable complete, verify every item:

- [ ] **Logo Optical & Responsive Integrity**: Optical overshoot, visual centroid, clear-space `x`-unit CSS tokens, digital/print minimum sizes, and all 4 responsive detail tiers are explicitly specified.
- [ ] **Platform Manifest Coverage**: `favicon.ico`, dark-mode adaptive SVG favicon, `apple-touch-icon.png` (`180×180`), PWA `192×192` & `512×512` (`any` + `maskable` 80% safe zone), and Open Graph (`1200×630`) assets are declared.
- [ ] **Icon Grid & Keyline Parity**: Every icon conforms to its target grid (`16`/`20`/`24px`), equal-mass keyline envelope, consistent stroke/cap/join rules, and explicit `rtlMirror` boolean flag.
- [ ] **SVG Hygiene & Security**: All SVGs preserve `viewBox`, use `currentColor` or semantic CSS tokens, contain zero `<script>`/`on*`/`<foreignObject>` nodes, and never rely on icon fonts.
- [ ] **Accessible Contrast & Redundancy**: Functional icons and chart marks meet `>= 3:1` (SC 1.4.11); text over photography meets `>= 4.5:1` via scrims; DataViz pairs colorblind-safe palettes with non-color cues.
- [ ] **Sensory & Performance Discipline**: Images declare `width`/`height`/`aspect-ratio` for `CLS = 0` with AVIF/WebP fallbacks; audio/haptic cues honor mute + `prefers-reduced-motion` and synchronize within `<= 30ms`.
- [ ] **Schema & Syntax Validity**: `assets/icon-construction-grid-24x24.svg` parses as valid XML/SVG and `assets/asset-manifest.template.json` parses as valid JSON with zero placeholder strings.

---

## 7. Definition of Done

A `brand-assets-visual-systems` task is **Done** only when:
1. All applicable `references/*.md` manuals were read before making geometric, chromatic, media, or sensory decisions.
2. Concrete, zero-placeholder specifications and valid SVG/JSON artifacts (`assets/icon-construction-grid-24x24.svg`, `assets/asset-manifest.template.json`, SVGO configs, HTML manifests, or token bindings) are delivered and verified.
3. Explicit downstream handoff contracts are stated for `../ui-components-engineering/SKILL.md`, `../accessibility-wcag-audit/SKILL.md`, and `../web-performance-analytics-ab/SKILL.md`.
