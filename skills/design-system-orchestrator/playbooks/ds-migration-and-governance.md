# Playbook: Design System Migration & Governance

> **Scope:** Migrate legacy user interfaces and ad-hoc stylesheets into a governed 8-layer Design System using a zero-downtime strangler-fig rollout, W3C DTCG token pipelines, RFC review gates, SemVer deprecation lifecycles, and adoption telemetry.
>
> **Orchestrator:** [`../SKILL.md`](../SKILL.md)

## When to Use This Playbook

Invoke this playbook when:
- Consolidating fragmented legacy CSS, inline styles, or multiple competing UI libraries into a single governed design system.
- Migrating hardcoded design values into a three-tier W3C DTCG token pipeline with multi-theme/mode support.
- Establishing scalable governance (RFCs, review gates, SemVer, deprecation policy, and adoption metrics) for a growing multi-squad organization.

## Prerequisites & Inputs

Before starting Phase 1, confirm:
- **Repository & Design File Access:** Read access to target frontend repositories (web/mobile) and Figma libraries to collect objective baseline metrics.
- **Executive & Engineering Sponsorship:** Agreed incremental migration budget (strangler-fig coexistence rather than a risky "big bang" rewrite).
- **Target Architecture:** 8-layer `desforge` architecture (Identity & Voice -> Visual Foundations -> W3C DTCG Tokens -> Brand Assets -> Interaction & Ergonomics -> IA & Patterns -> UI Components -> Governance & Telemetry).

## Phase-Gate Overview

| Phase | Focus Area | Primary Skills Loaded | Gate / Deliverable |
| :--- | :--- | :--- | :--- |
| **1** | Inventory & Coverage Baseline | `design-system-governance`, `visual-foundations-semiotics`, `accessibility-wcag-audit` | Legacy inventory & baseline scorecard |
| **2** | W3C DTCG Token Foundation & Pipeline | `design-tokens-architecture`, `visual-foundations-semiotics` | Validated DTCG JSON + Style Dictionary v4 outputs |
| **3** | Strangler-Fig Component Migration | `ui-components-engineering`, `accessibility-wcag-audit`, `web-performance-analytics-ab` | Parallel-compatible components + codemods + regression gates |
| **4** | Governance Model, RFCs & Review Gates | `design-system-governance` | Operating model charter + RFC template + PR gates |
| **5** | SemVer, Changelog & Deprecation Lifecycle | `design-system-governance`, `ui-components-engineering` | Breaking-change matrix + sunset policy |
| **6** | Documentation Portal & Adoption Telemetry | `design-system-governance`, `web-performance-analytics-ab` | Portal launch + quarterly health dashboard |

---

## Phase 1: Inventory & Coverage Baseline

**Skills & References:**
- [`../../design-system-governance/SKILL.md`](../../design-system-governance/SKILL.md)
  - [`../../design-system-governance/references/adoption-and-coverage-metrics.md`](../../design-system-governance/references/adoption-and-coverage-metrics.md)
- [`../../visual-foundations-semiotics/SKILL.md`](../../visual-foundations-semiotics/SKILL.md)
  - [`../../visual-foundations-semiotics/references/color-theory-functional-contrast.md`](../../visual-foundations-semiotics/references/color-theory-functional-contrast.md)
- [`../../accessibility-wcag-audit/SKILL.md`](../../accessibility-wcag-audit/SKILL.md)
  - [`../../accessibility-wcag-audit/references/wcag-2-2-complete-aa.md`](../../accessibility-wcag-audit/references/wcag-2-2-complete-aa.md)

### Execution Steps

1. **Conduct a Codebase & UI Surface Audit:**
   - Scan frontend repositories for unique hardcoded hex/RGB/HSL colors, font-size/line-height declarations, spacing/margin/padding literals, border-radius values, and z-index values.
   - Cluster duplicate components across product squads (e.g., 7 distinct button implementations, 4 modal libraries, 5 date pickers) and rank them by **reuse frequency × user-traffic impact**.
2. **Audit Design Tooling Debt (Figma):**
   - Measure current library **component detach rate** (target `< 5%`), unlinked local styles/variables, and design-to-code naming divergence.
