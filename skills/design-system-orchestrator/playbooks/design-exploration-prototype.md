# Playbook: Divergent Design Exploration & Comparative Prototyping

**Playbook ID**: `design-exploration-prototype`  
**Orchestrator Entry**: [`../SKILL.md`](../SKILL.md)  
**Parallel Execution Integration**: [`../../desforge-mode/SKILL.md`](../../desforge-mode/SKILL.md) and [`../../desforge-mode/worker.md`](../../desforge-mode/worker.md)  
**Objective**: Settle unresolved brand-expression, layout, navigation, or dense-workflow interaction forks empirically by designing, tokenizing, building, and scoring **2–3 genuinely orthogonal interactive prototypes** side-by-side before committing production engineering capacity.

> **Script Invocation Note**: Every deterministic verification command below uses canonical relative paths from `skills/design-system-orchestrator/playbooks/` and is always executed with `python -B`.

---

## When to Use This Playbook

Invoke this playbook when:
- Stakeholders or engineering teams face a genuine structural fork—choosing between fundamentally different brand visual territories, editorial hero compositions, navigation architectures, or data-dense workflow interaction models—that cannot be resolved reliably through static prose alone.
- Launching a high-visibility flagship brand surface where seeing 2–3 contrasting, live, accessible prototypes with real domain data eliminates guesswork before investing in full design system engineering.
- Breaking a team out of local-maximum consensus ("safe generic SaaS default") by putting contrasting, research-backed craft options side-by-side under an objective 100-point rubric.

Do not use this playbook when:
- One clear creative thesis is already locked and the task is direct system construction (use [`greenfield-brand-and-ds.md`](greenfield-brand-and-ds.md) or [`landing-page-cro-architecture.md`](landing-page-cro-architecture.md)).
- The goal is purely incremental defect remediation on an existing layout (use [`improve-and-redesign.md`](improve-and-redesign.md)).
- The team only wants accent color or light/dark theme swaps on one fixed wireframe (pseudo-divergence is explicitly forbidden here).

---

## Phase-Gate Overview

| Phase | Focus Area | Primary Skills Loaded | Deterministic Gate / Artifact |
| :--- | :--- | :--- | :--- |
| **0** | Design Fork Framing & 100-Point Critique Rubric | `design-system-orchestrator`, `brand-strategy-positioning`, `content-ux-writing-copy` | `docs/exploration/fork-charter.md` + `docs/exploration/shared-content-fixture.json` |
| **1** | Brand Immersion & 3 Orthogonal Creative Territories | `creative-direction-anti-slop` | `docs/exploration/creative-direction/` (`>= 4/6` divergent axes) + `audit_design_slop.py --check-lineage` exits `0` |
| **2** | Isolated Verified Token Sheets per Prototype | `visual-foundations-semiotics`, `design-tokens-architecture` | `tokens/prototype-{a,b,c}.tokens.json` + `generate_type_scale.py`, `validate_dtcg_tokens.py`, `check_color_contrast.py` all exit `0` |
| **3** | Parallel Prototype Construction | `information-architecture-patterns`, `interaction-ergonomics-ux-laws`, `ui-components-engineering`, `accessibility-wcag-audit`, `behavioral-psychology-cro` | 2–3 live isolated prototypes (`4` screen states, `375px` & `1440px`), parallelized via `../../desforge-mode/worker.md` |
| **4** | Deterministic Script Gating & Multi-Axis Critique | `creative-direction-anti-slop`, `visual-foundations-semiotics`, `design-tokens-architecture`, `web-performance-analytics-ab` | `docs/exploration/prototype-critique-scorecard.md` (100-pt rubric + script telemetry per candidate) |
| **5** | Winner Lock, Disciplined Synthesis & Throwaway Cleanup | `design-system-orchestrator`, `creative-direction-anti-slop` | `docs/exploration/decision-record.md`, locked `docs/creative-direction/concept-to-token-lineage.md`, throwaway prototypes removed |

---

## Phase 0: Design Fork Framing & 100-Point Critique Rubric

Lock the decision criteria and shared content fixture *before* sketching or writing code so evaluation remains rigorous and immune to post-hoc rationalization.

