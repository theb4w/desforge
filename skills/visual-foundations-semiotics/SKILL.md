---
name: visual-foundations-semiotics
description: Layer 2 Visual Foundations specialist for desforge. Translates brand strategy into deterministic visual architecture covering visual language primitives (Wong, Dondis, Bauhaus, Swiss Style), visual semiotics (Peirce, Saussure, Barthes), all 12 Gestalt perception laws, editorial typography and modular/fluid clamp() type scales (Bringhurst, Lupton, Ruder, Tim Brown), perceptual color systems in OKLCH with WCAG 2.2 and APCA contrast plus CVD simulation, responsive grid systems and eye-tracking patterns, and physical elevation, borders, opacity, and depth surfaces. Enforces mandatory Python verification gates via generate_type_scale.py and check_color_contrast.py. Invoke when designing visual systems, auditing visual hierarchy, building typography scales, defining OKLCH palettes, checking color contrast, architecting layout grids, or engineering surface elevation.
license: MIT
metadata:
  layer: "Layer 2: Visual Foundations"
  disciplines: "Visual Language, Semiotics & Gestalt Principles, Editorial Typography & Modular Scale, Color Theory, OKLCH & Functional Contrast, Grids, Proportion, Elevation & Depth"
  version: "1.0.0"
---

# Visual Foundations, Semiotics & Perceptual Systems (`visual-foundations-semiotics`)

## 1. Role & Scope

`visual-foundations-semiotics` owns **Layer 2: Visual Foundations** of the `desforge` design system architecture. It converts Layer 1 strategic constraints (brand personality, design principles, voice, and behavioral intent) into **mathematically verifiable visual architecture** that governs Layer 3 design tokens, Layer 4 brand assets, and Layer 6 UI component engineering.

It encompasses four rigorous visual engineering disciplines across six reference manuals and two deterministic Python verification scripts:
1. **Visual Language, Semiotics & Gestalt Perception**: Bauhaus and Swiss Style visual primitives, compositional balance, visual weight, Peircean/Saussurean/Barthesian semiotics, and all 12 Gestalt perceptual grouping laws with cue-strength precedence.
2. **Editorial Typography & Modular Scale**: Type anatomy, Vox-ATypI classification, microtypography and macrotypography, optimal measure (`45–75ch`), 4px/8px baseline rhythm, Tim Brown modular scales, WCAG-zoom-safe fluid `clamp()` algebra, variable fonts, and OpenType features.
3. **Color Theory, OKLCH & Functional Contrast**: Perceptually uniform OKLCH palette engineering, semantic surface/ink roles, WCAG 2.2 relative luminance ratios, APCA lightness contrast (`Lc`), dark-mode luminance inversion, and color vision deficiency (CVD) safety.
4. **Grids, Proportion, Elevation & Depth**: Responsive 12-column, modular, hierarchical, and asymmetric grids, 4px/8px spatial progression, negative space ratios, empirical eye-tracking scan patterns, multi-layer shadows, border contrast, surface elevation, and translucency/glassmorphism legibility bounds.

---

## 2. Non-Negotiable Constraints

1. **Anti-Prior Originality & Creative Lineage Gate**: Never author visual foundations from default LLM training priors (default Inter-only sans stacks, unmotivated indigo/purple/violet gradients, decorative glassmorphism, gratuitous dark-mode neon glows, or generic bento/3-column-icon layouts). Before selecting OKLCH hues, neutral undertones, font pairings, modular ratios, grids, or elevation models for any brand or landing page, you MUST ingest the locked Creative Thesis, Category Ban List, Cross-Domain Reference Deconstruction, and Concept-to-Token Lineage from `../creative-direction-anti-slop/SKILL.md` and verify zero AI design slop via `../creative-direction-anti-slop/scripts/audit_design_slop.py`.
2. **Deterministic Verification Before Delivery**: Never eyeball type scales, fluid `clamp()` expressions, or color contrast ratios. Every typography scale deliverable MUST be generated or verified with `scripts/generate_type_scale.py`, and every color pair or palette MUST be verified with `scripts/check_color_contrast.py` before declaring the task complete.
3. **Perceptual Color & Dual Contrast Gate**: Author palettes in perceptually uniform **OKLCH** (`oklch(L C H)`) and verify every foreground/background pair against both **WCAG 2.2 AA/AAA** (`>= 4.5:1` body text, `>= 3.0:1` large text and non-text UI components) and **APCA** (`Lc >= 60` body text, `Lc >= 75` small body, `Lc >= 45` large headlines). Never rely on hue alone to communicate state.
4. **Zoom-Safe Fluid Typography**: Every fluid `clamp()` font-size formula MUST combine a `rem` intercept with a `vw` slope and satisfy WCAG 2.2 SC 1.4.4 (200% browser zoom compatibility). Pure `vw` font sizes are prohibited.
5. **Gestalt Precedence & Semiotic Clarity**: Resolve grouping conflicts using empirical cue strength (**Uniform Connectedness > Common Region > Proximity > Similarity**) and enforce outer spacing `>= 2x` inner spacing. Never ship unlabeled abstract symbols for critical navigation or destructive actions.
6. **Mandatory Leaf-Reference Reading**: Never design or audit from memory. Read the matching reference manual(s) in Section 4 before producing any visual foundation specification, CSS token set, or critique.

