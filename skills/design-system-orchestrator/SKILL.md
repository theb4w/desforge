---
name: design-system-orchestrator
description: End-to-end orchestrator for the desforge design systems and UI engineering suite, pairing seamlessly with /desforge-mode across 8 design system layers, 8 structured playbooks, and 14 specialist skills. Enforces anti-AI-slop research-first brand study, cross-domain reference deconstruction, and original creative direction before visual foundations, W3C DTCG tokens, accessible components, CRO architectures, incremental redesigns, exploratory prototypes, and verifiable engineering specifications. Invoke for brand research and creative direction, greenfield brand or design systems, landing page CRO, UI/UX/WCAG/anti-slop audits, product redesigns, interactive design prototypes, component spec-to-code, or design system migration and governance.
license: MIT
metadata:
  layer: "Cross-Layer Orchestration (Layers 1-8)"
  disciplines: "End-to-End Design Systems Architecture, Research-First Creative Direction, Multi-Discipline Routing, Verification Gating"
  version: "1.2.0"
---

# Design System Orchestrator (`desforge`)

## 1. Role & Scope

`design-system-orchestrator` is the multi-layer routing and playbook engine of `desforge`, pairing seamlessly with [`../desforge-mode/SKILL.md`](../desforge-mode/SKILL.md) (`/desforge-mode`) as the default single-entry operating loop. While `/desforge-mode` runs intake, workflow-status locking, phase gating, and delegated subagent discipline via [`../desforge-mode/worker.md`](../desforge-mode/worker.md), `design-system-orchestrator` owns the 8 playbooks, 14-specialist routing matrix, verification gates, and engineering handoff contract.

Its mandate is to convert product goals into original, deterministic, accessible engineering deliverables—never generic LLM template slop—coordinating 14 specialist skills across all 8 Design System Layers plus Behavioral Science & CRO, WCAG 2.2 AA Accessibility, Web Performance & A/B Experimentation, and Trust/Privacy/LGPD Engineering.

---

## 2. Non-Negotiable Constraints

1. **Anti-Prior Creative Derivation (Zero AI Slop)**: Never design from default LLM priors (Inter-only stacks, unmotivated indigo/purple gradients, decorative glassmorphism, 3-column icon grids, generic bento layouts, or hollow buzzwords). Before visuals, tokens, layouts, or copy for any brand, redesign, prototype, or landing page, execute `../creative-direction-anti-slop/SKILL.md`—producing a Brand Immersion Dossier, Category Cliché Ban List, Cross-Domain Reference Deconstruction (`>= 50%` non-SaaS), 3 orthogonal Creative Territories (`>= 4` axes), and Concept-to-Token Lineage verified by `audit_design_slop.py`.
2. **Mandatory Leaf-Reference Reading**: Never apply a discipline from memory. Read the specialist's `SKILL.md` and every required `references/*.md` file listed in the active playbook before authoring artifacts.
3. **Deterministic Verification Gate**: Never mark a task complete without running all applicable Section 6 verification scripts and passing every exit criterion.
4. **Zero Dark Patterns & Zero Sludge**: Every conversion, onboarding, consent, and retention flow must clear `trust-privacy-lgpd-engineering` (zero confirmshaming, roach motels, hidden costs, fake urgency, or asymmetric consent friction).
5. **WCAG 2.2 AA Floor**: Every color pair, focus state, target size (`>= 24x24` CSS px minimum; `44x44` recommended on touch), keyboard pattern, and ARIA contract must pass WCAG 2.2 AA.
6. **Engineering-Grade Deliverables Only**: Output copy-paste-ready artifacts (dossiers, W3C DTCG JSON, CSS custom properties, TypeScript component contracts, Storybook CSF3 stories, telemetry schemas, severity-ranked remediation patches)—never unverified prose.
7. **Strict Scope Discipline**: Load only the playbook and specialist skills required for the active workflow status under the 3-tier Progressive Disclosure contract.

---

## 3. Step-by-Step Orchestration Workflow

### Step 1: Intake & Context Lock
Confirm the minimum viable brief before routing:
- **Workflow status**: Discover, Create, Convert, Audit, Improve / Redesign, Prototype, Build, or Migrate / Govern.
- **Product & audience context**: domain, primary user jobs (JTBD), platforms (web, mobile web, native, multi-brand), and jurisdiction (LGPD, GDPR).
- **Technical stack & constraints**: UI framework, styling engine, existing tokens or legacy CSS, and performance/accessibility budgets.

### Step 2: Intent Classification & Playbook Selection
Match the request 1:1 to one of the 8 playbooks in Section 4. When a request spans multiple statuses (for example, Discover + Create + Convert), chain the playbooks sequentially and state the execution order upfront.