- **Specialist Skills & Mandatory References**:
  - [`../../brand-strategy-positioning/SKILL.md`](../../brand-strategy-positioning/SKILL.md)
    - [`../../brand-strategy-positioning/references/brand-architecture-and-principles.md`](../../brand-strategy-positioning/references/brand-architecture-and-principles.md)
    - [`../../brand-strategy-positioning/references/jobs-to-be-done-jtbd.md`](../../brand-strategy-positioning/references/jobs-to-be-done-jtbd.md)
  - [`../../content-ux-writing-copy/SKILL.md`](../../content-ux-writing-copy/SKILL.md)
    - [`../../content-ux-writing-copy/references/brand-voice-and-tone.md`](../../content-ux-writing-copy/references/brand-voice-and-tone.md)

### Execution Steps
1. **Name the Exact Unresolved Design Fork (`docs/exploration/fork-charter.md`)**:
   Declare which structural question the comparative prototypes will settle:
   - *Brand Visual Territory Fork* (chromatic polarity, typographic voice, materiality, and art direction).
   - *Hero & Editorial Layout Fork* (above-the-fold focal hierarchy, visual-evidence staging, and scanning cadence).
   - *Navigation & IA Paradigm Fork* (command-bar vs. rail-and-drawer vs. workspace-tabs mental model).
   - *Data-Dense Workflow Interaction Fork* (inline table editing vs. master-detail inspector vs. staged drawer flow).
   Specify the exact benchmark screen(s), core interactive task, and candidate count (3 prototypes by default; 2 prototypes strictly when testing a sharply bounded binary interaction paradigm while still deriving 3 conceptual territories in Phase 1).
2. **Freeze an Identical Realistic Content Fixture (`docs/exploration/shared-content-fixture.json`)**:
   Author one shared JSON data fixture containing authentic domain copy, real metric magnitudes, realistic long-string edge cases, empty-state messaging, and actionable error text. Zero placeholder filler copy is permitted. Every prototype MUST render this exact fixture so visual and interaction craft are evaluated cleanly without copy bias.
3. **Commit to the 100-Point Critique Rubric Upfront**:
   Record this scoring contract in `docs/exploration/fork-charter.md` prior to Phase 1:

| Rubric Dimension | Max Points | Objective Evaluation Criteria |
| :--- | :---: | :--- |
| **1. Brand Tension Fidelity** | `20` | Resolves the calibrated `70/30` Creative Tension and upholds ranked "Even Over" design principles under real UI constraints |
| **2. Category Differentiation & Anti-Slop** | `25` | Clears `audit_design_slop.py >= 80`, obeys the Category Ban List, and avoids training-prior template clichés |
| **3. Visual Hierarchy & Gestalt Craft** | `20` | Unambiguous pre-attentive focal point, disciplined modular typography, figure-ground separation, and rhythmic negative space |
| **4. Usability & Jakob's Law Balance** | `20` | Fast task completion, low extraneous cognitive load, ergonomic thumb/pointer reach, and preserved platform conventions where habit matters |
| **5. WCAG 2.2 AA & Engineering Feasibility** | `15` | `0` contrast failures (`check_color_contrast.py`), clean keyboard/ARIA operability, valid DTCG tokens, and realistic CWV performance |
| **Total** | **`100`** | Minimum winning floor: `>= 80/100` with zero deterministic script failures |

### Phase 0 Exit Criteria
- `docs/exploration/fork-charter.md` and `docs/exploration/shared-content-fixture.json` are locked with zero dummy text and an immutable 100-point rubric.

---

## Phase 1: Brand Immersion & 3 Orthogonal Creative Territories

Prevent pseudo-divergence by deriving all prototype candidates from first-principles brand immersion and cross-domain reference deconstruction.

- **Specialist Skill & Mandatory References**:
  - [`../../creative-direction-anti-slop/SKILL.md`](../../creative-direction-anti-slop/SKILL.md)
    - [`../../creative-direction-anti-slop/references/brand-immersion-and-cultural-study.md`](../../creative-direction-anti-slop/references/brand-immersion-and-cultural-study.md)
    - [`../../creative-direction-anti-slop/references/reference-research-and-deconstruction.md`](../../creative-direction-anti-slop/references/reference-research-and-deconstruction.md)
    - [`../../creative-direction-anti-slop/references/concept-derivation-and-originality.md`](../../creative-direction-anti-slop/references/concept-derivation-and-originality.md)
    - [`../../creative-direction-anti-slop/references/ai-slop-taxonomy-and-kill-list.md`](../../creative-direction-anti-slop/references/ai-slop-taxonomy-and-kill-list.md)
