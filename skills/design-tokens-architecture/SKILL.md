---
name: design-tokens-architecture
description: Layer 3 Design Tokens specialist for desforge. Architects vendor-neutral W3C DTCG design token systems (all 13 primitive and composite types, alias resolution, reverse-domain $extensions), strict 3-Tier DAG taxonomies (Primitives, Semantic, Component), multi-theme and adaptive modes (perceptual dark mode, WCAG High Contrast, Windows Forced Colors, multi-brand white-labeling, density modes with 24px/44px target floors), and automated Design-to-Code pipelines (Figma Variables, Style Dictionary v4 usesDtcg, CSS Custom Properties, Tailwind CSS v4 @theme, SCSS, TypeScript, iOS SwiftUI, Android Jetpack Compose). Invoke when authoring, migrating, auditing, or compiling design tokens, theme architectures, or multi-platform token pipelines.
license: MIT
metadata:
  layer: "Layer 3: Design Tokens"
  disciplines: "W3C DTCG Token Architecture & Multi-Theme Pipelines"
  version: "1.0.0"
---

# Design Tokens Architecture (`design-tokens-architecture`)

## 1. Role & Scope

`design-tokens-architecture` owns **Layer 3: Design Tokens** of the `desforge` design system architecture. It transforms Layer 2 visual foundations (OKLCH color scales, modular typography, spacing grids, elevation, and motion curves) into **machine-readable, multi-platform, theme-aware W3C DTCG token contracts** verified by deterministic Python validation.

It covers four core engineering pillars:
1. **W3C DTCG Format Specification**: Complete schema compliance for all 7 primitive and 6 composite token types, group `$type` inheritance, forbidden key characters, reverse-domain `$extensions`, and acyclic `{alias.path}` graphs.
2. **Three-Tier Token Taxonomy & Naming**: Strict Directed Acyclic Graph (DAG) separation across **Tier 1 Primitives** (options), **Tier 2 Semantic** (decisions & theme boundary), and **Tier 3 Component** (narrow UI kit contracts) using lowercase kebab-case semantic naming.
3. **Multi-Theme & Adaptive Mode Engineering**: Perceptual Dark Mode (halation control, OKLCH chroma attenuation, tonal surface elevation), High Contrast & Windows Forced Colors (`prefers-contrast: more`, `forced-colors: active`), multi-brand white-labeling, density modes (`compact`/`comfortable`/`spacious`), and zero-FOUC CSS/JS bootstrapping.
4. **Design-to-Code Pipelines**: Git-as-source-of-truth governance with Figma Variables / Tokens Studio, **Style Dictionary v4 (`usesDtcg: true`)** compilation to CSS Custom Properties, Tailwind CSS v4 `@theme`, SCSS, TypeScript, iOS SwiftUI, and Android Jetpack Compose, plus CI/CD SemVer release gates.

---

## 2. Non-Negotiable Constraints

1. **Mandatory Deterministic Validation Gate**: Every token creation, edit, or migration MUST pass `python -B skills/design-tokens-architecture/scripts/validate_dtcg_tokens.py <target> --check-tiers --strict-naming` with exit code `0` and `0` errors before completion. Never ship unvalidated token JSON.
2. **Strict 3-Tier DAG Integrity**:
   - Tier 1 (`primitives.tokens.json`) holds raw context-free values and NEVER references Tier 2 or Tier 3.
   - Tier 2 (`semantic.tokens.json`) holds intent-based decisions aliasing Tier 1 primitives and defines ALL theme/mode switches. Zero raw color hex literals in Tier 2.
   - Tier 3 (`component.tokens.json`) aliases **ONLY Tier 2 semantic tokens**. Never skip tiers (Tier 3 -> Tier 1) and never couple sibling components (for example, `dialog` aliasing `card`).
