# Playbook: Improving, Refining & Redesigning an Existing Design

**Playbook ID**: `improve-and-redesign`  
**Orchestrator Entry**: [`../SKILL.md`](../SKILL.md)  
**Parallel Execution Integration**: [`../../desforge-mode/SKILL.md`](../../desforge-mode/SKILL.md) and [`../../desforge-mode/worker.md`](../../desforge-mode/worker.md)  
**Objective**: Take an existing product screen, landing page, component kit, or web application and systematically elevate its brand distinctiveness, usability, WCAG 2.2 AA accessibility, Core Web Vitals, privacy compliance, and W3C DTCG token engineering through a closed-loop workflow proven by objective Before-vs-After measured verification.

> **Script Invocation Note**: Every deterministic verification command below uses canonical relative paths from `skills/design-system-orchestrator/playbooks/` and is always executed with `python -B`.

---

## When to Use This Playbook

Invoke this playbook when:
- Elevating an existing live screen, marketing landing page, web application workflow, or component library that suffers from generic AI design slop, weak visual hierarchy, high conversion friction, contrast failures, or hardcoded styling drift.
- Executing an end-to-end redesign that must preserve real brand equity, working backend contracts, and established user muscle memory while delivering measurable craft and accessibility upgrades.
- Turning findings from a prior [`ui-ux-full-audit.md`](ui-ux-full-audit.md) into verified production token, copy, layout, and component patches.

Do not use this playbook when:
- Only an inspection report without code changes is requested (use [`ui-ux-full-audit.md`](ui-ux-full-audit.md)).
- Multiple competing brand aesthetics or interaction paradigms must first be settled empirically side-by-side (branch into [`design-exploration-prototype.md`](design-exploration-prototype.md), then return here at Phase 3).
- Orchestrating a multi-quarter legacy design system deprecation and codemod program across multiple teams (use [`ds-migration-and-governance.md`](ds-migration-and-governance.md)).

---

## Phase-Gate Overview

| Phase | Focus Area | Primary Skills Loaded | Deterministic Gate / Artifact |
| :--- | :--- | :--- | :--- |
| **0** | Baseline Snapshot & Scope Lock | `design-system-orchestrator`, `brand-strategy-positioning`, `interaction-ergonomics-ux-laws` | `docs/redesign/baseline-snapshot.md` + BEFORE metrics (`audit_design_slop.py`, `check_color_contrast.py`, `validate_dtcg_tokens.py`) |
| **1** | Rapid Multi-Discipline Triage | `creative-direction-anti-slop`, `visual-foundations-semiotics`, `interaction-ergonomics-ux-laws`, `behavioral-psychology-cro`, `accessibility-wcag-audit`, `trust-privacy-lgpd-engineering` | `docs/redesign/triage-ledger.md` (P0 / P1 / P2 defect backlog) |
| **2** | Brand Re-Anchoring & Creative Direction Delta | `creative-direction-anti-slop`, `brand-strategy-positioning` | `docs/redesign/concept-to-token-delta-lineage.md` + `audit_design_slop.py --check-lineage` exits `0` |
| **3** | Visual Foundations & W3C DTCG Token Refactoring | `visual-foundations-semiotics`, `design-tokens-architecture`, `brand-assets-visual-systems` | `generate_type_scale.py`, `check_color_contrast.py`, `validate_dtcg_tokens.py --check-tiers` all exit `0` |
| **4** | Verbal, Microcopy & Behavioral Friction Upgrade | `content-ux-writing-copy`, `behavioral-psychology-cro`, `trust-privacy-lgpd-engineering` | Rewritten copy/microcopy + LGPD parity + `audit_design_slop.py` exits `0` |
| **5** | Component, Interaction, Accessibility & CWV Patches | `ui-components-engineering`, `information-architecture-patterns`, `accessibility-wcag-audit`, `interaction-ergonomics-ux-laws`, `web-performance-analytics-ab` | Patched TSX/CSS/ARIA covering 10 component states, 7 screen states, WCAG 2.2 AA, and CWV budgets |
| **6** | Deterministic Before-vs-After Verification Scorecard | `design-system-orchestrator`, `creative-direction-anti-slop`, `visual-foundations-semiotics`, `design-tokens-architecture` | `docs/redesign/before-vs-after-scorecard.md` proving zero P0/P1 open defects and verified deltas |

---

## Phase 0: Baseline Snapshot & Scope Lock

Never edit a single token, stylesheet, or component before capturing an immutable **BEFORE** snapshot. Subjective redesign claims without baseline measurements hide regressions.

- **Specialist Skills & Mandatory References**:
  - [`../../brand-strategy-positioning/SKILL.md`](../../brand-strategy-positioning/SKILL.md)
    - [`../../brand-strategy-positioning/references/jobs-to-be-done-jtbd.md`](../../brand-strategy-positioning/references/jobs-to-be-done-jtbd.md)
  - [`../../interaction-ergonomics-ux-laws/SKILL.md`](../../interaction-ergonomics-ux-laws/SKILL.md)
    - [`../../interaction-ergonomics-ux-laws/references/laws-of-ux-complete.md`](../../interaction-ergonomics-ux-laws/references/laws-of-ux-complete.md)