- **Canonical Templates**:
  - [`../../creative-direction-anti-slop/assets/brand-immersion-dossier.md`](../../creative-direction-anti-slop/assets/brand-immersion-dossier.md)
  - [`../../creative-direction-anti-slop/assets/reference-deconstruction-board.md`](../../creative-direction-anti-slop/assets/reference-deconstruction-board.md)
  - [`../../creative-direction-anti-slop/assets/creative-direction-territories.md`](../../creative-direction-anti-slop/assets/creative-direction-territories.md)

### Execution Steps
1. **Execute Brand Immersion & Cross-Domain Deconstruction**:
   Populate `docs/exploration/creative-direction/` with the Brand Immersion Dossier (including the 6-axis saturation audit across 5–8 competitors and Category Ban List) and Reference Deconstruction Board (`6–10` provenanced references with `>= 50%` non-software sources and `5/5` Plagiarism Firewall clearance).
2. **Enforce the Hard Orthogonality Matrix (`>= 4` of 6 Divergent Structural Axes)**:
   Define **Territory A**, **Territory B**, and **Territory C** in `docs/exploration/creative-direction/creative-direction-territories.md` and prove that every candidate pair diverges structurally across **at least 4 of the 6 canonical axes**:
   1. **Chromatic Temperature & Polarity**: Surface polarity, neutral undertone hue, chroma ceiling, and accent area ratio.
   2. **Typographic Pairing Tension**: Vox-ATypI classification contrast, modular scale ratio, optical tracking, and numeral styling.
   3. **Grid Cadence & Asymmetry**: Column splits, macro/micro density rhythm, structural rules vs. containers, and margin ratios.
   4. **Surface Materiality & Geometry**: Corner-radius cap, hairline borders vs. tonal stepping vs. subtle directional shadow.
   5. **Iconographic & Evidence Restraint**: Icon stroke geometry, product-evidence framing style, and ornamental limits.
   6. **Motion & Feedback Character**: Easing stiffness, transition choreography, and interaction disclosure pacing.
3. **Reject Pseudo-Divergence Immediately**:
   Any candidate set that keeps an identical wireframe skeleton and merely swaps accent hex codes, corner radii, or light/dark CSS variables fails Phase 1. Run a silhouette squint check: each prototype MUST read as a distinct structural system before moving to Phase 2.
4. **Verify Creative Lineage Deterministically**:
   ```bash
   python -B ../../creative-direction-anti-slop/scripts/audit_design_slop.py --check-lineage docs/exploration/creative-direction/
   ```

### Phase 1 Exit Criteria
- `audit_design_slop.py --check-lineage docs/exploration/creative-direction/` exits `0`.
- Orthogonality matrix verifies `>= 4/6` diverging structural axes between every pair of prototype directions with zero pseudo-divergence.

---

## Phase 2: Isolated Verified Token Sheets per Prototype

Every prototype MUST be judged on realistic, WCAG-verified craft rather than hasty raw hex overrides that distort visual comparison.

- **Specialist Skills & Mandatory References**:
  - [`../../visual-foundations-semiotics/SKILL.md`](../../visual-foundations-semiotics/SKILL.md)
    - [`../../visual-foundations-semiotics/references/color-theory-functional-contrast.md`](../../visual-foundations-semiotics/references/color-theory-functional-contrast.md)
    - [`../../visual-foundations-semiotics/references/editorial-typography-modular-scale.md`](../../visual-foundations-semiotics/references/editorial-typography-modular-scale.md)
    - [`../../visual-foundations-semiotics/references/grids-proportion-negative-space.md`](../../visual-foundations-semiotics/references/grids-proportion-negative-space.md)
    - [`../../visual-foundations-semiotics/references/elevation-borders-opacity-depth.md`](../../visual-foundations-semiotics/references/elevation-borders-opacity-depth.md)
  - [`../../design-tokens-architecture/SKILL.md`](../../design-tokens-architecture/SKILL.md)
    - [`../../design-tokens-architecture/references/w3c-dtcg-specification.md`](../../design-tokens-architecture/references/w3c-dtcg-specification.md)
    - [`../../design-tokens-architecture/references/three-tier-token-taxonomy.md`](../../design-tokens-architecture/references/three-tier-token-taxonomy.md)
    - [`../../design-tokens-architecture/references/multi-theme-and-modes.md`](../../design-tokens-architecture/references/multi-theme-and-modes.md)