---

## 3. Step-by-Step Execution Workflow

Execute Layer 2 visual foundation engagements in six deterministic stages:

### Step 1: Ingest Locked Creative Direction & Layer 1 Constraints
Before selecting a single OKLCH hue, typeface pairing, modular scale ratio, grid, or elevation curve, ingest:
- The locked **Creative Thesis**, **Category Ban List**, **Cross-Domain Reference Deconstruction**, and **Concept-to-Token Lineage** from `../creative-direction-anti-slop/SKILL.md` (confirming `audit_design_slop.py --check-lineage` passed for greenfield and redesign engagements).
- The upstream **Brand-to-System Constraint Contract** from `../brand-strategy-positioning/SKILL.md` (personality weights, archetype bounds, density posture, chromatic ceiling) and content structure from `../content-ux-writing-copy/SKILL.md` (headline lengths, data density, tone).
Lock target viewports, light/dark modes, and primary reading contexts, verifying zero prohibited LLM visual defaults enter the palette, type stack, or layout grammar.

### Step 2: Establish Visual Language & Gestalt Grammar
Read `references/visual-language-fundamentals.md` and `references/visual-semiotics-gestalt.md`. Define the compositional balance model (symmetrical, asymmetrical, radial, or crystallographic), visual weight budget, Peircean sign rules (icon vs. index vs. symbol + mandatory text anchorage), and Gestalt spacing ratio (`outer >= 2x inner`).

### Step 3: Engineer Editorial Typography & Modular Scale
Read `references/editorial-typography-modular-scale.md`. Select UI and editorial typefaces verified for x-height (`0.50–0.55`), open apertures, and unambiguous homoglyphs (`I/l/1`, `O/0`). Choose mobile and desktop modular ratios, compute 4px-snapped line-heights, specify OpenType and variable font axes, and run `scripts/generate_type_scale.py` to produce verified `rem`/`px` steps and fluid `clamp()` tokens.

### Step 4: Engineer Perceptual Color System & Contrast Matrix
Read `references/color-theory-functional-contrast.md`. Construct OKLCH neutral, brand, and semantic ramps (`success`, `warning`, `danger`, `info`) with controlled chroma roll-off at luminance extremes. Map light, dark, and high-contrast themes, simulate all four CVD profiles, and run `scripts/check_color_contrast.py` across every foreground/background combination.

### Step 5: Architect Grids, Spatial Rhythm & Depth Surfaces
Read `references/grids-proportion-negative-space.md` and `references/elevation-borders-opacity-depth.md`. Specify breakpoints, column/gutter/margin geometry, 4px/8px spatial progression, negative space targets, eye-tracking focal hierarchy, z-index elevation layers, tinted multi-layer shadows, border luminance deltas, and backdrop-filter legibility limits.

### Step 6: Package Machine-Readable Layer 3 Handoff
Export verified typography, color, spacing, grid, radius, border, and elevation primitives so `../design-tokens-architecture/SKILL.md` can formalize them into W3C DTCG JSON files (`$value`, `$type`, `$description`) without re-deriving math.

---

## 4. Reference Routing Matrix (Mandatory Leaf Reading)

