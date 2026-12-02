---
name: design-system-governance
description: Layer 8 Governance, Documentation, and Operations specialist for desforge. Architects single-source-of-truth documentation portals mapped to the Diátaxis Framework and a canonical 10-section component documentation standard; enforces SemVer 2.0.0 across code API, W3C DTCG tokens, and visual layout behavior with Keep a Changelog and Changesets workflows; establishes Nathan Curtis team governance models (Centralized, Federated, Hybrid), 6-stage RFC lifecycles, 3-gate contribution review pipelines, and deprecation policies with automated AST codemods; instruments quantitative adoption, token coverage, Figma detach rate, velocity ROI, accessibility regression, and ecosystem health metrics with Goodhart's Law countermeasures. Invoke when building or auditing design system docs, versioning policies, RFCs, contribution models, deprecations, codemods, or adoption telemetry.
license: MIT
metadata:
  layer: "Layer 8: Governance, Documentation & Operations"
  disciplines: "Design System Governance, Versioning & Adoption Metrics"
  version: "1.0.0"
---

# Design System Governance (`design-system-governance`)

## 1. Role & Scope

`design-system-governance` owns **Layer 8: Governance, Documentation & Operations** of the `desforge` design system architecture. A design system without operational governance degrades into an unmaintained component dump within two quarters. This skill turns visual foundations, W3C DTCG tokens, accessible UI components, and quality gates into a **living, versioned, measurable internal product** that scales across multiple engineering and design teams.

It covers three operational pillars:

1. **Documentation Portal Architecture**: Information architecture aligned to the **Diátaxis Framework** (Tutorials, How-To Guides, Reference, Explanation) across all 8 Design System layers, anchored by the **Canonical 10-Section Component Documentation Standard** and automated single-source-of-truth CI pipelines that eliminate Figma-vs-Code-vs-Docs drift.
2. **Versioning, Contribution & Deprecation Operations**: Three-dimensional **Semantic Versioning (SemVer 2.0.0)** across Code API, Design Tokens, and Visual/Layout behavior; **Keep a Changelog** and **Changesets** automated release pipelines; **Nathan Curtis** operating models (Centralized, Federated, Hybrid); the **System-Fit Decision Tree** and **6-stage RFC Lifecycle**; the **3-Gate Contribution Review Pipeline** (Design Critique, Engineering Review, Accessibility Release Gate); and zero-surprise **Deprecation & AST Codemod** migration engineering.
3. **Adoption, Coverage & Health Telemetry**: Six quantitative metric families—Code Adoption Rate, Design Token Coverage, Figma Library Detach Rate, Delivery Velocity ROI, Accessibility Regression Rate, and Ecosystem Health SLAs—backed by concrete AST/Stylelint instrumentation blueprints and **Goodhart's Law countermeasures**.

---

## 2. Non-Negotiable Constraints