- **Verification Scripts**:
  - [`../../creative-direction-anti-slop/scripts/audit_design_slop.py`](../../creative-direction-anti-slop/scripts/audit_design_slop.py)
  - [`../../visual-foundations-semiotics/scripts/check_color_contrast.py`](../../visual-foundations-semiotics/scripts/check_color_contrast.py)
  - [`../../design-tokens-architecture/scripts/validate_dtcg_tokens.py`](../../design-tokens-architecture/scripts/validate_dtcg_tokens.py)

### Execution Steps
1. **Inventory Exact Target Surface Scope**:
   List every file, route, page template, component directory, CSS/Tailwind stylesheet, copy deck, and token JSON in scope inside `docs/redesign/baseline-snapshot.md`. Lock benchmark viewports at mobile (`375px`) and desktop (`1440px`) across Light and Dark modes (when Dark mode exists or is planned).
2. **Capture Immutable BEFORE Script Baselines**:
   Run all applicable deterministic checks and record exact stdout scores and failure counts in `docs/redesign/baseline-snapshot.md`:
   ```bash
   # 1. Baseline Originality & Anti-Slop Score (0-100) and triggered rule IDs
   python -B ../../creative-direction-anti-slop/scripts/audit_design_slop.py <target-paths> --json

   # 2. Baseline WCAG 2.2 AA and APCA Lc contrast failure count across existing pairs
   python -B ../../visual-foundations-semiotics/scripts/check_color_contrast.py --palette docs/redesign/before-contrast-pairs.json --json

   # 3. Baseline W3C DTCG schema, alias, cycle, and 3-tier violations (when token files exist)
   python -B ../../design-tokens-architecture/scripts/validate_dtcg_tokens.py <existing-tokens-dir> --check-tiers --json
   ```
   When no DTCG token files exist yet, count and log raw hardcoded hex/RGB colors, orphan font sizes, and ad-hoc pixel spacing literals across the target stylesheets as the token-debt baseline.
3. **Lock JTBD & Jakob's Law Preservation Contract**:
   Document the primary functional, emotional, and social Jobs-to-be-Done served by the existing surface, plus an explicit **Non-Negotiable Preservation List** covering every Jakob's Law habit and user muscle-memory contract that the redesign MUST NOT break:
   - Established primary navigation locations, URL routes, and deep-link structures.
   - Keyboard shortcuts, power-user command bindings, and destructive-action confirmation semantics.
   - Domain-specific terminology, saved view layouts, and form field ordering relied upon by repeat users.

### Phase 0 Exit Criteria
- `docs/redesign/baseline-snapshot.md` records exact target paths, BEFORE Originality Score, BEFORE contrast failure count, BEFORE DTCG/literal debt metrics, active JTBD outcomes, and the Jakob's Law Preservation Contract.

---

## Phase 1: Rapid Multi-Discipline Triage

Inspect the live surface and source code through six specialist lenses to separate release-blocking defects from cosmetic polish.