- **Verification Scripts**:
  - [`../../visual-foundations-semiotics/scripts/generate_type_scale.py`](../../visual-foundations-semiotics/scripts/generate_type_scale.py)
  - [`../../visual-foundations-semiotics/scripts/check_color_contrast.py`](../../visual-foundations-semiotics/scripts/check_color_contrast.py)
  - [`../../design-tokens-architecture/scripts/validate_dtcg_tokens.py`](../../design-tokens-architecture/scripts/validate_dtcg_tokens.py)

### Execution Steps
1. **Author Isolated W3C DTCG Token Sheets**:
   Create one self-contained semantic token file per direction (`tokens/prototype-a.tokens.json`, `tokens/prototype-b.tokens.json`, `tokens/prototype-c.tokens.json`) compiled to strictly scoped CSS custom properties (`[data-prototype="a"]`, `[data-prototype="b"]`, `[data-prototype="c"]`) so zero variables leak across prototypes.
2. **Generate Per-Prototype Fluid Type Scales**:
   Match each prototype's ratio to its territory brief (for example, `1.200` compact operational scale vs. `1.333` editorial display scale):
   ```bash
   python -B ../../visual-foundations-semiotics/scripts/generate_type_scale.py --base 16 --ratio 1.200 --min-vw 375 --max-vw 1440 --format dtcg
   python -B ../../visual-foundations-semiotics/scripts/generate_type_scale.py --base 16 --ratio 1.333 --min-vw 375 --max-vw 1440 --format dtcg
   ```
3. **Verify Schema & Contrast Independently for Every Direction**:
   Execute both checks for every prototype (`a`, `b`, and `c` when building 3 candidates):
   ```bash
   python -B ../../design-tokens-architecture/scripts/validate_dtcg_tokens.py tokens/prototype-a.tokens.json
   python -B ../../visual-foundations-semiotics/scripts/check_color_contrast.py --palette tokens/prototype-a-contrast.json
   ```
   Repeat identically for `prototype-b` and `prototype-c`. No prototype enters Phase 3 with unresolved DTCG aliases or failing WCAG 2.2 AA (`4.5:1` text / `3.0:1` UI) or APCA contrast pairs.

### Phase 2 Exit Criteria
- Every prototype owns an isolated, verified W3C DTCG token sheet, fluid `clamp()` typography scale, and `100%` passing contrast matrix (`validate_dtcg_tokens.py` and `check_color_contrast.py` exit `0` for every candidate).

---

## Phase 3: Parallel Prototype Construction

Build live, interactive, isolated prototypes—never static mock screenshots—so reviewers test hierarchy, state resilience, ergonomics, and motion directly in the browser.

- **Specialist Skills & Mandatory References**:
  - [`../../information-architecture-patterns/SKILL.md`](../../information-architecture-patterns/SKILL.md)
    - [`../../information-architecture-patterns/references/navigation-and-layout-patterns.md`](../../information-architecture-patterns/references/navigation-and-layout-patterns.md)
    - [`../../information-architecture-patterns/references/screen-states-and-core-flows.md`](../../information-architecture-patterns/references/screen-states-and-core-flows.md)
    - [`../../information-architecture-patterns/references/forms-and-validation-patterns.md`](../../information-architecture-patterns/references/forms-and-validation-patterns.md)
  - [`../../interaction-ergonomics-ux-laws/SKILL.md`](../../interaction-ergonomics-ux-laws/SKILL.md)
    - [`../../interaction-ergonomics-ux-laws/references/laws-of-ux-complete.md`](../../interaction-ergonomics-ux-laws/references/laws-of-ux-complete.md)
    - [`../../interaction-ergonomics-ux-laws/references/ixd-microinteractions-motion.md`](../../interaction-ergonomics-ux-laws/references/ixd-microinteractions-motion.md)
    - [`../../interaction-ergonomics-ux-laws/references/digital-ergonomics-mobile-first.md`](../../interaction-ergonomics-ux-laws/references/digital-ergonomics-mobile-first.md)
  - [`../../ui-components-engineering/SKILL.md`](../../ui-components-engineering/SKILL.md)
    - [`../../ui-components-engineering/references/states-variants-and-api-design.md`](../../ui-components-engineering/references/states-variants-and-api-design.md)
  - [`../../accessibility-wcag-audit/SKILL.md`](../../accessibility-wcag-audit/SKILL.md)
    - [`../../accessibility-wcag-audit/references/wcag-2-2-complete-aa.md`](../../accessibility-wcag-audit/references/wcag-2-2-complete-aa.md)
    - [`../../accessibility-wcag-audit/references/wai-aria-and-keyboard-patterns.md`](../../accessibility-wcag-audit/references/wai-aria-and-keyboard-patterns.md)
  - [`../../behavioral-psychology-cro/SKILL.md`](../../behavioral-psychology-cro/SKILL.md)
    - [`../../behavioral-psychology-cro/references/neuromarketing-preattentive.md`](../../behavioral-psychology-cro/references/neuromarketing-preattentive.md)
    - [`../../behavioral-psychology-cro/references/cognitive-load-decision-fatigue.md`](../../behavioral-psychology-cro/references/cognitive-load-decision-fatigue.md)