3. **Establish the Accessibility & Performance Baseline:**
   - Run automated `axe-core` sweeps across core routes to record baseline WCAG 2.2 AA critical/serious violation counts.
   - Record baseline CSS/JS bundle size and Core Web Vitals (LCP, INP, CLS) so migration progress proves measurable improvement rather than regression.
4. **Publish the Baseline Scorecard:**
   Capture exact starting numbers for:
   - Unique hardcoded color/spacing/type literals.
   - Design system component adoption percentage (DS elements vs. total rendered interactive elements).
   - Figma detach rate.
   - Baseline `axe-core` violations per core route.

### Phase 1 Exit Criteria
- Quantified inventory of legacy visual drift, duplicate components, Figma detach rates, and accessibility defects is documented and agreed upon as the migration baseline.

---

## Phase 2: W3C DTCG Token Foundation & Pipeline Migration

**Skills & References:**
- [`../../design-tokens-architecture/SKILL.md`](../../design-tokens-architecture/SKILL.md)
  - [`../../design-tokens-architecture/references/w3c-dtcg-specification.md`](../../design-tokens-architecture/references/w3c-dtcg-specification.md)
  - [`../../design-tokens-architecture/references/three-tier-token-taxonomy.md`](../../design-tokens-architecture/references/three-tier-token-taxonomy.md)
  - [`../../design-tokens-architecture/references/multi-theme-and-modes.md`](../../design-tokens-architecture/references/multi-theme-and-modes.md)
  - [`../../design-tokens-architecture/references/design-to-code-pipelines.md`](../../design-tokens-architecture/references/design-to-code-pipelines.md)
- [`../../visual-foundations-semiotics/SKILL.md`](../../visual-foundations-semiotics/SKILL.md)
  - [`../../visual-foundations-semiotics/references/editorial-typography-modular-scale.md`](../../visual-foundations-semiotics/references/editorial-typography-modular-scale.md)

**Verification Scripts:**
- `../../design-tokens-architecture/scripts/validate_dtcg_tokens.py`
- `../../visual-foundations-semiotics/scripts/check_color_contrast.py`
- `../../visual-foundations-semiotics/scripts/generate_type_scale.py`

### Execution Steps

1. **Consolidate Legacy Values into Three-Tier W3C DTCG JSON:**
   - **Tier 1 — Primitives (`tokens/primitives/*.json`):** Perceptually uniform OKLCH color ramps, modular type scale (generated via `generate_type_scale.py`), 4px/8px spatial scale, radii, motion durations/easings.
   - **Tier 2 — Semantic (`tokens/semantic/*.json`):** Purpose-driven aliases (`color.surface.canvas`, `color.text.primary`, `color.action.primary.bg`, `color.border.subtle`, `color.status.danger.fg`) mapped per mode (`light`, `dark`, `high-contrast`).
   - **Tier 3 — Component (`tokens/components/*.json`):** Scoped overrides referencing only Tier 2 semantic tokens (`button.primary.bg` -> `{color.action.primary.bg}`).
2. **Validate Tokens & Contrast Deterministically:**
   - Run `python ../../design-tokens-architecture/scripts/validate_dtcg_tokens.py tokens/` in CI to enforce W3C DTCG schema compliance, valid `$type` values, and zero broken alias references.
   - Run `python ../../visual-foundations-semiotics/scripts/check_color_contrast.py` on all semantic foreground/background pairs across Light and Dark modes to guarantee WCAG 2.2 AA compliance before publishing.
3. **Build the Multi-Platform Style Dictionary v4 Pipeline:**
   - Configure Style Dictionary v4 to emit deterministic, versioned artifacts from the single DTCG source of truth:
     - **Web CSS:** Scoped CSS Custom Properties (`:root`, `[data-theme="dark"]`, `@media (forced-colors: active)`) and Tailwind CSS v4 `@theme` blocks.
     - **TypeScript/JS:** Typed token maps and CSS variable references.
     - **Mobile (when applicable):** SwiftUI `Color`/`Font` extensions (iOS) and Jetpack Compose / XML resources (Android).
