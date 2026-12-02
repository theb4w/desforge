# Playbook: Greenfield Brand & 8-Layer Design System

**Playbook ID**: `greenfield-brand-and-ds`  
**Orchestrator Entry**: `../SKILL.md`  
**Objective**: Take a greenfield product or brand from zero to a complete, multi-theme, accessible, verifiable 8-layer Design System ready for production engineering adoption.

---

## Phase 0: Intake & Architecture Charter

Before invoking Layer 1 specialists, lock the system boundaries in an **Architecture Charter** (`docs/architecture-charter.md`):

- **Product & Business Context**: Domain, primary user personas, core business model, and 12-month platform roadmap (web app, marketing site, mobile web, native).
- **Multi-Brand & Theme Scope**: Single brand or multi-brand house; required color modes (`light`, `dark`, `high-contrast`).
- **Target Engineering Stack**: UI framework (e.g., React 19, Vue 3, Web Components), styling mechanism (CSS Custom Properties + CSS Modules / Tailwind / Vanilla Extract), build toolchain (Style Dictionary v4, Vite, Storybook 8), and package manager.
- **Hard Budgets**: WCAG 2.2 Level AA compliance, Core Web Vitals (`LCP <= 2.5s`, `INP <= 200ms`, `CLS <= 0.1`), and LGPD privacy-by-design compliance.

**Exit Criteria**: Written `docs/architecture-charter.md` signed off with zero ambiguous platform or theme requirements.

---

## Phase 1 (Layer 1): Brand Strategy, Positioning, JTBD & Voice/Tone

### 1A. Brand Architecture, UVP & JTBD
- **Specialist Skill**: `../../brand-strategy-positioning/SKILL.md`
- **Mandatory References to Read First**:
  - `../../brand-strategy-positioning/references/brand-architecture-and-principles.md`
  - `../../brand-strategy-positioning/references/positioning-uvp-cxl.md`
  - `../../brand-strategy-positioning/references/jobs-to-be-done-jtbd.md`
- **Artifacts Produced**:
  - `docs/brand/brand-principles.md`: 4–6 falsifiable design principles with explicit "this over that" tradeoffs (e.g., *Clarity over cleverness*, *Predictable density over decorative whitespace*).
  - `docs/brand/positioning-uvp-jtbd.md`: Brand architecture model (Branded House / House of Brands / Endorsed), CXL Unique Value Proposition statement, and JTBD switch-force map (Push, Pull, Anxiety, Habit).

### 1B. Brand Voice, Tone Matrix & UX Microcopy Standards
- **Specialist Skill**: `../../content-ux-writing-copy/SKILL.md`
- **Mandatory References to Read First**:
  - `../../content-ux-writing-copy/references/brand-voice-and-tone.md`
  - `../../content-ux-writing-copy/references/ux-writing-microcopy-baymard.md`
- **Artifacts Produced**:
  - `docs/brand/voice-and-tone-matrix.md`: Voice attributes with Do/Don't examples, situational tone matrix (onboarding, empty state, validation error, destructive confirmation, billing), and terminology glossary.
  - `docs/brand/microcopy-standards.md`: Button verb conventions, error message structure (cause + recovery action), and Baymard-aligned form helper guidelines.

- **Verification Gate**: Cross-check every design principle against falsifiability (each principle must reject a plausible alternative) and verify terminology consistency across both documents.
- **Exit Criteria**: Locked Layer 1 strategy and voice documents that directly constrain creative direction and visual/component decisions in Layers 2–7.

---

## Phase 1.5 (Mandatory Anti-Slop Gate): Brand Immersion, Category Cliché Audit, Cross-Domain Reference Deconstruction & 3-Direction Exploration

Phase 2 is strictly blocked until this research-first creative direction gate passes. Never jump from strategy directly into default LLM visual priors (Inter-only typography, indigo/violet gradients, decorative glassmorphism, or cookie-cutter bento/icon-card grids).

- **Specialist Skill**: `../../creative-direction-anti-slop/SKILL.md`
- **Mandatory References to Read First**:
  - `../../creative-direction-anti-slop/references/brand-immersion-and-cultural-study.md`
  - `../../creative-direction-anti-slop/references/reference-research-and-deconstruction.md`
  - `../../creative-direction-anti-slop/references/concept-derivation-and-originality.md`
  - `../../creative-direction-anti-slop/references/ai-slop-taxonomy-and-kill-list.md`