| Task / Trigger Scenario | Mandatory Reference to Read First | Core Frameworks & Outputs |
| :--- | :--- | :--- |
| Visual composition critique, focal hierarchy, balance, visual weight, rhythm, texture, or Bauhaus/Swiss layout craft | `references/visual-language-fundamentals.md` | Wong primitives and 6 form classes, Dondis visual syntax, Bauhaus/Swiss contrast, 4 balance modes, visual weight model, CSS layout tokens |
| Icon semantics, status indicators, grouping ambiguity, card/form spacing, modal separation, or visual hierarchy audits | `references/visual-semiotics-gestalt.md` | Peirce Icon/Index/Symbol, Saussure Signifier/Signified and diachronic drift, Barthes Denotation/Connotation/Anchorage/Relay, all 12 Gestalt laws, cue-strength hierarchy |
| Font selection, type scale design, fluid `clamp()` math, vertical rhythm, baseline grids, variable fonts, or OpenType numerals | `references/editorial-typography-modular-scale.md` | 16-part type anatomy, 11 Vox-ATypI classes, micro/macrotypography, `45–75ch` measure, 8 modular ratios, `clamp()` linear algebra, WCAG 1.4.4 zoom proof, `GRAD`/`opsz` axes |
| Brand/semantic palette generation, OKLCH ramps, dark mode surfaces, WCAG 2.2/APCA contrast checks, or color-blindness safety | `references/color-theory-functional-contrast.md` | OKLCH perceptual math, 60-30-10 budget, semantic token pairing, WCAG 2.2 relative luminance, APCA `Lc` lookup thresholds, Protanopia/Deuteranopia/Tritanopia/Achromatopsia |
| Page grid architecture, responsive breakpoints, 4px/8px spacing systems, negative space, or above-the-fold scan paths | `references/grids-proportion-negative-space.md` | Manuscript/Column/Modular/Hierarchical grids, 8px spatial scale, macro/micro negative space, Golden Ratio and aspect ratios, F/Z/Layer-Cake/Spotted/Lawnmower eye-tracking |
| Surface layering, shadow engineering, border contrast, focus rings, glassmorphism, or dark-mode elevation hierarchy | `references/elevation-borders-opacity-depth.md` | 5-tier elevation scale, dual-layer ambient+key shadows, dark-mode surface lightness stepping, border contrast rules, opacity/scrim/blur legibility thresholds |

---

## 5. Deterministic Verification Scripts (Mandatory Release Gates)

Both scripts use Python 3.9+ standard library only (zero third-party dependencies). Always invoke with `python -B` to avoid writing `__pycache__` artifacts into the repository.

### 5.1 Modular & Fluid Typography Generator — `scripts/generate_type_scale.py`

Generates deterministic modular type scales (`rem`/`px`), 4px-snapped line-heights, inverse letter-spacing adjustments, and WCAG-zoom-safe CSS `clamp()` expressions.

```bash
# Emit structured JSON scale with fluid clamp() tokens
python -B skills/visual-foundations-semiotics/scripts/generate_type_scale.py \
  --base 16 --ratio 1.25 --mobile-ratio 1.125 --steps-up 6 --steps-down 2 --format json

# Emit CSS custom properties directly
python -B skills/visual-foundations-semiotics/scripts/generate_type_scale.py \
  --base 16 --ratio 1.25 --format css
```

**Release Gate**: Zero hand-calculated `clamp()` slopes or unverified `rem` steps. Output MUST pass WCAG 1.4.4 200% zoom validation with zero warnings.

### 5.2 WCAG 2.2 & APCA Contrast Auditor — `scripts/check_color_contrast.py`

Computes exact WCAG 2.2 relative luminance contrast ratios (`1:1` to `21:1`) and APCA W3 lightness contrast (`Lc`) for single pairs or batch JSON palettes.

```bash
# Verify script math self-test
python -B skills/visual-foundations-semiotics/scripts/check_color_contrast.py --self-test

# Audit a specific foreground/background pair as JSON
python -B skills/visual-foundations-semiotics/scripts/check_color_contrast.py \
  --fg "#111827" --bg "#FFFFFF" --json
```

**Release Gate**: Every primary text pair MUST achieve WCAG `>= 4.5:1` AND APCA `|Lc| >= 60`; every large headline and non-text UI boundary MUST achieve WCAG `>= 3.0:1` AND APCA `|Lc| >= 45`.

---