### Mandatory Prototype Fidelity Floor
Every built prototype (`prototypes/prototype-a/`, `prototypes/prototype-b/`, `prototypes/prototype-c/`) MUST satisfy all five rules:
1. **Shared Fixture Parity**: Imports and renders identical domain data from `docs/exploration/shared-content-fixture.json`.
2. **4 Live Interactive Screen States**: Exposes an unobtrusive state switcher allowing live inspection of `ideal`, `empty`, `loading` (geometry-matched skeleton with zero CLS), and `error` (recoverable failure preserving input).
3. **Dual-Viewport Ergonomics**: Verified cleanly at **mobile (`375px`)** and **desktop (`1440px`)** with zero horizontal scroll, `>= 24x24px` (`>= 44x44px` mobile) interactive targets, and responsive navigation parity.
4. **Real Semantic Accessibility**: Native semantic landmarks, valid heading outline, visible `:focus-visible` indicator (`>= 3:1` contrast), working keyboard traversal (`Tab`, `Enter`, `Space`, `Escape`), and `@media (prefers-reduced-motion: reduce)` handling.
5. **Strict Style Isolation**: Zero hardcoded raw hex/px literals inside prototype views; consumes only its scoped `[data-prototype="<id>"]` token variables.

### Parallel Delegation Protocol (`desforge-mode` Subagents & `/swarm`)
When fanning out Prototype A, Prototype B, and Prototype C across parallel subagents or a coordinated `/swarm` board, obey [`../../desforge-mode/SKILL.md`](../../desforge-mode/SKILL.md) and [`../../desforge-mode/worker.md`](../../desforge-mode/worker.md):
1. **Mandatory Worker Contract Kickoff & Strict Disjoint Ownership**:
   Begin every delegated worker kickoff with line 1 instructing it to read [`../../desforge-mode/worker.md`](../../desforge-mode/worker.md) before anything else, and assign strictly non-overlapping paths:
   - **Worker A** owns exclusively `prototypes/prototype-a/` and `tokens/prototype-a*`.
   - **Worker B** owns exclusively `prototypes/prototype-b/` and `tokens/prototype-b*`.
   - **Worker C** owns exclusively `prototypes/prototype-c/` and `tokens/prototype-c*`.
   No worker may modify `docs/exploration/shared-content-fixture.json` or another worker's directory.
2. **Blind Divergence Guard (Zero Cross-Contamination)**:
   Brief each worker with `fork-charter.md`, `shared-content-fixture.json`, and ONLY its assigned territory profile from Phase 1. Workers MUST NOT read sibling prototype code during construction so directions remain genuinely orthogonal.
3. **Per-Worker Self-Verification & Structured Delivery**:
   Per [`../../desforge-mode/worker.md`](../../desforge-mode/worker.md), each worker runs `audit_design_slop.py`, `validate_dtcg_tokens.py`, and `check_color_contrast.py` on its owned directory and reports back under the exact five headings (`Goal`, `What Changed`, `Lineage / Craft Rationale`, `Verification Evidence`, `Open Tradeoffs`).