- **Specialist Skills & Mandatory References**:
  - [`../../creative-direction-anti-slop/SKILL.md`](../../creative-direction-anti-slop/SKILL.md)
    - [`../../creative-direction-anti-slop/references/ai-slop-taxonomy-and-kill-list.md`](../../creative-direction-anti-slop/references/ai-slop-taxonomy-and-kill-list.md)
  - [`../../visual-foundations-semiotics/SKILL.md`](../../visual-foundations-semiotics/SKILL.md)
    - [`../../visual-foundations-semiotics/references/visual-semiotics-gestalt.md`](../../visual-foundations-semiotics/references/visual-semiotics-gestalt.md)
    - [`../../visual-foundations-semiotics/references/editorial-typography-modular-scale.md`](../../visual-foundations-semiotics/references/editorial-typography-modular-scale.md)
    - [`../../visual-foundations-semiotics/references/color-theory-functional-contrast.md`](../../visual-foundations-semiotics/references/color-theory-functional-contrast.md)
    - [`../../visual-foundations-semiotics/references/grids-proportion-negative-space.md`](../../visual-foundations-semiotics/references/grids-proportion-negative-space.md)
    - [`../../visual-foundations-semiotics/references/elevation-borders-opacity-depth.md`](../../visual-foundations-semiotics/references/elevation-borders-opacity-depth.md)
  - [`../../interaction-ergonomics-ux-laws/SKILL.md`](../../interaction-ergonomics-ux-laws/SKILL.md)
    - [`../../interaction-ergonomics-ux-laws/references/classical-hci-heuristics.md`](../../interaction-ergonomics-ux-laws/references/classical-hci-heuristics.md)
    - [`../../interaction-ergonomics-ux-laws/references/digital-ergonomics-mobile-first.md`](../../interaction-ergonomics-ux-laws/references/digital-ergonomics-mobile-first.md)
    - [`../../interaction-ergonomics-ux-laws/references/ixd-microinteractions-motion.md`](../../interaction-ergonomics-ux-laws/references/ixd-microinteractions-motion.md)
  - [`../../behavioral-psychology-cro/SKILL.md`](../../behavioral-psychology-cro/SKILL.md)
    - [`../../behavioral-psychology-cro/references/neuromarketing-preattentive.md`](../../behavioral-psychology-cro/references/neuromarketing-preattentive.md)
    - [`../../behavioral-psychology-cro/references/cognitive-load-decision-fatigue.md`](../../behavioral-psychology-cro/references/cognitive-load-decision-fatigue.md)
    - [`../../behavioral-psychology-cro/references/friction-engineering-cro-ttv.md`](../../behavioral-psychology-cro/references/friction-engineering-cro-ttv.md)
    - [`../../behavioral-psychology-cro/references/behavioral-economics-nudge.md`](../../behavioral-psychology-cro/references/behavioral-economics-nudge.md)
  - [`../../accessibility-wcag-audit/SKILL.md`](../../accessibility-wcag-audit/SKILL.md)
    - [`../../accessibility-wcag-audit/references/wcag-2-2-complete-aa.md`](../../accessibility-wcag-audit/references/wcag-2-2-complete-aa.md)
    - [`../../accessibility-wcag-audit/references/wai-aria-and-keyboard-patterns.md`](../../accessibility-wcag-audit/references/wai-aria-and-keyboard-patterns.md)
  - [`../../trust-privacy-lgpd-engineering/SKILL.md`](../../trust-privacy-lgpd-engineering/SKILL.md)
    - [`../../trust-privacy-lgpd-engineering/references/trust-and-perceived-security.md`](../../trust-privacy-lgpd-engineering/references/trust-and-perceived-security.md)
    - [`../../trust-privacy-lgpd-engineering/references/lgpd-privacy-by-design-ui.md`](../../trust-privacy-lgpd-engineering/references/lgpd-privacy-by-design-ui.md)
    - [`../../trust-privacy-lgpd-engineering/references/anti-dark-patterns-taxonomy.md`](../../trust-privacy-lgpd-engineering/references/anti-dark-patterns-taxonomy.md)

### Triage Classification Rubric (`docs/redesign/triage-ledger.md`)

Assign every defect a unique ID (`RD-001`), exact file/selector/route citation, violated standard, and strict severity tier:

| Priority | Defect Class | Concrete Examples | Remediation Rule |
| :--- | :--- | :--- | :--- |
| **P0 — Critical** | WCAG 2.2 A/AA failures, dark patterns, LGPD violations, broken core flows | Contrast `< 4.5:1` body or `< 3:1` UI, keyboard traps, obscured focus (2.4.11), targets `< 24x24px` (2.5.8), asymmetric consent buttons, confirmshaming, drip pricing, silent form submission errors | Mandatory closure in Phases 3–5; blocks release if any P0 remains open |
| **P1 — High** | AI slop clichés, weak visual hierarchy, cognitive overload, high TTV friction | Dark slate-violet glow templates, unmotivated bento/3-card grids, competing focal points, broken Gestalt proximity, dense text walls, premature signup walls, missing `empty`/`loading`/`error` screen states, buzzword copy | Mandatory closure in Phases 2–5 unless explicitly deferred with written product rationale |
| **P2 — Medium** | Microtypography, motion polish, and token consolidation | Orphan font sizes, missing `tabular-nums` on financial/metric columns, non-concentric nested radii, inconsistent shadow elevation, layout-thrashing animations, duplicated raw hex/px literals | Resolve in Phases 3 and 5 during token and component refactoring |

### Fork Escalation Check
If triage exposes an unresolved strategic fork between fundamentally different visual territories, hero structures, or navigation paradigms, pause this playbook and execute [`design-exploration-prototype.md`](design-exploration-prototype.md) to settle the direction empirically before entering Phase 2.

### Phase 1 Exit Criteria
- `docs/redesign/triage-ledger.md` logs every P0, P1, and P2 finding with exact evidence, violated standard, and target remediation phase.

---

## Phase 2: Brand Re-Anchoring & Targeted Creative Direction Delta

Eliminate category visual clichés and AI slop tells without discarding earned brand recognition. Anchor every proposed visual change in cultural study and cross-domain structural craft.