4. **Introduce Legacy-to-Token Mapping Shims:**
   - Map legacy CSS variables or Sass variables to the new semantic CSS Custom Properties so existing pages inherit token governance immediately without breaking visual parity.
   - Enable lint rules (`stylelint-declaration-strict-value` / custom ESLint rules) blocking **new** hardcoded color, spacing, or typography literals in modified files.

### Phase 2 Exit Criteria
- Three-tier DTCG token files pass `validate_dtcg_tokens.py` and `check_color_contrast.py` in CI.
- Style Dictionary v4 outputs are published as a versioned package (`@org/design-tokens`) and legacy shim aliases are active.

---

## Phase 3: Strangler-Fig Component Migration & API Standardization

**Skills & References:**
- [`../../ui-components-engineering/SKILL.md`](../../ui-components-engineering/SKILL.md)
  - [`../../ui-components-engineering/references/component-taxonomy-and-anatomy.md`](../../ui-components-engineering/references/component-taxonomy-and-anatomy.md)
  - [`../../ui-components-engineering/references/states-variants-and-api-design.md`](../../ui-components-engineering/references/states-variants-and-api-design.md)
  - [`../../ui-components-engineering/references/storybook-testing-and-distribution.md`](../../ui-components-engineering/references/storybook-testing-and-distribution.md)
- [`../../accessibility-wcag-audit/SKILL.md`](../../accessibility-wcag-audit/SKILL.md)
- [`../../web-performance-analytics-ab/SKILL.md`](../../web-performance-analytics-ab/SKILL.md)

### Execution Steps

1. **Sequence Migration by Leverage (Strangler-Fig Order):**
   - **Wave 1 (High-Reuse Primitives):** `Button`, `Link`, `Input`, `Label`, `Checkbox`, `Radio`, `Switch`, `Badge`, `Spinner`, `Icon`. These account for 60–70% of UI surface area and unblock all composite work.
   - **Wave 2 (Core Composites & Overlays):** `TextField`, `Select`/`Combobox`, `Dialog`/`Modal`, `Drawer`, `Tabs`, `Toast`, `Tooltip`, `Popover`, `DropdownMenu`.
   - **Wave 3 (Complex Patterns):** `DataTable`, `DatePicker`, `Pagination`, `NavigationShell`, `FormWizard`.
   - For each component, execute [`component-spec-to-code.md`](component-spec-to-code.md) end-to-end so no legacy accessibility or token debt is carried forward.
2. **Operate a Controlled Parallel Compatibility Window:**
   - Scope new design system styles with explicit CSS layers (`@layer ds.tokens, ds.base, ds.components`) or prefixed class/data-attribute selectors so legacy and new components coexist safely on the same page without cascade collisions.
   - Never force a repo-wide flag-day cutover; migrate route-by-route or feature-by-feature behind feature flags when visual deltas are significant.
3. **Automate Repetitive Migration with Codemods:**
   - Author AST-based codemods (`jscodeshift` / `ts-morph`) for deterministic prop renames, import path rewrites, and legacy class-to-token replacements.
   - Track remaining legacy imports via automated CI inventory checks (ratcheting rule: legacy import count may only decrease or stay flat, never increase).
4. **Enforce Visual Parity, Accessibility & Performance Gates:**
   - Every migrated route must pass visual regression diffs (Playwright / Chromatic), `axe-core` (0 new violations, net reduction vs. Phase 1 baseline), and Core Web Vitals checks (`CLS <= 0.1`, `INP <= 200ms`, zero bundle bloat from duplicate libraries).

### Phase 3 Exit Criteria
- Wave 1 primitives and target legacy routes are migrated with zero cascade regressions, passing visual/a11y gates, and ratcheting CI rules preventing legacy re-introduction.

---

## Phase 4: Governance Model, RFC Workflow & Review Gates

**Skills & References:**
- [`../../design-system-governance/SKILL.md`](../../design-system-governance/SKILL.md)
  - [`../../design-system-governance/references/versioning-contribution-deprecation.md`](../../design-system-governance/references/versioning-contribution-deprecation.md)