- **Canonical Templates**:
  - `../../creative-direction-anti-slop/assets/brand-immersion-dossier.md`
  - `../../creative-direction-anti-slop/assets/reference-deconstruction-board.md`
  - `../../creative-direction-anti-slop/assets/creative-direction-territories.md`
- **Artifacts Produced**:
  - `docs/creative-direction/brand-immersion-dossier.md`: Cultural and domain study (residual/dominant/emergent codes), competitive visual saturation audit across 5–8 category peers, explicit **Category Ban List** cross-checked against the AI Slop Kill List, and core generative creative tension.
  - `docs/creative-direction/reference-deconstruction-board.md`: 6–10 curated high-craft references (`>= 50%` non-SaaS from architecture, print editorial, industrial design, instrumentation, wayfinding, or craft traditions) deconstructed across all 6 structural axes with explicit Extract vs. Discard rules.
  - `docs/creative-direction/creative-direction-territories.md`: 3 orthogonal Creative Territories diverging across `>= 4` structural axes, quantitative critique matrix, locked Creative Thesis with "Never Do" guardrails, and Concept-to-Token Decision Lineage table constraining Phase 2.
- **Deterministic Verification Gate**:
  ```bash
  python -B skills/creative-direction-anti-slop/scripts/audit_design_slop.py --check-lineage docs/creative-direction/
  ```
- **Exit Criteria**: `audit_design_slop.py --check-lineage docs/creative-direction/` exits `0`; all 3 creative direction dossiers exist with `>= 50%` non-SaaS references, 3 territories diverging on `>= 4` axes, locked Creative Thesis, and zero Category Ban List or AI Slop Kill List violations.

---

## Phase 2 (Layer 2): Visual Foundations & Semiotics

- **Specialist Skill**: `../../visual-foundations-semiotics/SKILL.md`
- **Mandatory References to Read First**:
  - `../../visual-foundations-semiotics/references/visual-language-fundamentals.md`
  - `../../visual-foundations-semiotics/references/visual-semiotics-gestalt.md`
  - `../../visual-foundations-semiotics/references/editorial-typography-modular-scale.md`
  - `../../visual-foundations-semiotics/references/color-theory-functional-contrast.md`
  - `../../visual-foundations-semiotics/references/grids-proportion-negative-space.md`
  - `../../visual-foundations-semiotics/references/elevation-borders-opacity-depth.md`
- **Upstream Creative Lineage Requirement**: Every OKLCH hue, neutral undertone, typeface family, modular ratio, grid posture, corner radius, and elevation decision MUST trace directly to the locked Creative Thesis and Concept-to-Token Lineage in `docs/creative-direction/creative-direction-territories.md`.
- **Artifacts Produced**:
  - `docs/foundations/color-system.md` & `tokens/primitives/color.json`: Perceptually uniform OKLCH tonal ramps (neutral, primary brand, accent, semantic status: success, warning, danger, info) with explicit lightness steps (`50`–`950`).
  - `docs/foundations/typography-scale.md` & `tokens/primitives/typography.json`: Font family stack (with metric-compatible fallback fonts to prevent CLS), modular ratio selection, fluid `clamp()` type ramp, line-height, and measure (`45–75ch`) rules.
  - `docs/foundations/layout-and-depth.md`: 4px/8px spatial scale, responsive breakpoint grid (mobile 4-col, tablet 8-col, desktop 12-col), border radius ramp, z-index layering hierarchy, and elevation/shadow/border depth model.
- **Deterministic Verification Gate**:
  1. Generate and verify the modular/fluid typography scale:
     ```bash
     python -B skills/visual-foundations-semiotics/scripts/generate_type_scale.py --base 16 --ratio 1.25 --format all
     ```
  2. Audit all foreground/background color pairings (text-on-surface, button-text-on-fill, status-text-on-tint, focus-ring-on-surface) for WCAG 2.2 AA (`>= 4.5:1` normal text, `>= 3:1` large text and non-text UI):
     ```bash
     python -B skills/visual-foundations-semiotics/scripts/check_color_contrast.py --palette tokens/contrast-audit-pairs.json
     ```
- **Exit Criteria**: 100% of planned text and UI contrast pairs pass `check_color_contrast.py` with exit code `0`, fluid type tokens match `generate_type_scale.py` output, and every foundation parameter traces to Phase 1.5 lineage.

---

## Phase 3 (Layer 3): W3C DTCG 3-Tier Design Tokens & Multi-Theme Pipeline

- **Specialist Skill**: `../../design-tokens-architecture/SKILL.md`
- **Mandatory References to Read First**:
  - `../../design-tokens-architecture/references/w3c-dtcg-specification.md`
  - `../../design-tokens-architecture/references/three-tier-token-taxonomy.md`
  - `../../design-tokens-architecture/references/multi-theme-and-modes.md`
  - `../../design-tokens-architecture/references/design-to-code-pipelines.md`