- **Specialist Skills & Mandatory References**:
  - [`../../creative-direction-anti-slop/SKILL.md`](../../creative-direction-anti-slop/SKILL.md)
    - [`../../creative-direction-anti-slop/references/brand-immersion-and-cultural-study.md`](../../creative-direction-anti-slop/references/brand-immersion-and-cultural-study.md)
    - [`../../creative-direction-anti-slop/references/reference-research-and-deconstruction.md`](../../creative-direction-anti-slop/references/reference-research-and-deconstruction.md)
    - [`../../creative-direction-anti-slop/references/concept-derivation-and-originality.md`](../../creative-direction-anti-slop/references/concept-derivation-and-originality.md)
    - [`../../creative-direction-anti-slop/references/ai-slop-taxonomy-and-kill-list.md`](../../creative-direction-anti-slop/references/ai-slop-taxonomy-and-kill-list.md)
  - [`../../brand-strategy-positioning/SKILL.md`](../../brand-strategy-positioning/SKILL.md)
    - [`../../brand-strategy-positioning/references/brand-architecture-and-principles.md`](../../brand-strategy-positioning/references/brand-architecture-and-principles.md)
    - [`../../brand-strategy-positioning/references/positioning-uvp-cxl.md`](../../brand-strategy-positioning/references/positioning-uvp-cxl.md)
- **Canonical Templates**:
  - [`../../creative-direction-anti-slop/assets/brand-immersion-dossier.md`](../../creative-direction-anti-slop/assets/brand-immersion-dossier.md)
  - [`../../creative-direction-anti-slop/assets/reference-deconstruction-board.md`](../../creative-direction-anti-slop/assets/reference-deconstruction-board.md)
  - [`../../creative-direction-anti-slop/assets/creative-direction-territories.md`](../../creative-direction-anti-slop/assets/creative-direction-territories.md)

### Execution Steps
1. **Category Saturation Delta & Ban List**:
   Benchmark the existing design against 5–8 direct competitors across the 6 saturation axes (polarity and hues, typeface families, hero layout, surface/elevation idiom, imagery/metaphor, verbal clichés). List every `CCI >= 75%` monoculture pattern and Phase 1 AI slop finding scheduled for immediate removal, while explicitly marking preserved brand equity anchors (logo geometry, legally recognized brand hue band when valid, domain vocabulary).
2. **Focused Cross-Domain Grammar Infusion (`>= 50%` Non-Software)**:
   Curate 6–10 named references (`>= 50%` outside software—print editorial, industrial instrumentation, architecture, signage, cartography, cinema grading) dissected across the 6 structural axes with `5/5` Plagiarism Firewall verification. Derive 3 orthogonal redesign territories diverging across `>= 4` axes and lock the winning Creative Thesis.
3. **Author the Redesign Concept-to-Token Delta Lineage**:
   Record every visual and layout modification in `docs/redesign/concept-to-token-delta-lineage.md` using the mandatory 5-column delta schema—never introduce an unmotivated styling change:

| Existing Defect (Phase 1 ID) | Brand Truth | Cross-Domain Structural Cue | Academic Principle | Concrete Token / Code Patch |
| :--- | :--- | :--- | :--- | :--- |
| `RD-004` (`#6366f1` glow on `#0f172a` slate) | Precision clinical ledger, calm authority under load | Archival botanical plate ink-on-warm-vellum contrast (`<= 6%` accent area) | Perceptual OKLCH luminance hierarchy + Figure-Ground isolation | Replace dark slate/indigo literals with `color.surface.canvas` (`oklch(0.98 0.006 85)`) and isolated `color.action.primary.bg` (`oklch(0.42 0.13 155)`) |

4. **Run Deterministic Lineage Gate**:
   ```bash
   python -B ../../creative-direction-anti-slop/scripts/audit_design_slop.py --check-lineage docs/redesign/
   ```

### Phase 2 Exit Criteria
- All 5 creative direction lineage pillars pass (`audit_design_slop.py --check-lineage docs/redesign/` exits `0`).
- Every planned visual modification maps cleanly along `Existing Defect -> Brand Truth -> Cross-Domain Structural Cue -> Academic Principle -> Concrete Token/Code Patch`.

---

## Phase 3: Visual Foundations & W3C DTCG Token Refactoring

Translate the locked Creative Direction Delta into mathematically verified foundations and clean 3-tier W3C DTCG tokens, eradicating hardcoded literals.

- **Specialist Skills & Mandatory References**:
  - [`../../visual-foundations-semiotics/SKILL.md`](../../visual-foundations-semiotics/SKILL.md)
    - [`../../visual-foundations-semiotics/references/color-theory-functional-contrast.md`](../../visual-foundations-semiotics/references/color-theory-functional-contrast.md)
    - [`../../visual-foundations-semiotics/references/editorial-typography-modular-scale.md`](../../visual-foundations-semiotics/references/editorial-typography-modular-scale.md)
    - [`../../visual-foundations-semiotics/references/grids-proportion-negative-space.md`](../../visual-foundations-semiotics/references/grids-proportion-negative-space.md)
    - [`../../visual-foundations-semiotics/references/elevation-borders-opacity-depth.md`](../../visual-foundations-semiotics/references/elevation-borders-opacity-depth.md)
    - [`../../visual-foundations-semiotics/references/visual-language-fundamentals.md`](../../visual-foundations-semiotics/references/visual-language-fundamentals.md)
  - [`../../design-tokens-architecture/SKILL.md`](../../design-tokens-architecture/SKILL.md)
    - [`../../design-tokens-architecture/references/w3c-dtcg-specification.md`](../../design-tokens-architecture/references/w3c-dtcg-specification.md)
    - [`../../design-tokens-architecture/references/three-tier-token-taxonomy.md`](../../design-tokens-architecture/references/three-tier-token-taxonomy.md)
    - [`../../design-tokens-architecture/references/multi-theme-and-modes.md`](../../design-tokens-architecture/references/multi-theme-and-modes.md)
    - [`../../design-tokens-architecture/references/design-to-code-pipelines.md`](../../design-tokens-architecture/references/design-to-code-pipelines.md)
  - [`../../brand-assets-visual-systems/SKILL.md`](../../brand-assets-visual-systems/SKILL.md)
    - [`../../brand-assets-visual-systems/references/iconography-and-svg-engineering.md`](../../brand-assets-visual-systems/references/iconography-and-svg-engineering.md)