## 6. Cross-Layer Engineering Handoff Contract

- **Upstream Inputs**:
  - `../creative-direction-anti-slop/SKILL.md`: Locked Creative Thesis, Category Ban List, Cross-Domain Reference Deconstruction, and Concept-to-Token Lineage.
  - `../brand-strategy-positioning/SKILL.md`: Personality weights, brand architecture scope, falsifiable design principles.
  - `../content-ux-writing-copy/SKILL.md`: Content density, heading/microcopy lengths, numerical/table copy requirements.
  - `../behavioral-psychology-cro/SKILL.md`: Pre-attentive focal targets, cognitive load ceilings, visual hierarchy priorities.
- **Downstream Outputs**:
  - `../design-tokens-architecture/SKILL.md`: Verified OKLCH color primitives, semantic contrast-checked pairs, modular/fluid typography tokens, 4px/8px spacing, radii, borders, and elevation layers ready for W3C DTCG JSON formalization.
  - `../brand-assets-visual-systems/SKILL.md`: Stroke weights, optical grid geometry, color usage rules, and art direction constraints for logos, icons, and illustrations.
  - `../ui-components-engineering/SKILL.md`: Component anatomy spacing (`outer >= 2x inner`), typographic roles, interactive state contrast, and elevation z-layers.
  - `../accessibility-wcag-audit/SKILL.md`: Machine-verified WCAG 2.2 / APCA contrast audit outputs, CVD resilience verification, and zoom-safe typography proofs.

---

## 7. Verification Checklist

Before declaring any Layer 2 visual foundation deliverable complete, verify every item:

- [ ] **Anti-Prior Originality & Lineage Gate**: Every OKLCH hue, neutral undertone, font pairing, modular ratio, grid posture, and elevation rule traces explicitly to the locked Creative Thesis and Concept-to-Token Lineage from `../creative-direction-anti-slop/SKILL.md`, with zero unmotivated LLM visual defaults (no generic Inter + Indigo + Bento slop).
- [ ] **Visual Language & Hierarchy**: Focal hierarchy is unambiguous (primary, secondary, tertiary weight levels), balance mode is declared, and zero unintended edge tangents or visual weight traps exist.
- [ ] **Semiotic & Gestalt Integrity**: All icons/symbols lacking universal recognition carry explicit text anchorage; all 12 Gestalt laws are respected; outer group spacing is `>= 2x` inner item spacing; cue conflicts follow `Uniform Connectedness > Common Region > Proximity > Similarity`.
- [ ] **Typography Verification Gate**: `scripts/generate_type_scale.py` executed cleanly; body measure constrained to `45–75ch`; line-heights snapped to 4px grid; all `clamp()` rules use `rem + vw` and pass 200% zoom safety; tabular numerals enabled for data/metrics.
- [ ] **Color & Contrast Verification Gate**: `scripts/check_color_contrast.py` executed cleanly across all light and dark theme pairs; zero WCAG AA or APCA threshold failures; state cues remain distinguishable under Protanopia, Deuteranopia, Tritanopia, and Achromatopsia.
- [ ] **Grid & Spatial Discipline**: Breakpoints, column counts, gutters, margins, and 4px/8px spacing scale are explicitly defined and aligned with target eye-tracking scan patterns.
- [ ] **Elevation & Surface Clarity**: Multi-layer shadows, dark-mode surface lightness stepping, border contrast (`>= 3:1` for interactive inputs/controls), and scrim/blur fallbacks are specified with zero legibility loss.

---

## 8. Definition of Done

A `visual-foundations-semiotics` task is **Done** only when:
1. Upstream Creative Thesis, Category Ban List, and Concept-to-Token Lineage from `../creative-direction-anti-slop/SKILL.md` were ingested and honored with zero unmotivated LLM defaults.
2. All applicable `references/*.md` manuals for the requested disciplines were read prior to authoring visual decisions.
3. Both deterministic verification scripts (`scripts/generate_type_scale.py` and `scripts/check_color_contrast.py`) were executed where typography or color decisions were authored or audited, with zero failing contrast or zoom gates.
4. All visual decisions are delivered as concrete CSS custom properties, mathematical formulas, or W3C-DTCG-ready specifications with explicit handoff to `../design-tokens-architecture/SKILL.md` and `../brand-assets-visual-systems/SKILL.md`.