3. **Zero Legacy DTCG Violations**: Use `$value`, `$type`, `$description`, `$extensions`, and `$deprecated` exclusively (never legacy `value`/`type`). Never place `$`, `{`, `}`, or `.` inside token or group keys.
4. **Accessibility & Polarity Safety**: Dark mode MUST use tonal surface elevation and attenuated OKLCH chroma—never `filter: invert()` and never pure `#000000`/`#FFFFFF` halation pairs. Forced Colors Mode MUST preserve visible borders (`1px solid transparent`) and outlines. Compact density modes MUST enforce WCAG 2.2 `24x24px` (and `44x44px` coarse-pointer touch) minimum interactive target floors.
5. **Mandatory Leaf-Reference Reading**: Read the exact reference manual(s) in Section 4 before authoring token schemas, theme layers, or Style Dictionary v4 configs.

---

## 3. Step-by-Step Execution Workflow

Execute Layer 3 token architecture tasks in six deterministic stages:

### Step 1: Audit Layer 2 Inputs & Scope Requirements
Collect upstream visual foundations (OKLCH color scales, type scale, 4pt/8pt spacing, radii, shadows, motion curves) and confirm required modes (`light`, `dark`, `high-contrast`, multi-brand tenants, density modes) and target build platforms (Web CSS, Tailwind v4, SCSS, TypeScript, iOS, Android).

### Step 2: Author Tier 1 Primitives (`primitives.tokens.json`)
Read `references/w3c-dtcg-specification.md`. Encode raw palette options using official W3C DTCG types (`color`, `dimension`, `fontFamily`, `fontWeight`, `duration`, `cubicBezier`, `number`, `shadow`). Attach exact OKLCH strings inside `$extensions["com.desforge.color"]`. Follow `assets/primitives.tokens.json`.

### Step 3: Author Tier 2 Semantic Tokens & Modes (`semantic.tokens.json`)
Read `references/three-tier-token-taxonomy.md` and `references/multi-theme-and-modes.md`. Map functional UI roles (`surface`, `text`, `border`, `action`, `feedback`, `typography`, `layout`, `shape`, `elevation`, `interaction`) strictly to Tier 1 aliases. Encode dark-mode overrides inside `$extensions["com.desforge.modes"]` following perceptual dark-mode rules. Follow `assets/semantic.tokens.json`.

### Step 4: Scope Tier 3 Component Contracts (`component.tokens.json`)
Apply the Tier 3 governance gate from `references/three-tier-token-taxonomy.md` to prevent token explosion: create component tokens ONLY for core UI Kit primitives (`button`, `input`, `card`, `dialog`) and alias ONLY Tier 2 semantic tokens. Follow `assets/component.tokens.json`.

### Step 5: Configure Multi-Platform Compilation (`style-dictionary.config.mjs`)
Read `references/design-to-code-pipelines.md`. Configure Style Dictionary v4 with `usesDtcg: true` and `outputReferences: true` to compile CSS Custom Properties (`:root` + `[data-theme="dark"]`), Tailwind CSS v4 `@theme` (semantic tokens only), SCSS, TypeScript strict dictionaries, iOS SwiftUI, and Android Jetpack Compose. Follow `assets/style-dictionary.config.mjs`.

### Step 6: Execute Mandatory Validation & Contrast Gates
Run the deterministic validator script with tier DAG and naming enforcement:

```bash
python -B skills/design-tokens-architecture/scripts/validate_dtcg_tokens.py \
  skills/design-tokens-architecture/assets \
  --check-tiers \
  --strict-naming
```

Verify foreground/background contrast ratios for both Light and Dark resolved pairs using `skills/visual-foundations-semiotics/scripts/check_color_contrast.py` before handing off to downstream UI component engineering.

---

## 4. Reference Routing Matrix (Mandatory Leaf Reading)