- **Verification Scripts**:
  - [`../../visual-foundations-semiotics/scripts/generate_type_scale.py`](../../visual-foundations-semiotics/scripts/generate_type_scale.py)
  - [`../../visual-foundations-semiotics/scripts/check_color_contrast.py`](../../visual-foundations-semiotics/scripts/check_color_contrast.py)
  - [`../../design-tokens-architecture/scripts/validate_dtcg_tokens.py`](../../design-tokens-architecture/scripts/validate_dtcg_tokens.py)

### Execution Steps
1. **Rebuild OKLCH Color Ramps & Multi-Mode Contrast**:
   Construct perceptually uniform OKLCH ramps (`50–950`) with domain-tinted neutrals, reserved CTA accent isolation, and distinct semantic status tones across Light, Dark, and High-Contrast (`forced-colors`) modes. Verify every foreground/background pair deterministically:
   ```bash
   python -B ../../visual-foundations-semiotics/scripts/check_color_contrast.py --palette tokens/after-contrast-pairs.json
   ```
   Require `>= 4.5:1` (`APCA |Lc| >= 60`) for normal text and `>= 3.0:1` (`APCA |Lc| >= 45`) for large text, UI borders, icons, and focus rings across every supported mode.
2. **Generate Modular & Fluid `clamp()` Typography Scale**:
   Eliminate orphan font sizes by generating a WCAG 1.4.4-compliant fluid scale snapped to the 4px baseline grid:
   ```bash
   python -B ../../visual-foundations-semiotics/scripts/generate_type_scale.py --base 16 --ratio 1.25 --min-vw 375 --max-vw 1440 --grid 4 --format all
   python -B ../../visual-foundations-semiotics/scripts/generate_type_scale.py --base 16 --ratio 1.25 --min-vw 375 --max-vw 1440 --grid 4 --format dtcg
   ```
   Enforce prose measure (`45–75ch`), optical display tracking, metric-compatible fallback font overrides (`size-adjust`, `ascent-override`), and `font-variant-numeric: tabular-nums` on numeric tables and pricing.
3. **Standardize Spatial Rhythm, Elevation, Concentric Radii & Icons**:
   Align spacing to the 4px/8px spatial scale, replace ad-hoc shadows with a single-light-source elevation ladder (using luminance surface stepping plus `1px` hairlines in Dark mode), enforce concentric nested radii ($R_{\text{inner}} = \max(0, R_{\text{outer}} - \text{padding})$), and normalize SVG icons onto a uniform optical grid (`16/20/24px`) inheriting `currentColor`.
4. **Consolidate into Validated 3-Tier W3C DTCG Tokens**:
   Refactor raw hex, RGB, and pixel literals into strict 3-tier files (`tokens/primitives.tokens.json`, `tokens/semantic.tokens.json`, `tokens/component.tokens.json`) where Tier 3 references ONLY Tier 2 semantic aliases:
   ```bash
   python -B ../../design-tokens-architecture/scripts/validate_dtcg_tokens.py tokens/ --check-tiers
   ```

### Phase 3 Exit Criteria
- `generate_type_scale.py`, `check_color_contrast.py`, and `validate_dtcg_tokens.py --check-tiers` all exit `0`.
- Zero hardcoded visual literals remain in the refactored token layer.

---

## Phase 4: Verbal, Microcopy & Behavioral Friction Upgrade

Visual elevation fails when paired with synthetic hype copy, ambiguous error states, cognitive clutter, or coercive dark patterns.