- **Artifacts Produced**:
  - **Tier 1 (Primitives)**: `tokens/primitives/*.tokens.json` — context-free raw values (`color`, `dimension`, `fontFamily`, `fontWeight`, `duration`, `cubicBezier`).
  - **Tier 2 (Semantic)**: `tokens/semantic/light.tokens.json`, `tokens/semantic/dark.tokens.json`, `tokens/semantic/high-contrast.tokens.json` — intent-driven aliases (`surface.canvas`, `text.primary`, `border.focus`, `action.primary.bg`) referencing Tier 1 via `{primitive.path}`.
  - **Tier 3 (Component)**: `tokens/components/*.tokens.json` — scoped component bindings (`button.primary.background`, `input.border.error`) referencing Tier 2 only.
  - **Build Pipeline**: `tokens/style-dictionary.config.mjs` generating `dist/tokens/variables.css`, `dist/tokens/themes.css`, and `dist/tokens/tokens.ts` (strict TypeScript types).
- **Deterministic Verification Gate**:
  1. Validate W3C DTCG schema, alias resolution, circular-reference freedom, and 3-tier purity:
     ```bash
     python skills/design-tokens-architecture/scripts/validate_dtcg_tokens.py tokens/
     ```
  2. Re-run `check_color_contrast.py` across resolved `light`, `dark`, and `high-contrast` semantic token maps.
- **Exit Criteria**: `validate_dtcg_tokens.py` exits `0` with zero schema errors, zero broken aliases, and zero Tier-3-to-Tier-1 bypasses; all three theme modes pass WCAG 2.2 AA contrast.

---

## Phase 4 (Layer 4): Brand Assets & Visual Systems

- **Specialist Skill**: `../../brand-assets-visual-systems/SKILL.md`
- **Mandatory References to Read First**:
  - `../../brand-assets-visual-systems/references/logo-systems-and-construction.md`
  - `../../brand-assets-visual-systems/references/iconography-and-svg-engineering.md`
  - `../../brand-assets-visual-systems/references/illustration-and-graphics-systems.md`
  - `../../brand-assets-visual-systems/references/photography-direction-and-art.md`
  - `../../brand-assets-visual-systems/references/sound-and-haptic-design.md`
- **Artifacts Produced**:
  - `docs/assets/logo-specification.md`: Primary lockup, mark-only variant, minimum size thresholds (digital px & print mm), clearspace geometry, monochrome/dark-mode adaptations, and prohibited misuse examples.
  - `docs/assets/iconography-spec.md` & `src/icons/Icon.tsx`: 24x24px keyline grid, consistent stroke weight (1.5px or 2px), `currentColor` inheritance, SVGO optimization config, and accessible `<Icon>` wrapper (`aria-hidden="true"` for decorative vs. `role="img"` + `aria-label` for semantic icons).
  - `docs/assets/media-and-sensory-spec.md`: Illustration construction rules (token-mapped palettes for dark mode compatibility), photography art direction & aspect ratio tokens, and optional sonic/haptic feedback rules (strictly opt-in and respecting reduced-motion/mute states).
- **Verification Gate**: Confirm every SVG icon passes SVGO optimization with zero hardcoded hex fills, explicit `viewBox`, and valid accessibility attributes.
- **Exit Criteria**: Complete Layer 4 asset specifications and production `<Icon>` primitive ready for component consumption.

---

## Phase 5 (Layer 5): Interaction Design, Ergonomics & UX Laws

- **Specialist Skill**: `../../interaction-ergonomics-ux-laws/SKILL.md`
- **Mandatory References to Read First**:
  - `../../interaction-ergonomics-ux-laws/references/laws-of-ux-complete.md`
  - `../../interaction-ergonomics-ux-laws/references/classical-hci-heuristics.md`
  - `../../interaction-ergonomics-ux-laws/references/ixd-microinteractions-motion.md`
  - `../../interaction-ergonomics-ux-laws/references/digital-ergonomics-mobile-first.md`
- **Artifacts Produced**:
  - `docs/interaction/motion-and-microinteractions.md`: Duration tokens (`instant`, `fast`, `moderate`, `slow`), easing curves (`standard`, `enter`, `exit`), Doherty Threshold (`< 400ms` feedback rule), and mandatory `@media (prefers-reduced-motion: reduce)` fallback matrix.
  - `docs/interaction/ergonomics-and-heuristics.md`: Touch-target sizing policy (`>= 44x44px` primary mobile targets, `>= 8px` target spacing), thumb-zone placement map, Fitts's Law & Hick's Law constraints for action density, and Nielsen's 10 Heuristics checklist for all system patterns.