| Task / Trigger Scenario | Mandatory Reference to Read First | Core Frameworks & Outputs |
| :--- | :--- | :--- |
| Authoring or migrating `.tokens.json` schemas, composite types, `$extensions`, or alias rules | `references/w3c-dtcg-specification.md` | W3C DTCG Format Module, all 13 official types (7 primitive + 6 composite), `$type` inheritance, forbidden key characters, alias resolution & cycle rules |
| Designing token hierarchy, naming conventions, preventing token explosion, or enforcing DAG rules | `references/three-tier-token-taxonomy.md` | Tier 1/2/3 architecture, Classical CTI vs. Modern Semantic Taxonomy, kebab-case grammar regex, Tier 3 creation gate, DAG enforcement |
| Implementing Dark Mode, High Contrast, Forced Colors, multi-brand white-labeling, or density modes | `references/multi-theme-and-modes.md` | Perceptual dark mode (halation, tonal elevation, OKLCH chroma), `prefers-contrast: more`, `forced-colors: active`, multi-brand layering, `compact`/`comfortable`/`spacious` modes, `light-dark()`, zero-FOUC bootstrap |
| Building Figma-to-Git workflows, Style Dictionary v4 configs, Tailwind v4 `@theme`, or native mobile outputs | `references/design-to-code-pipelines.md` | Figma Variables & Tokens Studio PR flow, Style Dictionary v4 `usesDtcg: true`, complete code for CSS, Tailwind v4, SCSS, TypeScript, SwiftUI, Jetpack Compose, CI/CD SemVer gates |

---

## 5. Production Assets & Deterministic Verification Script

| Artifact | File Path | Purpose & Verification Role |
| :--- | :--- | :--- |
| **Tier 1 Primitives Bundle** | `assets/primitives.tokens.json` | Reference W3C DTCG Tier 1 token set (neutral/brand/feedback colors with OKLCH extensions, typography, 4pt/8pt spacing, radii, shadows, motion). |
| **Tier 2 Semantic Bundle** | `assets/semantic.tokens.json` | Reference Tier 2 semantic roles aliasing Tier 1 with `$extensions["com.desforge.modes"].dark` overrides. |
| **Tier 3 Component Bundle** | `assets/component.tokens.json` | Reference Tier 3 contracts (`button`, `input`, `card`, `dialog`) aliasing ONLY Tier 2 semantic tokens. |
| **Style Dictionary v4 Config** | `assets/style-dictionary.config.mjs` | Production ESM build config (`usesDtcg: true`) compiling CSS, Dark Mode overrides, Tailwind v4 `@theme`, TypeScript, iOS Swift, and Android Compose. |
| **W3C DTCG Validator CLI** | `scripts/validate_dtcg_tokens.py` | **Mandatory release gate** (Python 3 stdlib only). Validates JSON syntax, forbidden chars, `$type` inheritance, all composite schemas, alias resolution, DFS cycle detection, strict kebab-case naming, and 3-tier DAG rules. |

---

## 6. Verification Checklist

Before declaring any Layer 3 token deliverable complete, verify every gate:

- [ ] **DTCG Validator Pass**: `python -B skills/design-tokens-architecture/scripts/validate_dtcg_tokens.py <path> --check-tiers --strict-naming` exits `0` with `0` errors.
- [ ] **Zero Circular References**: DFS cycle check confirms the merged token graph is strictly acyclic.
- [ ] **Strict 3-Tier DAG**: Zero raw hex colors in Tier 2/3, zero Tier 3 -> Tier 1 layer skips, and zero cross-component coupling.
- [ ] **Dual-Mode Contrast Parity**: All Light and Dark semantic foreground/background pairs meet WCAG 2.2 AA (`>= 4.5:1` text, `>= 3.0:1` UI) and avoid pure `#000000`/`#FFFFFF` halation.
- [ ] **Forced Colors & Density Safety**: Interactive controls retain `1px solid transparent` borders and `outline: 2px solid transparent`; compact density preserves `>= 24x24px` (`>= 44x44px` coarse touch) targets.
- [ ] **Reference-Preserving Build**: Style Dictionary v4 runs with `usesDtcg: true` and `outputReferences: true`; Tailwind v4 `@theme` exposes only Tier 2 semantic tokens.

---

## 7. Definition of Done

A `design-tokens-architecture` task is **Done** only when:
1. All applicable `references/*.md` manuals were consulted prior to authoring decisions.
2. All generated or modified `.tokens.json` files pass `scripts/validate_dtcg_tokens.py --check-tiers --strict-naming` with exit code `0`.
3. Multi-theme overrides (Light, Dark, High Contrast/Forced Colors) and Style Dictionary v4 build outputs are verified with zero placeholders, zero broken references, and clean downstream handoff for UI component engineering.