4. **Neutral Comparison Harness Assembly**:
   After all workers report clean gates, the coordinator wires a neutral switcher shell (`prototypes/index.html` or route frame) displaying each prototype at `375px` and `1440px` without injecting global styles that alter candidate appearance.

### Phase 3 Exit Criteria
- All 2–3 isolated prototypes run interactively at `375px` and `1440px` with identical fixture data, all 4 live screen states, keyboard operability, and zero cross-prototype CSS bleed.

---

## Phase 4: Deterministic Script Gating & Multi-Axis Critique

Audit every prototype identically with deterministic scripts first, then score all candidates honestly against the immutable Phase 0 rubric.

### Mandatory Cross-Prototype Verification Commands
Run all three scripts against EVERY candidate (`a`, `b`, and `c`):
```bash
# Prototype A deterministic verification
python -B ../../creative-direction-anti-slop/scripts/audit_design_slop.py prototypes/prototype-a/ tokens/prototype-a.tokens.json --min-score 80
python -B ../../visual-foundations-semiotics/scripts/check_color_contrast.py --palette tokens/prototype-a-contrast.json
python -B ../../design-tokens-architecture/scripts/validate_dtcg_tokens.py tokens/prototype-a.tokens.json

# Prototype B deterministic verification
python -B ../../creative-direction-anti-slop/scripts/audit_design_slop.py prototypes/prototype-b/ tokens/prototype-b.tokens.json --min-score 80
python -B ../../visual-foundations-semiotics/scripts/check_color_contrast.py --palette tokens/prototype-b-contrast.json
python -B ../../design-tokens-architecture/scripts/validate_dtcg_tokens.py tokens/prototype-b.tokens.json

# Prototype C deterministic verification (when building 3 prototypes)
python -B ../../creative-direction-anti-slop/scripts/audit_design_slop.py prototypes/prototype-c/ tokens/prototype-c.tokens.json --min-score 80
python -B ../../visual-foundations-semiotics/scripts/check_color_contrast.py --palette tokens/prototype-c-contrast.json
python -B ../../design-tokens-architecture/scripts/validate_dtcg_tokens.py tokens/prototype-c.tokens.json
```

### Comparative Critique Scorecard (`docs/exploration/prototype-critique-scorecard.md`)
Record side-by-side scores and candid trade-offs—never strawman non-winning candidates:

| Evaluation Metric / Rubric Axis | Max | Prototype A | Prototype B | Prototype C |
| :--- | :---: | :---: | :---: | :---: |
| `audit_design_slop.py` Originality Score (`>= 80`) | Gate | `<score>/100` | `<score>/100` | `<score>/100` |
| `check_color_contrast.py` & `validate_dtcg_tokens.py` | Gate | `PASS/FAIL` | `PASS/FAIL` | `PASS/FAIL` |
| Brand Tension Fidelity | `20` | `<pts>` | `<pts>` | `<pts>` |
| Category Differentiation & Anti-Slop | `25` | `<pts>` | `<pts>` | `<pts>` |
| Visual Hierarchy & Gestalt Craft | `20` | `<pts>` | `<pts>` | `<pts>` |
| Usability & Jakob's Law Balance | `20` | `<pts>` | `<pts>` | `<pts>` |
| WCAG 2.2 AA & Engineering Feasibility | `15` | `<pts>` | `<pts>` | `<pts>` |
| **Total Rubric Score** | **`100`** | **`<sum>`** | **`<sum>`** | **`<sum>`** |

For **each** prototype, document three mandatory prose blocks:
1. **Verified Strengths**: Concrete viewport (`375px` / `1440px`) and state (`ideal` / `empty` / `loading` / `error`) evidence showing where the direction excels.
2. **Concrete Failure Modes**: Specific edge cases where the direction strains (long strings, narrow mobile density, high-frequency scanning fatigue, or unfamiliar navigation affordance).
3. **Usability & Engineering Tradeoffs**: Maintenance cost, token complexity, motion overhead, and learning curve for returning users.