- **Specialist Skills & Mandatory References**:
  - [`../../content-ux-writing-copy/SKILL.md`](../../content-ux-writing-copy/SKILL.md)
    - [`../../content-ux-writing-copy/references/brand-voice-and-tone.md`](../../content-ux-writing-copy/references/brand-voice-and-tone.md)
    - [`../../content-ux-writing-copy/references/direct-response-copywriting.md`](../../content-ux-writing-copy/references/direct-response-copywriting.md)
    - [`../../content-ux-writing-copy/references/ux-writing-microcopy-baymard.md`](../../content-ux-writing-copy/references/ux-writing-microcopy-baymard.md)
    - [`../../content-ux-writing-copy/references/visual-storytelling-product-evidence.md`](../../content-ux-writing-copy/references/visual-storytelling-product-evidence.md)
  - [`../../behavioral-psychology-cro/SKILL.md`](../../behavioral-psychology-cro/SKILL.md)
    - [`../../behavioral-psychology-cro/references/cognitive-load-decision-fatigue.md`](../../behavioral-psychology-cro/references/cognitive-load-decision-fatigue.md)
    - [`../../behavioral-psychology-cro/references/friction-engineering-cro-ttv.md`](../../behavioral-psychology-cro/references/friction-engineering-cro-ttv.md)
    - [`../../behavioral-psychology-cro/references/consumer-psychology-sdt.md`](../../behavioral-psychology-cro/references/consumer-psychology-sdt.md)
    - [`../../behavioral-psychology-cro/references/cognitive-biases-compendium.md`](../../behavioral-psychology-cro/references/cognitive-biases-compendium.md)
    - [`../../behavioral-psychology-cro/references/behavioral-economics-nudge.md`](../../behavioral-psychology-cro/references/behavioral-economics-nudge.md)
  - [`../../trust-privacy-lgpd-engineering/SKILL.md`](../../trust-privacy-lgpd-engineering/SKILL.md)
    - [`../../trust-privacy-lgpd-engineering/references/trust-and-perceived-security.md`](../../trust-privacy-lgpd-engineering/references/trust-and-perceived-security.md)
    - [`../../trust-privacy-lgpd-engineering/references/lgpd-privacy-by-design-ui.md`](../../trust-privacy-lgpd-engineering/references/lgpd-privacy-by-design-ui.md)
    - [`../../trust-privacy-lgpd-engineering/references/anti-dark-patterns-taxonomy.md`](../../trust-privacy-lgpd-engineering/references/anti-dark-patterns-taxonomy.md)

### Execution Steps
1. **Purge Verbal AI Slop & Anchor Product Evidence**:
   Rewrite vague slogans, LLM hype verbs, and generic claims into concrete outcome statements backed by verifiable product screenshots, live data previews, or interactive evidence. Re-run `audit_design_slop.py` across updated copy and templates:
   ```bash
   python -B ../../creative-direction-anti-slop/scripts/audit_design_slop.py docs/redesign/ <target-copy-and-src-paths>
   ```
2. **Apply Baymard Form, Error & CTA Microcopy Standards**:
   - Replace placeholder-only inputs with persistent external `<label>` elements and concise helper text.
   - Replace vague triggers (`Submit`, `Continue`, `Click here`) with explicit `Verb + Object` CTAs (`Create billing rule`, `Download CSV ledger`).
   - Rewrite every validation and API failure message using the 3-part actionable pattern: *What happened + Why + Exact recovery step*.
   - Place calm, specific security and billing reassurance immediately adjacent to high-stakes inputs (checkout, credentials, destructive confirmations).
3. **Eliminate Extraneous Cognitive Load & Time-to-Value Friction**:
   Group controls into 3–5 item Gestalt chunks, defer advanced options through progressive disclosure, remove non-essential fields from onboarding and checkout flows, and eliminate competing primary CTAs within the same viewport.
4. **Replace Dark Patterns with Ethical Nudges & LGPD Parity**:
   Eliminate every Phase 1 P0 dark pattern (confirmshaming, roach-motel cancellation, hidden fees, fake urgency, pre-checked marketing consent). Enforce LGPD (Brazilian General Data Protection Law, Law No. 13,709/2018) parity: "Accept" and "Reject non-essential" controls MUST share identical visual prominence, size, contrast tier, and 1-click interaction depth.

### Phase 4 Exit Criteria
- Zero verbal slop findings from `audit_design_slop.py`.
- All form microcopy, error states, and CTAs meet Baymard standards; zero dark patterns remain; LGPD consent parity is verified.

---

## Phase 5: Component, Interaction, Accessibility & CWV Patch Implementation

Apply concrete CSS, TSX, and ARIA patches across all targeted components and screens without introducing performance regressions or breaking preserved user workflows.