1. **Single Source of Truth Over Manual Docs**: Component props, W3C DTCG token tables, interactive states, and version badges MUST be generated or live-rendered from source code and token JSON in CI—never hand-copied into static wiki pages or static screenshots.
2. **Three-Dimensional SemVer Discipline**: Breaking changes in TypeScript APIs, W3C DTCG token keys/types, OR visual bounding-box geometry MUST trigger a **MAJOR** bump accompanied by a migration guide and automated codemod whenever structurally transformable.
3. **Rule of Three for Core System Inclusion**: Proposals enter Core DS only when validated across **3 or more distinct product teams** or when they represent a universal accessibility, legal, or brand primitive. Single-team features remain product-local or domain recipes.
4. **Mandatory 3-Gate Release Bar**: No component, variant, or token ships to `stable` without passing Gate 1 (Design Critique & Figma parity), Gate 2 (Engineering API, zero hardcoded styles, test pyramid, bundle budget), and Gate 3 (Accessibility Release Gate: zero `axe-core` critical/serious violations plus manual keyboard and screen-reader sign-off).
5. **No Surprise Removals**: Every deprecation MUST carry `@deprecated` JSDoc annotations, DTCG `$deprecated` metadata, deduplicated dev-mode console warnings linking to a published migration guide, and a minimum **1–2 major release / 6-month sunset window**, with removal gated on `< 1%` remaining consumer usage.
6. **Metrics Serve Product Outcomes, Never Vanity**: Never set team bonuses or performance reviews directly on raw adoption percentages without pairing quality, detach rate, and CSAT guardrails (Goodhart's Law protection).
7. **Mandatory Leaf-Reference Reading**: Read the exact reference manual(s) in Section 4 before designing portal IA, drafting RFCs, cutting releases, writing deprecation plans, or instrumenting adoption telemetry.

---

## 3. Step-by-Step Execution Workflow

Execute Layer 8 governance, documentation, and operations work in six deterministic stages:

### Step 1: Diagnose Organizational Maturity & Operating Model
Assess headcount, product-team count, repository topology (monorepo vs. polyrepo), and current failure modes (high Figma detach rate, stalled PRs, version fragmentation, undocumented overrides). Read `references/versioning-contribution-deprecation.md` to select the right Nathan Curtis operating model (**Centralized**, **Federated**, or **Hybrid Core + Guild**) and establish the RACI matrix.

### Step 2: Architect the Documentation Portal & 10-Section Standard
Read `references/documentation-portal-architecture.md`. Map portal navigation to the four **Diátaxis** quadrants across all 8 DS layers, enforce the **Canonical 10-Section Component Documentation Standard**, and wire CI extraction (`react-docgen-typescript`, Storybook CSF3 embeds, W3C DTCG JSON token tables, broken-link checks). Author component docs using `assets/COMPONENT_DOC_TEMPLATE.md`.

### Step 3: Establish RFC Intake & 3-Gate Contribution Pipeline
Apply the **System-Fit Decision Tree** (Core DS vs. Domain Recipe vs. Product-Local) from `references/versioning-contribution-deprecation.md`. Route eligible proposals through the 6-stage RFC lifecycle (Draft -> Triage -> Design Critique -> Engineering Architecture -> Accessibility Review -> Ratify/Reject) using `assets/RFC_TEMPLATE.md`, and enforce all three release gates in CI and PR templates.

### Step 4: Enforce 3D SemVer, Changelogs & Release Automation
Configure **Changesets** (or equivalent automated release PR tooling) with explicit **MAJOR / MINOR / PATCH** classification across Code API, Design Tokens, and Visual/Layout behavior. Publish every release using `assets/CHANGELOG_TEMPLATE.md` with dedicated `Added`, `Changed`, `Deprecated`, `Removed`, `Fixed`, `Security`, and `Accessibility` sections plus an explicit upgrade checklist.

### Step 5: Execute Deprecation & Automated Codemod Migrations
Before retiring any component, prop, or token, publish a migration guide using `assets/DEPRECATION_GUIDE_TEMPLATE.md`. Add `@deprecated` JSDoc / DTCG `$deprecated` metadata, emit non-spammy dev-only runtime warnings pointing to the guide, ship a tested `jscodeshift` or `ts-morph` codemod, and monitor consumer usage telemetry until remaining instances drop below `1%`.

### Step 6: Instrument Adoption, Coverage & Ecosystem Health Telemetry
Read `references/adoption-and-coverage-metrics.md`. Deploy the React/JSX AST adoption scanner, Stylelint hardcoded-style debt rules, Figma Library Analytics detach-rate polling, SemVer version-lag tracking, accessibility regression gates, and quarterly CSAT surveys. Pair every volume metric with a quality counter-metric to neutralize Goodhart's Law.

---

## 4. Reference Routing Matrix (Mandatory Leaf Reading)

| Task / Trigger Scenario | Mandatory Reference to Read First | Core Frameworks & Outputs |
| :--- | :--- | :--- |
| Designing a design system docs site, portal IA, component doc pages, or CI doc-sync pipelines | `references/documentation-portal-architecture.md` | Diátaxis Framework (4 quadrants across 8 DS layers), Canonical 10-Section Component Doc Standard, Single-Source-of-Truth CI automation, drift prevention |
| Defining SemVer rules, changelogs, team governance models, RFC lifecycles, PR gates, or deprecations/codemods | `references/versioning-contribution-deprecation.md` | 3D SemVer 2.0.0 matrix (API/Tokens/Visual), Keep a Changelog + Changesets, Nathan Curtis Team Models & RACI, System-Fit Tree, 6-stage RFC flow, 3-Gate Pipeline, `jscodeshift`/`ts-morph` codemods |
| Measuring DS adoption, token coverage, Figma detach rate, velocity ROI, a11y defects, or health SLAs | `references/adoption-and-coverage-metrics.md` | 6 Quantitative Metric Families with exact formulas & thresholds, AST Adoption Scanner (TypeScript), Stylelint token-enforcement rules, Goodhart's Law countermeasures |

---

## 5. Production Governance Assets & Templates

| Artifact | File Path | Operational Role |
| :--- | :--- | :--- |
| **Design System RFC Template** | `assets/RFC_TEMPLATE.md` | Standardized proposal contract covering problem statement, 3-team reuse evidence, anatomy, token/API/a11y impact, alternatives, migration plan, and 3-gate sign-off. |
| **10-Section Component Doc Template** | `assets/COMPONENT_DOC_TEMPLATE.md` | Production documentation portal blueprint enforcing all 10 canonical component sections with automated API/token table slots and WCAG keyboard specs. |
| **SemVer DS Changelog Template** | `assets/CHANGELOG_TEMPLATE.md` | Keep a Changelog release template separating API, Design Token, Visual/Layout, Security, and Accessibility impacts with a consumer upgrade checklist. |
| **Deprecation & Migration Guide Template** | `assets/DEPRECATION_GUIDE_TEMPLATE.md` | Sunset contract containing deprecation/removal dates, before/after code and token diffs, executable codemod CLI commands, and post-migration verification checks. |

---

## 6. Verification Checklist

Before declaring any Layer 8 governance, documentation, release, or telemetry deliverable complete, verify every gate:

- [ ] **Diátaxis & 10-Section Completeness**: Documentation portal separates Tutorials, How-To Guides, Reference, and Explanation; every `stable` component page satisfies all 10 canonical sections with live-rendered previews and automated props/token tables.
- [ ] **3D SemVer Accuracy**: Release classification explicitly evaluates Code API, W3C DTCG Token surface, and Visual/Layout bounding-box impacts; any breaking shift is classified **MAJOR**.
- [ ] **Governance & RFC Clarity**: Operating model (Centralized, Federated, or Hybrid), RACI owners, System-Fit threshold (Rule of 3+), and 3-Gate PR review criteria are unambiguously documented.
- [ ] **Safe Deprecation Path**: Every deprecated API or token includes `@deprecated` / `$deprecated` metadata, a migration guide from `assets/DEPRECATION_GUIDE_TEMPLATE.md`, a minimum sunset window (`>= 1–2` majors / 6 months), and an executable AST codemod where applicable.
- [ ] **Measurable & Game-Resistant Telemetry**: All adoption, token coverage, detach rate, velocity, a11y, and SLA metrics define exact formulas, automated data sources, healthy/warning/critical thresholds, and Goodhart's Law guardrails.
- [ ] **Zero Placeholders & Cross-Layer Parity**: All templates, specs, and portal docs contain concrete, verifiable criteria aligned with Layer 3 tokens, Layer 6 components, and Layer 7 WCAG 2.2 AA standards.

---

## 7. Definition of Done

A `design-system-governance` task is **Done** only when:

1. All applicable `references/*.md` manuals were consulted before producing policies, portal architectures, RFCs, changelogs, deprecation plans, or telemetry instrumentation.
2. Every produced governance artifact uses or adheres to the production schemas in `assets/` (`RFC_TEMPLATE.md`, `COMPONENT_DOC_TEMPLATE.md`, `CHANGELOG_TEMPLATE.md`, `DEPRECATION_GUIDE_TEMPLATE.md`) with zero placeholders.
3. Automation hooks (doc extraction, Changesets/SemVer checks, AST adoption scanning, Stylelint token rules, or codemod verification) are explicitly specified so governance scales through engineering tooling rather than manual policing.