### Quantitative Tie-Breaker Gate (Optional)
If two candidates score within `<= 5` points on a high-traffic conversion fork and empirical live testing is considered, check statistical power before approving an experiment:
```bash
python -B ../../web-performance-analytics-ab/scripts/ab_sample_size.py \
  --baseline 0.04 \
  --mde 0.15 \
  --alpha 0.05 \
  --power 0.80 \
  --variants 2 \
  --daily-traffic 1800 \
  --min-cycles 2
```
If required runtime exceeds acceptable business cadence, decide deterministically from the rubric and qualitative user observation rather than running an underpowered test.

### Phase 4 Exit Criteria
- Deterministic scripts have run across all prototypes, `docs/exploration/prototype-critique-scorecard.md` scores every candidate transparently, and explicit strengths, failure modes, and tradeoffs are documented for all candidates.

---

## Phase 5: Winner Lock, Disciplined Synthesis & Throwaway Cleanup

Convert comparative learning into one coherent production thesis and remove abandoned exploration code cleanly.

### Execution Steps
1. **Lock the Winner or Execute Disciplined Non-Frankenstein Synthesis**:
   - **Pure Winner Lock**: Promote the winning territory intact when it dominates across rubric criteria.
   - **Disciplined Synthesis Rule**: You may adopt at most ONE isolated structural or ergonomic mechanism from a losing prototype ONLY if it strictly respects the winning territory's governing Creative Thesis, preserves chromatic/typographic/material unity, and re-passes `audit_design_slop.py` and `check_color_contrast.py`. Strictly prohibit "committee Frankenstein" compromises that blend competing type systems, mixed corner-radius grammars, or conflicting surface polarities.
2. **Archive Decision Record & Clean Up Throwaway Branches**:
   - Write `docs/exploration/decision-record.md` recording the winning territory, final scores, retired candidate summaries, and explicit rationale so rejected options are not re-litigated later.
   - Delete or cleanly remove all non-winning throwaway prototype code (`prototypes/`), demo harnesses, and unused `tokens/prototype-*.tokens.json` files from the active repository branch so exploratory code never leaks into production CSS or bundle graphs.
3. **Lock the Winning Concept-to-Token Decision Lineage**:
   Promote the selected direction's lineage into `docs/creative-direction/concept-to-token-lineage.md` (`Brand Truth -> Cross-Domain Structural Cue -> Academic Principle -> Winning Token/Code Architecture`) and verify cleanly:
   ```bash
   python -B ../../creative-direction-anti-slop/scripts/audit_design_slop.py --check-lineage docs/creative-direction/
   ```

---

## Downstream Playbook Handoff

With one coherent Creative Thesis and verified starter tokens locked, hand off directly into production execution:
- **Full 8-layer Design System**: Enter [`greenfield-brand-and-ds.md`](greenfield-brand-and-ds.md) at **Phase 2 (Visual Foundations)** or **Phase 3 (W3C DTCG Tokens)** with Phase 1.5 satisfied.
- **High-converting Landing Page**: Enter [`landing-page-cro-architecture.md`](landing-page-cro-architecture.md) at **Phase 2 (Behavioral Science)** with Phase 1.5 satisfied.
- **Existing Product Elevation**: Return to [`improve-and-redesign.md`](improve-and-redesign.md) at **Phase 3 (Visual Foundations & Token Refactoring)** with the Creative Direction Delta locked.
- **Production UI Component Engineering**: Enter [`component-spec-to-code.md`](component-spec-to-code.md) consuming the locked winning token architecture.

### Final Exploration Sign-Off Checklist
- [ ] Design fork, identical realistic content fixture (`shared-content-fixture.json`), and 100-point rubric locked before building.
- [ ] Phase 1 territories diverge across `>= 4/6` structural axes with zero pseudo-divergence and `audit_design_slop.py --check-lineage` exiting `0`.
- [ ] Every prototype ran on its own isolated, verified W3C DTCG token sheet, modular `clamp()` scale, and `100%` passing contrast matrix.
- [ ] All 2–3 prototypes demonstrated 4 live screen states (`ideal`, `empty`, `loading`, `error`) at `375px` and `1440px` viewports with real keyboard/ARIA accessibility.
- [ ] All prototypes passed deterministic gating and received candid, evidence-backed rubric scoring documenting strengths, failure modes, and tradeoffs.
- [ ] Winning thesis (or non-Frankenstein synthesis) locked in `docs/creative-direction/concept-to-token-lineage.md`, decision record archived, and throwaway prototype files removed cleanly.