- **Specialist Skills & Mandatory References**:
  - [`../../ui-components-engineering/SKILL.md`](../../ui-components-engineering/SKILL.md)
    - [`../../ui-components-engineering/references/component-taxonomy-and-anatomy.md`](../../ui-components-engineering/references/component-taxonomy-and-anatomy.md)
    - [`../../ui-components-engineering/references/states-variants-and-api-design.md`](../../ui-components-engineering/references/states-variants-and-api-design.md)
    - [`../../ui-components-engineering/references/storybook-testing-and-distribution.md`](../../ui-components-engineering/references/storybook-testing-and-distribution.md)
  - [`../../information-architecture-patterns/SKILL.md`](../../information-architecture-patterns/SKILL.md)
    - [`../../information-architecture-patterns/references/navigation-and-layout-patterns.md`](../../information-architecture-patterns/references/navigation-and-layout-patterns.md)
    - [`../../information-architecture-patterns/references/forms-and-validation-patterns.md`](../../information-architecture-patterns/references/forms-and-validation-patterns.md)
    - [`../../information-architecture-patterns/references/screen-states-and-core-flows.md`](../../information-architecture-patterns/references/screen-states-and-core-flows.md)
  - [`../../accessibility-wcag-audit/SKILL.md`](../../accessibility-wcag-audit/SKILL.md)
    - [`../../accessibility-wcag-audit/references/wcag-2-2-complete-aa.md`](../../accessibility-wcag-audit/references/wcag-2-2-complete-aa.md)
    - [`../../accessibility-wcag-audit/references/wai-aria-and-keyboard-patterns.md`](../../accessibility-wcag-audit/references/wai-aria-and-keyboard-patterns.md)
  - [`../../interaction-ergonomics-ux-laws/SKILL.md`](../../interaction-ergonomics-ux-laws/SKILL.md)
    - [`../../interaction-ergonomics-ux-laws/references/ixd-microinteractions-motion.md`](../../interaction-ergonomics-ux-laws/references/ixd-microinteractions-motion.md)
    - [`../../interaction-ergonomics-ux-laws/references/digital-ergonomics-mobile-first.md`](../../interaction-ergonomics-ux-laws/references/digital-ergonomics-mobile-first.md)
  - [`../../web-performance-analytics-ab/SKILL.md`](../../web-performance-analytics-ab/SKILL.md)
    - [`../../web-performance-analytics-ab/references/core-web-vitals-and-ui-perf.md`](../../web-performance-analytics-ab/references/core-web-vitals-and-ui-perf.md)
    - [`../../web-performance-analytics-ab/references/ab-experimentation-cxl-unbounce.md`](../../web-performance-analytics-ab/references/ab-experimentation-cxl-unbounce.md)

### Execution Steps
1. **Parallel Patch Fan-Out (Multi-Surface Redirection Rule)**:
   When patching multiple independent routes or component modules, coordinate disjoint file ownership via [`../../desforge-mode/SKILL.md`](../../desforge-mode/SKILL.md) and [`../../desforge-mode/worker.md`](../../desforge-mode/worker.md) after locking Phase 3 tokens so parallel workers consume identical semantic CSS custom properties with zero merge collisions.
2. **Enforce Complete Component & Screen State Coverage**:
   - Bind every patched interactive component to semantic CSS custom properties (zero raw hex/RGB/px literals) across all **10 interaction states**: `default`, `hover` (gated by `@media (hover: hover)`), `active`, `focus-visible` (`>= 2px` ring, `>= 3:1` contrast, unobstructed per WCAG 2.4.11), `selected`/`checked`, `disabled`, `read-only`, `loading`/`busy` (width-preserving, `aria-busy="true"`), `error`/`invalid` (`aria-invalid="true"`, non-color icon + `aria-describedby`), and `empty`/`placeholder`.
   - Implement or repair all **7 canonical screen states** on every redesigned view: `ideal`, `empty`, `loading` (geometry-matched skeletons), `partial`, `error` (input-preserving), `offline`, and `permission-denied`.
3. **Wire WAI-ARIA APG Keyboard Contracts & Ergonomics**:
   - Replace clickable `<div>`/`<span>` controls with native `<button>`, `<a href>`, `<input>`, and `<dialog>` elements first.
   - Implement complete keyboard traversal (`Tab`, `Shift+Tab`, `Enter`, `Space`, `Escape`, roving `tabindex` arrow keys for tabs/menus/listboxes, modal focus trap with `inert` background and deterministic focus restoration).
   - Enforce `>= 24x24px` pointer target minimum (WCAG 2.5.8) and `>= 44x44px` mobile thumb-zone targets with `>= 8px` spacing; verify clean reflow at `320px` CSS width and `200%` zoom.
   - Restrict all animations to GPU-composited properties (`transform`, `opacity`, `clip-path`) within `100–300ms` and ship complete `@media (prefers-reduced-motion: reduce)` fallbacks.
4. **Protect Core Web Vitals & Optional Controlled A/B Rollout**:
   - **LCP (`<= 2.5s`)**: Preload LCP hero media with `fetchpriority="high"`, serve AVIF/WebP, self-host subsetted WOFF2 fonts with `font-display: swap`.
   - **INP (`<= 200ms`)**: Eliminate synchronous main-thread tasks `> 50ms` during input validation, filtering, and modal transitions.
   - **CLS (`<= 0.10`)**: Reserve explicit `width`/`height` or `aspect-ratio` on all images, embeds, skeletons, and banners.
   - When rolling a high-traffic conversion redesign behind a controlled A/B test, size required sample size and minimum 2-cycle duration deterministically:
     ```bash
     python -B ../../web-performance-analytics-ab/scripts/ab_sample_size.py \
       --baseline 0.045 \
       --mde 0.12 \
       --alpha 0.05 \
       --power 0.80 \
       --daily-traffic 2000 \
       --min-cycles 2
     ```