### Execution Steps

1. **Select and Charter the Operating Governance Model:**

| Model | Best Fit | Core Trade-Off |
| :--- | :--- | :--- |
| **Centralized** | Early-stage DS or strict regulatory consistency (< 5 product squads). | High visual/API cohesion; risks becoming a delivery bottleneck at scale. |
| **Federated** | Mature organizations with strong guild culture and experienced contributors. | High contribution velocity; risks API drift without strict review gates. |
| **Hybrid (Recommended Default)** | Scaling organizations (5+ squads): a small Core DS team owns architecture, tokens, tooling, and final review, while product squads contribute components via RFCs. | Balances velocity with architectural integrity. |

2. **Establish the Lightweight RFC Workflow:**
   - **Trigger Criteria:** Net-new component, new semantic token category, breaking API/visual change, or new runtime dependency.
   - **RFC Structure:** Problem & reuse evidence (2+ product surfaces), proposed anatomy & TypeScript API, token bindings, WAI-ARIA keyboard contract, migration/backwards-compatibility plan, and explicit non-goals.
   - **Time-Boxed SLA:** Core maintainers respond within 2 business days; RFC decision reached within 5 business days to prevent teams from forking locally out of frustration.
3. **Enforce the Three-Gate Pull Request Checklist:**
   Every design system PR must clear three independent gates before merge:
   - **Gate 1 — Design Critique:** Visual fidelity, token alignment, Light/Dark/High-Contrast parity, responsive/RTL behavior, and microcopy clarity.
   - **Gate 2 — Code & Architecture Review:** Strict TypeScript API ergonomics, composition patterns, zero hardcoded tokens, SSR safety, tree-shaking, and bundle budget.
   - **Gate 3 — Accessibility & Quality Gate:** Passing Storybook `play` tests, Testing Library specs, `axe-core` (0 violations), keyboard-only navigation sign-off, and visual regression approval.

### Phase 4 Exit Criteria
- Governance charter, operating model, RFC template with SLAs, and automated 3-gate PR template are active in the repository.

---

## Phase 5: SemVer, Changelog & Deprecation Lifecycle

**Skills & References:**
- [`../../design-system-governance/SKILL.md`](../../design-system-governance/SKILL.md)
  - [`../../design-system-governance/references/versioning-contribution-deprecation.md`](../../design-system-governance/references/versioning-contribution-deprecation.md)
- [`../../ui-components-engineering/SKILL.md`](../../ui-components-engineering/SKILL.md)

### Execution Steps

1. **Codify the Design System SemVer Breaking-Change Taxonomy:**

| Change Type | `PATCH` (`0.0.X`) | `MINOR` (`0.X.0`) | `MAJOR` (`X.0.0`) |
| :--- | :--- | :--- | :--- |
| **Tokens** | Contrast bug fix preserving intent | New semantic/component token or mode | Renamed/removed token or changed value scale |
| **Component API** | Internal refactor, bug fix | Additive optional prop, new variant, new component | Removed/renamed prop, narrowed type, changed default behavior |
| **Visual / Layout** | Sub-pixel alignment or state bug fix | Opt-in visual variant | Default spacing/size change causing consumer layout shifts |
| **Accessibility** | Adding missing ARIA/keyboard support | Enhanced screen reader announcements | Changed landmark/focus behavior breaking consumer assertions |

2. **Execute the 4-Stage Deprecation & Sunset Lifecycle:**
   - **Stage 1 — Announce & Soft-Deprecate (`MINOR` release):** Mark legacy component/prop/token with `@deprecated` JSDoc tags, dev-only `console.warn` (throttled once per session), and portal deprecation banner pointing to the replacement.
   - **Stage 2 — Migration Tooling:** Publish a side-by-side migration guide and runnable codemod (`npx @org/ds-codemod <transform>`) before requesting squad adoption.
   - **Stage 3 — Sunset Window:** Maintain the deprecated surface for an explicit, communicated window (typically 1–2 quarters or 2 minor cycles) while tracking remaining consumers via adoption telemetry.
   - **Stage 4 — Removal (`MAJOR` release):** Remove deprecated code only after consumer usage drops below the agreed sunset threshold (or remaining stragglers have approved migration PRs).