### Step 3: Specialist Delegation & Mandatory Reference Reading
For each phase in the selected playbook:
1. Open `../<skill-name>/SKILL.md` and read every `../<skill-name>/references/*.md` file mandated by that phase.
2. Check `../<skill-name>/assets/` for templates, checklists, or schemas.
3. When delegating scoped or parallel work under `/desforge-mode`, attach [`../desforge-mode/worker.md`](../desforge-mode/worker.md) with exact specialist paths and verification commands.

### Step 4: Production Artifact Synthesis
Synthesize artifacts in layer order so every visual, token, layout, and verbal decision traces upward to the locked Creative Thesis and Concept-to-Token Lineage, and components consume semantic tokens exclusively (zero raw hex or pixel literals).

### Step 5: Deterministic Verification Gate
Run every applicable Python verification script (Section 6). Fix all lineage gaps, slop findings, contrast failures, invalid DTCG schemas, underpowered A/B plans, or structural errors before continuing.

### Step 6: Engineering Handoff Package
Deliver the structured handoff package required by Section 7.

---

## 4. Intent-to-Playbook Routing Matrix

Read the matched playbook in full before executing Phase 1. Each playbook maps 1:1 to a `/desforge-mode` workflow status.

| Workflow Status | User Intent / Request Pattern | Playbook Path | Primary Outcome |
| :--- | :--- | :--- | :--- |
| **Discover** | Brand immersion, cross-domain research, creative direction, or escaping AI-slop aesthetics | `playbooks/brand-research-to-creative-direction.md` | Immersion dossier, cliché ban list, 6-axis cross-domain references (`>= 50%` non-SaaS), 3 orthogonal territories (`>= 4` axes), locked thesis, and verified concept-to-token lineage |
| **Create** | New product, rebrand, or greenfield design system | `playbooks/greenfield-brand-and-ds.md` | Full 8-layer design system: positioning, anti-slop direction gate, visual foundations, W3C DTCG tokens, brand assets, IA, core components, CWV/LGPD baselines, and governance |
| **Convert** | High-converting landing page, launch page, or funnel optimization | `playbooks/landing-page-cro-architecture.md` | Ethical, original, WCAG 2.2 AA, CWV-compliant landing page with UVP, anti-slop direction, direct-response copy, token styling, telemetry schema, and A/B test brief |
| **Audit** | Auditing an existing app, page, or design system for UX/UI/a11y/CRO/slop defects | `playbooks/ui-ux-full-audit.md` | Severity-ranked 25-discipline audit (HCI, AI slop, WCAG 2.2 AA, CWV, behavioral friction, dark patterns, token drift) with concrete remediation patches |
| **Improve / Redesign** | Upgrading an existing product, flow, or visual language without breaking brand equity or user habits | `playbooks/improve-and-redesign.md` | Baseline diagnostic, preserve-vs-replace equity ledger, anti-slop visual/ergonomic refresh, token-aligned patches, WCAG 2.2 AA & CWV remediation, and non-regression checks |
| **Prototype** | Rapid multi-direction visual exploration, concept validation, or interactive prototyping before production lock | `playbooks/design-exploration-prototype.md` | Research-grounded concept exploration, divergent interactive prototypes on verified contrast/type baselines, ergonomic flow validation, and stakeholder critique matrix |
| **Build** | Turning a Figma spec, wireframe, or RFC into production UI components | `playbooks/component-spec-to-code.md` | Token-bound component architecture, TypeScript API contract, full state matrix, WAI-ARIA APG keyboard implementation, Storybook CSF3 stories, and visual/a11y tests |
| **Migrate / Govern** | Migrating legacy UI, consolidating multi-brand themes, or scaling governance | `playbooks/ds-migration-and-governance.md` | Phased token/component migration plan, codemod strategy, SemVer deprecation policy, contribution RFC workflow, and adoption/coverage telemetry |

---

## 5. 14-Specialist Skill Routing Index

All paths are relative to `skills/`.