- **Verification Gate**: Verify motion tokens exist in `tokens/primitives/motion.tokens.json` and validate via `validate_dtcg_tokens.py`; confirm every animated transition specifies a reduced-motion equivalent.
- **Exit Criteria**: Locked motion, timing, and mobile-first ergonomics contract integrated into the token system.

---

## Phase 6 (Layer 6): Information Architecture, Layouts, Forms & Screen States

- **Specialist Skill**: `../../information-architecture-patterns/SKILL.md`
- **Mandatory References to Read First**:
  - `../../information-architecture-patterns/references/information-architecture-mental-models.md`
  - `../../information-architecture-patterns/references/navigation-and-layout-patterns.md`
  - `../../information-architecture-patterns/references/forms-and-validation-patterns.md`
  - `../../information-architecture-patterns/references/screen-states-and-core-flows.md`
- **Artifacts Produced**:
  - `docs/patterns/ia-and-navigation.md`: Sitemap/taxonomy model, primary/secondary/utility navigation patterns across breakpoints, breadcrumb rules, and landmark structure (`<header>`, `<nav>`, `<main>`, `<aside>`, `<footer>`).
  - `docs/patterns/layout-templates.md`: Canonical page shell templates (App Shell, Settings/Split Pane, Master-Detail, Auth/Focused Flow) consuming Layer 2 grid tokens.
  - `docs/patterns/forms-and-validation.md`: Single-column form layout standard, label/helper/error anatomy, reward-early/punish-late inline validation timing, `autocomplete` token mapping, and server-error summary focus pattern.
  - `docs/patterns/screen-states-matrix.md`: Standardized UX and visual templates for all 5 mandatory screen states: `ideal`, `empty` (first-run vs. zero-search), `loading` (skeleton matching layout geometry to prevent CLS), `partial`, and `error`/`offline`.
- **Verification Gate**: Audit every layout template for landmark uniqueness, skip-to-content link, and absence of layout shift during skeleton-to-content hydration.
- **Exit Criteria**: Complete Layer 6 pattern specifications covering navigation, page shells, forms, and all 5 screen states.

---

## Phase 7 (Layer 7 + Accessibility): Core UI Components & WCAG 2.2 AA Verification

### 7A. Core Component Architecture & Engineering
- **Specialist Skill**: `../../ui-components-engineering/SKILL.md`
- **Mandatory References to Read First**:
  - `../../ui-components-engineering/references/component-taxonomy-and-anatomy.md`
  - `../../ui-components-engineering/references/states-variants-and-api-design.md`
  - `../../ui-components-engineering/references/storybook-testing-and-distribution.md`

### 7B. WCAG 2.2 AA & WAI-ARIA Contracts
- **Specialist Skill**: `../../accessibility-wcag-audit/SKILL.md`
- **Mandatory References to Read First**:
  - `../../accessibility-wcag-audit/references/wcag-2-2-complete-aa.md`
  - `../../accessibility-wcag-audit/references/wai-aria-and-keyboard-patterns.md`

- **Artifacts Produced**:
  - **Foundational Tier-1 Component Set**: `Button`, `Link`, `TextField`/`Input`, `Select`/`Combobox`, `Checkbox`, `RadioGroup`, `Switch`, `Badge`/`Tag`, `Alert`/`Toast`, `Modal`/`Dialog`, `Tabs`, `Tooltip`, `Card`, `Skeleton`.
  - Per component:
    - `src/components/<Name>/<Name>.tsx`: Strict TypeScript props interface, polymorphic/slot composition where appropriate, semantic token CSS only (zero raw hex/px literals), full WAI-ARIA attributes, and roving tabindex / focus trap keyboard support.
    - `src/components/<Name>/<Name>.stories.tsx`: Storybook CSF3 stories covering every variant, size, interactive state (`default`, `hover`, `focus-visible`, `active`, `disabled`, `loading`, `error`), and theme mode (`light`, `dark`, `high-contrast`).
    - `src/components/<Name>/<Name>.test.tsx`: Unit, keyboard navigation, and automated `axe-core` accessibility assertions.