3. **Automate Changelogs & Release Notes:**
   Use Changesets (or Conventional Commits) to generate structured changelogs separating **Breaking Changes (with migration links)**, **Features**, **Accessibility Improvements**, and **Bug Fixes**.

### Phase 5 Exit Criteria
- SemVer taxonomy, 4-stage deprecation lifecycle, automated changeset workflow, and codemod distribution process are documented and enforced.

---

## Phase 6: Documentation Portal & Adoption Telemetry

**Skills & References:**
- [`../../design-system-governance/SKILL.md`](../../design-system-governance/SKILL.md)
  - [`../../design-system-governance/references/documentation-portal-architecture.md`](../../design-system-governance/references/documentation-portal-architecture.md)
  - [`../../design-system-governance/references/adoption-and-coverage-metrics.md`](../../design-system-governance/references/adoption-and-coverage-metrics.md)
- [`../../web-performance-analytics-ab/SKILL.md`](../../web-performance-analytics-ab/SKILL.md)
  - [`../../web-performance-analytics-ab/references/privacy-first-behavioral-analytics.md`](../../web-performance-analytics-ab/references/privacy-first-behavioral-analytics.md)

### Execution Steps

1. **Launch the Canonical Documentation Portal:**
   Structure the single source of truth around four top-level pillars:
   - **Foundations:** Brand principles, typography scale, OKLCH color system, grid/spacing, elevation, iconography, and voice/tone.
   - **Tokens:** Interactive searchable token catalog with Light/Dark previews and platform output snippets (CSS, Tailwind v4, Swift, Compose).
   - **Components & Patterns:** Live Storybook CSF3 embeds, 10-state behavior, WAI-ARIA keyboard contracts, Do/Don't microcopy examples, and auto-generated TypeScript API tables.
   - **Governance & Migration:** RFC workflow, contribution guide, SemVer changelog, deprecation tracker, and codemod instructions.
2. **Instrument Objective Adoption & Health Telemetry:**
   Avoid vanity metrics (such as raw npm downloads). Measure actionable system health via CI static analysis and Figma analytics:
   - **Code Adoption Rate (%):** $\frac{\text{DS component imports}}{\text{DS component imports} + \text{legacy/custom UI imports}}$ per product repository.
   - **Token Coverage Rate (%):** Percentage of CSS declarations referencing semantic/component tokens vs. raw hardcoded literals.
   - **Figma Detach Rate (%):** Percentage of library instances detached per release cycle (target `< 5%`; spikes signal missing variants or overly rigid components).
   - **Accessibility Defect Rate:** Open WCAG 2.2 AA violations across DS-backed routes vs. legacy routes (target: 0 in DS-backed components).
   - **Contribution & Support Velocity:** Median RFC turnaround time, PR review SLA adherence, and ratio of external squad contributions to core team commits.
3. **Establish the Quarterly Design System Health Review:**
   - Review dashboard trends with design and engineering leadership every quarter.
   - Retire unused variants, promote high-demand local patterns via RFCs, and schedule sunset dates for legacy surfaces that have crossed `< 5%` remaining usage.

### Final Migration & Governance Sign-Off Checklist
- [ ] Phase 1 baseline scorecard recorded (hardcoded literals, duplicate components, detach rate, a11y defects).
- [ ] Three-tier W3C DTCG tokens validated via `validate_dtcg_tokens.py` and `check_color_contrast.py` with Style Dictionary v4 outputs live.
- [ ] Strangler-fig component migration active with CSS layer isolation, codemods, and CI ratcheting rules.
- [ ] Governance operating model, RFC workflow with SLAs, and 3-gate PR review checklist enforced.
- [ ] SemVer breaking-change matrix and 4-stage deprecation/sunset lifecycle published.
- [ ] Documentation portal live with automated adoption, token coverage, detach rate, and accessibility telemetry reviewed quarterly.