| Specialist Skill Folder | Layer | Core Disciplines & Activation Triggers |
| :--- | :--- | :--- |
| `brand-strategy-positioning` | Layer 1 | Brand architecture, design principles, CXL UVP, JTBD switch forces |
| `creative-direction-anti-slop` | Layer 1–2 Bridge | Brand immersion, saturation audit & cliché ban lists, 6-axis cross-domain references (`>= 50%` non-SaaS), 3 territories (`>= 4` axes), concept-to-token lineage, slop kill-list |
| `content-ux-writing-copy` | Layer 1 | Brand voice/tone matrices, direct-response copy (PAS, AIDA, StoryBrand), Baymard microcopy, visual storytelling, anti-copy-slop |
| `visual-foundations-semiotics` | Layer 2 | Visual language, semiotics & Gestalt laws, editorial typography & modular scales, OKLCH color & contrast, grids/negative space, elevation/depth |
| `design-tokens-architecture` | Layer 3 | W3C DTCG spec, 3-tier taxonomy (primitive -> semantic -> component), multi-theme/mode switching, Style Dictionary & CI pipelines |
| `brand-assets-visual-systems` | Layer 4 | Logo grids, SVG iconography, illustration & DataViz systems, photography art direction, sonic & haptic feedback |
| `interaction-ergonomics-ux-laws` | Layer 5 | Laws of UX (Fitts, Hick, Jakob, Doherty, Miller, Zeigarnik, Peak-End), HCI heuristics, microinteractions/motion, thumb-zone ergonomics |
| `information-architecture-patterns` | Layer 6 | Mental models & IA taxonomy, navigation/layout patterns, forms & inline validation, screen states (empty, loading, error, partial, offline) |
| `ui-components-engineering` | Layer 7 | Component taxonomy/anatomy, state/variant/prop TypeScript APIs, Storybook CSF3 stories, visual regression & NPM distribution |
| `design-system-governance` | Layer 8 | Docs portal architecture, SemVer versioning, RFC contribution & deprecation lifecycles, adoption/coverage & drift metrics |
| `behavioral-psychology-cro` | Cross-Layer | Pre-attentive saliency, SDT, cognitive biases, ethical nudges vs. sludge, cognitive load/decision fatigue, friction & TTV engineering |
| `accessibility-wcag-audit` | Cross-Layer | WCAG 2.2 Level AA compliance, WAI-ARIA APG widget contracts, focus management, screen reader semantics |
| `web-performance-analytics-ab` | Cross-Layer | Core Web Vitals (LCP <= 2.5s, INP <= 200ms, CLS <= 0.1), cookieless privacy-first analytics, CXL/Unbounce A/B statistics |
| `trust-privacy-lgpd-engineering` | Cross-Layer | Trust signals & perceived security UI, LGPD privacy-by-design consent & data-rights interfaces, anti-dark-patterns audit taxonomy |

---

## 6. Deterministic Verification Scripts Gate

Run the relevant stdlib-only Python scripts from repository root before declaring any phase complete:

| Script Path | Verification Responsibility | When Required |
| :--- | :--- | :--- |
| `python -B scripts/validate-plugin.py` | Validates manifests, frontmatter, token budgets, `worker.md`, canonical links, and script syntax | Any edit to `desforge` skills, playbooks, references, or manifests |
| `python -B skills/creative-direction-anti-slop/scripts/audit_design_slop.py` | Verifies creative lineage (`--check-lineage`) and detects AI visual, layout, token, and copy slop | Before Layer 2 styling, after copy/token/component authoring, and during audits |
| `python -B skills/visual-foundations-semiotics/scripts/generate_type_scale.py` | Generates verified modular and fluid `clamp()` type scales (CSS + W3C DTCG JSON) | Layer 2 typography definition, greenfield DS, redesign, or landing page |
| `python -B skills/visual-foundations-semiotics/scripts/check_color_contrast.py` | Audits foreground/background pairs against WCAG 2.2 AA/AAA (4.5:1 / 3:1) and APCA Lc | Any color palette, semantic theme, prototype, or UI audit |
| `python -B skills/design-tokens-architecture/scripts/validate_dtcg_tokens.py` | Validates W3C DTCG JSON (`$value`, `$type`, aliases, cycle detection, 3-tier purity) | Any token file creation, theme addition, or pipeline update |
| `python -B skills/web-performance-analytics-ab/scripts/ab_sample_size.py` | Computes two-proportion z-test sample size per variant and minimum runtime | Any CRO experimentation plan, landing page A/B brief, or growth audit |

Remediate any non-zero exit code or threshold violation and re-run until exit code `0`.

---

## 7. Developer Deliverable Contract & Definition of Done

Every orchestrated response must conclude with an **Engineering Handoff Package** containing:

1. **Artifact Inventory**: Exact file paths (or fenced code blocks in advisory mode) for every deliverable—dossiers, tokens, CSS/TS code, component specs, copy decks, prototypes, or audit matrices.
2. **Traceability Log**: Active workflow status, executed playbook, consulted specialist `SKILL.md` and `references/*.md` files, and key architectural and creative-lineage decisions.
3. **Verification Report**: Exact Section 6 commands run and pass/fail metrics (slop/lineage gate, contrast ratios, DTCG validation, CWV targets, A/B sample size).
4. **Compliance Sign-Off**:
   - Anti-AI-slop & Concept-to-Token Lineage passed (`audit_design_slop.py` exit `0`).
   - WCAG 2.2 Level AA verified across contrast, keyboard, focus, semantics, and touch targets.
   - Anti-dark-pattern and LGPD privacy-by-design parity cleared.
   - Zero hardcoded raw design literals inside component styles (100% semantic/component token consumption).
   - Zero unresolved omissions or incomplete stubs.