- **Verification Gate**:
  - Zero raw color/spacing/font literals in component stylesheets (verified by static grep/lint).
  - 100% pass on keyboard navigation matrix (`Tab`, `Shift+Tab`, `Enter`, `Space`, `Escape`, Arrow keys per WAI-ARIA APG) and WCAG 2.2 AA criteria (including 2.4.11 Focus Not Obscured, 2.4.13 Focus Appearance, 2.5.8 Target Size Minimum).
- **Exit Criteria**: All Tier-1 core components implemented, documented in Storybook, and passing automated unit + `axe-core` + contrast checks across all 3 theme modes.

---

## Phase 8 (Cross-Layer): Performance, Analytics & Trust/LGPD Baselines

### 8A. Core Web Vitals & Privacy-First Analytics
- **Specialist Skill**: `../../web-performance-analytics-ab/SKILL.md`
- **Mandatory References to Read First**:
  - `../../web-performance-analytics-ab/references/core-web-vitals-and-ui-perf.md`
  - `../../web-performance-analytics-ab/references/privacy-first-behavioral-analytics.md`

### 8B. Trust, Perceived Security & LGPD Privacy-by-Design
- **Specialist Skill**: `../../trust-privacy-lgpd-engineering/SKILL.md`
- **Mandatory References to Read First**:
  - `../../trust-privacy-lgpd-engineering/references/trust-and-perceived-security.md`
  - `../../trust-privacy-lgpd-engineering/references/lgpd-privacy-by-design-ui.md`
  - `../../trust-privacy-lgpd-engineering/references/anti-dark-patterns-taxonomy.md`

- **Artifacts Produced**:
  - `docs/engineering/performance-budgets.md`: Component bundle-size ceilings (tree-shakeable ESM exports, `"sideEffects": false`), CSS payload budget, font-loading strategy (`font-display: swap` + `size-adjust`), and CWV gates (`LCP <= 2.5s`, `INP <= 200ms`, `CLS <= 0.1`).
  - `docs/engineering/analytics-event-schema.json`: Cookieless, PII-free behavioral telemetry contract for core product flows.
  - `src/components/ConsentBanner/` & `docs/compliance/lgpd-privacy-ui.md`: Symmetric LGPD consent banner ("Accept all" and "Reject non-essential" at equal visual weight and click depth), granular preference center, and DSAR (data export/deletion) UI pattern audited against the anti-dark-patterns taxonomy.
- **Verification Gate**: Confirm zero PII fields in `analytics-event-schema.json`, symmetric button hierarchy in `ConsentBanner`, and zero dark-pattern findings across auth/billing/consent patterns.
- **Exit Criteria**: Performance budgets, privacy-first analytics contract, and LGPD-compliant trust components finalized.

---

## Phase 9 (Layer 8): Documentation Portal, SemVer & Governance Operations

- **Specialist Skill**: `../../design-system-governance/SKILL.md`
- **Mandatory References to Read First**:
  - `../../design-system-governance/references/documentation-portal-architecture.md`
  - `../../design-system-governance/references/versioning-contribution-deprecation.md`
  - `../../design-system-governance/references/adoption-and-coverage-metrics.md`
- **Artifacts Produced**:
  - `docs/governance/portal-ia.md`: Documentation portal information architecture (Foundations, Tokens, Components, Patterns, Accessibility, Changelog) with live interactive playgrounds.
  - `docs/governance/versioning-and-contribution.md`: SemVer 2.0.0 release policy (what constitutes `MAJOR` vs. `MINOR` vs. `PATCH` for tokens and components), RFC contribution template, and 2-minor-version deprecation runway with codemod requirements.
  - `docs/governance/adoption-metrics.md`: Automated instrumentation plan tracking component adoption rate, raw-value drift count, accessibility violation trend, and PR review SLA.
- **Deterministic Verification Gate**:
  - Run `python -B skills/creative-direction-anti-slop/scripts/audit_design_slop.py --check-lineage docs/creative-direction/` (creative direction lineage gate).
  - Run `python -B skills/creative-direction-anti-slop/scripts/audit_design_slop.py tokens/ dist/ src/` (final anti-AI-slop check across tokens, CSS, and components).
  - Run `python -B skills/design-tokens-architecture/scripts/validate_dtcg_tokens.py tokens/` (final token verification).
  - Run `python -B skills/visual-foundations-semiotics/scripts/check_color_contrast.py --palette tokens/contrast-audit-pairs.json` (final contrast verification).
- **Final Handoff Exit Criteria**: Complete 8-layer repository structure, all verification scripts exiting `0`, anti-AI-slop and concept-to-token lineage verified, WCAG 2.2 AA and LGPD compliance signed off, and governance docs ready for engineering onboarding.