### Phase 5 Exit Criteria
- All P0, P1, and scoped P2 patches are implemented in code, consuming semantic tokens only, with 10/10 component states, 7/7 screen states, keyboard traversal, and CWV safeguards verified.

---

## Phase 6: Deterministic Before-vs-After Verification Scorecard

Prove measurable improvement empirically by running the exact same deterministic scripts executed in Phase 0 against the patched codebase.

### Mandatory Post-Patch Verification Commands
```bash
# 1. AFTER Originality & Anti-Slop Score (must pass >= 80 and beat BEFORE score)
python -B ../../creative-direction-anti-slop/scripts/audit_design_slop.py <target-paths> --min-score 80

# 2. Creative Direction Delta Lineage Gate (5/5 pillars must pass)
python -B ../../creative-direction-anti-slop/scripts/audit_design_slop.py --check-lineage docs/redesign/

# 3. AFTER WCAG 2.2 AA & APCA Contrast Gate (0 failures allowed)
python -B ../../visual-foundations-semiotics/scripts/check_color_contrast.py --palette tokens/after-contrast-pairs.json

# 4. AFTER W3C DTCG Token Schema & 3-Tier Purity Gate (0 errors allowed)
python -B ../../design-tokens-architecture/scripts/validate_dtcg_tokens.py tokens/ --check-tiers
```

### Mandatory Before-vs-After Scorecard (`docs/redesign/before-vs-after-scorecard.md`)

Populate every row with measured tool output—never estimated figures:

| Verification Dimension | BEFORE Baseline (Phase 0) | AFTER Redesign (Phase 6) | Measured Delta | Release Gate |
| :--- | :--- | :--- | :--- | :--- |
| **Originality & Anti-Slop Score** (`audit_design_slop.py`) | `<score>/100` (`-<penalty>`) | `<score>/100` (`-<penalty>`) | `+<delta>` pts | `>= 80/100` & Exit `0` |
| **Creative Lineage Pillars** (`--check-lineage`) | `0/5` (or prior count) | `5/5` | `+5` pillars | `5/5` Pass |
| **WCAG 2.2 AA / APCA Contrast Failures** (`check_color_contrast.py`) | `<N>` failing pairs | `0` failing pairs | `-<N>` failures | `0` Failures |
| **W3C DTCG & 3-Tier Token Errors** (`validate_dtcg_tokens.py`) | `<N>` errors | `0` errors | `-<N>` errors | `0` Errors |
| **Hardcoded Visual Literals in Scope** | `<N>` raw hex/px literals | `0` raw literals | `-100%` | `0` Raw Literals |
| **Open P0 / P1 / P2 Triage Defects** | `<P0> / <P1> / <P2>` | `0 / 0 / <deferred>` | `100%` P0 & P1 closed | `0` P0, `0` P1 |
| **Component & Screen State Coverage** | `<c>/10` & `<s>/7` | `10/10` & `7/7` | Complete parity | `10/10` & `7/7` |
| **Accessibility (`axe-core` + Keyboard Traversal)** | `<N>` critical/serious | `0` critical/serious | Zero regressions | `0` Blockers |
| **Jakob's Law Preservation & CWV Budgets** | Baseline routes/LCP/INP/CLS | Preserved contracts + Good CWV | Zero muscle-memory breaks | `LCP<=2.5s`, `INP<=200ms`, `CLS<=0.10` |

---

## Downstream Playbook Handoff

- **Promoting redesigned local components into a shared library**: Continue with [`component-spec-to-code.md`](component-spec-to-code.md) for Storybook CSF3 packaging and SemVer documentation.
- **Rolling out refactored DTCG tokens across additional legacy apps**: Continue with [`ds-migration-and-governance.md`](ds-migration-and-governance.md).

### Final Redesign Sign-Off Checklist
- [ ] Phase 0 BEFORE baseline snapshot, JTBD map, and Jakob's Law Preservation Contract locked prior to edits.
- [ ] Phase 1 multi-discipline triage ledger classifies every defect across P0, P1, and P2 with concrete file/selector evidence.
- [ ] Phase 2 Redesign Concept-to-Token Delta Lineage passes `audit_design_slop.py --check-lineage` (`5/5` pillars).
- [ ] Phase 3 OKLCH contrast (`check_color_contrast.py`), fluid scale (`generate_type_scale.py`), and 3-tier DTCG tokens (`validate_dtcg_tokens.py --check-tiers`) exit `0`.
- [ ] Phase 4 verbal slop purged, Baymard microcopy applied, extraneous friction reduced, and zero dark patterns with full LGPD consent parity verified.
- [ ] Phase 5 patches cover all 10 component states, 7 screen states, WAI-ARIA APG keyboard contracts, touch targets, reduced motion, and CWV budgets without breaking preserved user muscle memory.
- [ ] Phase 6 Before-vs-After Verification Scorecard proves objective measurable improvement with zero open P0 or P1 defects.
