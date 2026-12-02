---
name: design-system-orchestrator
description: End-to-end orchestrator for the dstack design systems and UI engineering suite. Routes requests across 8 design system layers, 6 structured playbooks, and 14 specialist skills—enforcing anti-AI-slop research-first brand study, cross-domain reference deconstruction, and original creative direction before visual foundations, W3C DTCG tokens, accessible components, CRO architectures, and verifiable engineering specifications. Invoke when conducting brand research and creative direction, building a greenfield brand or design system, architecting a high-converting landing page, translating component specs to production code, running a full UI/UX/WCAG/anti-slop audit, migrating or governing an existing design system, or whenever the user invokes dstack or /design-system-orchestrator.
license: MIT
metadata:
  layer: "Cross-Layer Orchestration (Layers 1-8)"
  disciplines: "End-to-End Design Systems Architecture, Research-First Creative Direction, Multi-Discipline Routing, Verification Gating"
  version: "1.1.0"
---

# Design System Orchestrator (`dstack`)

## 1. Role & Scope

`design-system-orchestrator` is the single entry point for the `dstack` skill suite. Its mandate is to translate product goals and design intent into original, deterministic, accessible, high-craft engineering deliverables—never vague aesthetic commentary and never generic LLM template slop.

It coordinates 14 specialist skills spanning all 8 Design System Layers (Identity & Principles, Research-First Creative Direction & Anti-AI-Slop, Visual Foundations, Design Tokens, Brand Assets, Interaction & Ergonomics, Information Architecture & Patterns, UI Components & Engineering, and Governance) plus cross-cutting disciplines (Behavioral Science & CRO, Accessibility WCAG 2.2 AA, Web Performance & Experimentation, and Trust/Privacy/LGPD Engineering).

---

## 2. Non-Negotiable Constraints

1. **Anti-Prior Creative Derivation (Zero AI Slop)**: Never design from default LLM training priors (default Inter-only font stacks, unmotivated indigo/purple/neon gradients, decorative glassmorphism, cookie-cutter 3-column icon grids, generic bento layouts, or hollow AI buzzwords). Before generating visuals, tokens, layouts, or copy for any greenfield brand, redesign, or landing page, you MUST execute `../creative-direction-anti-slop/SKILL.md`—producing a Brand Immersion Dossier, Competitive Cliché Map & Category Ban List, Cross-Domain Reference Deconstruction (`>= 50%` non-SaaS references), 3 orthogonal Creative Territories diverging on `>= 4` axes, and a Concept-to-Token Lineage verified by `audit_design_slop.py`.
2. **Mandatory Leaf-Reference Reading**: Never apply a specialist discipline from memory. Before authoring any design decision, token, copy block, or component, read the target specialist's `SKILL.md` and every required `references/*.md` file listed in the active playbook.
3. **Deterministic Verification Gate**: Never declare a task complete without executing the applicable verification scripts (anti-AI-slop & lineage auditing, token validation, contrast checking, modular type scale generation, A/B sample-size calculation, and plugin validation) and passing every exit criterion.
4. **Zero Dark Patterns & Zero Sludge**: Every conversion, onboarding, consent, and retention flow must pass an anti-dark-pattern review (`trust-privacy-lgpd-engineering`). Reject confirmshaming, roach motels, sneak-into-basket, hidden costs, fake urgency, and asymmetric consent friction.
5. **WCAG 2.2 AA Floor**: Accessibility is a hard release gate, not an optional enhancement. Every color pairing, focus state, target size (>= 24x24 CSS px minimum; 44x44 CSS px recommended on touch), keyboard pattern, and ARIA contract must satisfy WCAG 2.2 Level AA.
6. **Engineering-Grade Deliverables Only**: Output concrete, copy-paste-ready engineering artifacts (creative direction dossiers, W3C DTCG JSON, CSS custom properties, TypeScript/React/Web Component interfaces, Storybook CSF3 stories, telemetry schemas, audit matrices with remediation patches). Never output generic bullet lists or unverified prose.
7. **Strict Scope Discipline**: Load only the playbooks and specialist skills required for the classified intent to preserve context precision under the 3-tier Progressive Disclosure contract.

---

## 3. Step-by-Step Orchestration Workflow

Execute every request through these six sequential gates:

### Step 1: Intake & Context Lock
Extract or confirm the minimum viable brief before routing:
- **Target deliverable**: brand research & creative direction, greenfield system, landing page, component spec-to-code, full audit, or migration/governance.
- **Product & audience context**: domain, primary user jobs (JTBD), platform targets (web, mobile web, native, multi-brand), and regulatory jurisdiction (LGPD, GDPR).
- **Technical stack & constraints**: framework (React, Vue, Svelte, Web Components), styling engine (CSS Custom Properties, Tailwind, Vanilla Extract), existing tokens or legacy CSS, and performance/accessibility budgets.

### Step 2: Intent Classification & Playbook Selection
Match the request to one of the 6 playbooks in Section 4. If a request spans multiple intents (for example, brand research + greenfield design system + launch landing page), chain the playbooks sequentially and state the execution order upfront.

### Step 3: Specialist Delegation & Mandatory Reference Reading
For each phase in the selected playbook:
1. Open the assigned specialist skill (`../<skill-name>/SKILL.md`).
2. Read the exact `../<skill-name>/references/*.md` files mandated by that phase.
3. Check `../<skill-name>/assets/` for reusable templates, checklists, or schemas.

### Step 4: Production Artifact Synthesis
Produce the phase's concrete artifacts in order, ensuring every visual, token, layout, and verbal decision traces upward to the locked Creative Thesis and Concept-to-Token Lineage, and downstream layers consume upstream primitives strictly by reference (components consume semantic tokens, never raw hex or pixel literals).

### Step 5: Deterministic Verification Gate
Run every applicable Python verification script (Section 6) against the generated artifacts. Fix all lineage gaps, AI design/copy slop findings, contrast failures, invalid DTCG schemas, underpowered A/B plans, or structural errors before proceeding.

### Step 6: Engineering Handoff Package
Deliver a structured handoff summary conforming to Section 7: artifact manifest, verification command outputs, explicit tradeoffs, and next-step integration instructions.

---

## 4. Intent-to-Playbook Routing Matrix

Read the matched playbook in full before executing Phase 1.

| User Intent / Request Pattern | Playbook Path | Primary Outcome |
| :--- | :--- | :--- |
| Brand immersion, cross-domain reference research, creative direction exploration, or escaping generic AI-slop aesthetics | `playbooks/brand-research-to-creative-direction.md` | Brand immersion dossier, competitive cliché ban list, 6-axis cross-domain reference deconstruction (`>= 50%` non-SaaS), 3 orthogonal creative territories (`>= 4` divergent axes), locked creative thesis, and verified concept-to-token lineage |
| New product, rebrand, or building a design system from scratch | `playbooks/greenfield-brand-and-ds.md` | Complete 8-layer design system: positioning, mandatory anti-slop creative direction gate, visual foundations, W3C DTCG tokens, brand assets, IA, core components, CWV/LGPD baselines, and governance portal |
| High-converting landing page, funnel optimization, or launch page | `playbooks/landing-page-cro-architecture.md` | Conversion-engineered, original, ethical, WCAG 2.2 AA, CWV-compliant landing page with mandatory anti-slop direction gate, direct-response copy, token styling, analytics schema, and A/B test brief |
| Turning a Figma spec, wireframe, or RFC into production UI components | `playbooks/component-spec-to-code.md` | Token-bound component architecture, TypeScript API contract, full state matrix, WAI-ARIA keyboard implementation, Storybook CSF3 stories, and visual/a11y tests |
| Auditing an existing app, page, or design system for UX/UI/a11y/CRO/slop defects | `playbooks/ui-ux-full-audit.md` | Severity-ranked 25-discipline audit (HCI heuristics, AI design slop & originality, WCAG 2.2 AA, CWV, behavioral friction, dark patterns, token drift) with concrete code remediation patches |
| Migrating legacy UI, consolidating multi-brand themes, or scaling governance | `playbooks/ds-migration-and-governance.md` | Phased token/component migration plan, codemod strategy, SemVer deprecation policy, contribution RFC workflow, and adoption/coverage telemetry |

---

## 5. 14-Specialist Skill Routing Index

Use this index for direct single-discipline lookups or when executing playbook phases. All paths are relative to `skills/`.

| Specialist Skill Folder | Design System Layer | Core Disciplines & Activation Triggers |
| :--- | :--- | :--- |
| `brand-strategy-positioning` | Layer 1: Identity & Principles | Brand architecture, design principles, CXL Unique Value Proposition (UVP), Jobs-to-be-Done (JTBD) switch forces |
| `creative-direction-anti-slop` | Layer 1–2 Bridge: Creative Direction & Anti-AI-Slop | Brand immersion & cultural decoding, category visual saturation audit & cliché ban lists, cross-domain 6-axis reference deconstruction (`>= 50%` non-SaaS), 3-territory divergent exploration (`>= 4` axes), concept-to-token lineage, AI design & copy slop elimination |
| `content-ux-writing-copy` | Layer 1: Voice, Copy & Visual Storytelling | Brand voice/tone matrices, direct-response copywriting (PAS, AIDA, StoryBrand), Baymard UX microcopy, product visual storytelling, anti-copy-slop enforcement |
| `visual-foundations-semiotics` | Layer 2: Visual Foundations | Visual language fundamentals, semiotics & complete Gestalt laws, editorial typography & modular scales, OKLCH color theory & contrast, grids/negative space, elevation/depth |
| `design-tokens-architecture` | Layer 3: Design Tokens | W3C DTCG specification, 3-tier taxonomy (primitive -> semantic -> component), multi-theme/mode switching (light/dark/high-contrast), Style Dictionary & CI pipelines |
| `brand-assets-visual-systems` | Layer 4: Brand Assets & Visual Systems | Logo construction & clearspace grids, SVG iconography engineering, illustration systems, photography art direction, sonic & haptic feedback |
| `interaction-ergonomics-ux-laws` | Layer 5: Interaction & Ergonomics | Complete Laws of UX (Fitts, Hick, Jakob, Doherty, Miller, Zeigarnik, Peak-End), Nielsen/Norman/Shneiderman HCI heuristics, microinteractions & motion choreography, mobile thumb-zone ergonomics |
| `information-architecture-patterns` | Layer 6: Information Architecture & Patterns | Mental models & IA taxonomy, navigation & responsive layout patterns, forms & inline validation architecture, full screen states (empty, loading, error, partial, offline) |
| `ui-components-engineering` | Layer 7: UI Components & Engineering | Atomic/modular component taxonomy & anatomy, exhaustive state/variant/prop API design, Storybook CSF3 documentation, visual regression & package distribution |
| `design-system-governance` | Layer 8: Governance & Operations | Documentation portal architecture, SemVer versioning, RFC contribution & deprecation lifecycles, adoption/coverage & drift metrics |
| `behavioral-psychology-cro` | Cross-Layer: Behavioral Science & CRO | Pre-attentive visual saliency, Self-Determination Theory (SDT), cognitive biases, ethical behavioral nudges vs. sludge, cognitive load/decision fatigue, friction & Time-to-Value (TTV) engineering |
| `accessibility-wcag-audit` | Cross-Layer: Accessibility | Complete WCAG 2.2 Level AA compliance criteria, WAI-ARIA Authoring Practices Guide (APG) widget contracts, focus management, screen reader semantics |
| `web-performance-analytics-ab` | Cross-Layer: Performance & Experimentation | Core Web Vitals engineering (LCP <= 2.5s, INP <= 200ms, CLS <= 0.1), privacy-first cookieless behavioral analytics, CXL/Unbounce A/B testing & statistical power |
| `trust-privacy-lgpd-engineering` | Cross-Layer: Trust, Privacy & Compliance | Trust signals & perceived security UI, LGPD privacy-by-design consent & data-rights interfaces, anti-dark-patterns audit taxonomy |

---

## 6. Deterministic Verification Scripts Gate

Run the relevant stdlib-only Python scripts from the repository root before declaring any phase or deliverable complete.

| Script Path | Verification Responsibility | When Required |
| :--- | :--- | :--- |
| `python -B scripts/validate-plugin.py` | Validates plugin manifests, YAML frontmatter, token budgets, canonical cross-references, and script health | Any modification to `dstack` skills, playbooks, references, or manifests |
| `python -B skills/creative-direction-anti-slop/scripts/audit_design_slop.py` | Verifies creative direction lineage completeness (`--check-lineage`) and detects AI visual, layout, token, and copy slop patterns across dossiers, copy decks, CSS, tokens, and UI code | Before Layer 2 visual foundations (lineage gate), after copy/token/component authoring, and during full UI/UX audits |
| `python -B skills/visual-foundations-semiotics/scripts/generate_type_scale.py` | Generates mathematically verified modular and fluid `clamp()` typography scales (CSS + W3C DTCG JSON) | Layer 2 typography definition, greenfield DS, or landing page type hierarchy |
| `python -B skills/visual-foundations-semiotics/scripts/check_color_contrast.py` | Audits foreground/background color pairs against WCAG 2.2 AA/AAA contrast ratios (4.5:1 normal text, 3:1 large text & UI components) and APCA Lc | Any color palette, semantic token theme (light/dark/high-contrast), or UI audit |
| `python -B skills/design-tokens-architecture/scripts/validate_dtcg_tokens.py` | Validates W3C DTCG JSON schema compliance (`$value`, `$type`, alias resolution, circular reference detection, 3-tier purity) | Any token file creation, theme addition, or design-to-code pipeline update |
| `python -B skills/web-performance-analytics-ab/scripts/ab_sample_size.py` | Computes statistically powered A/B test sample size per variant and minimum runtime from baseline conversion rate, MDE, alpha, and power | Any CRO experimentation plan, landing page A/B test brief, or growth audit |

If any script exits non-zero or reports a threshold violation, remediate the underlying artifact and re-run until exit code `0` is achieved.

---

## 7. Developer Deliverable Contract & Definition of Done

Every orchestrated response must conclude with a verifiable **Engineering Handoff Package** containing:

1. **Artifact Inventory**: Exact file paths (or fenced code blocks when operating in advisory mode) for every artifact produced—creative direction dossiers, tokens, CSS/TS code, component specs, copy decks, or audit matrices.
2. **Traceability Log**: Which playbook was executed, which specialist `SKILL.md` and `references/*.md` files were consulted, and key architectural and creative-lineage decisions with rationale.
3. **Verification Report**: Exact commands executed from Section 6 and their pass/fail metrics (anti-slop/lineage gate status, contrast ratios, DTCG validation pass count, CWV budget targets, A/B sample size).
4. **Compliance Sign-Off**:
   - Anti-AI-slop & Concept-to-Token Lineage gate passed (`audit_design_slop.py` exit code `0`, zero unmotivated LLM defaults).
   - WCAG 2.2 Level AA criteria verified across color, keyboard, focus, semantics, and touch targets.
   - Anti-dark-pattern and LGPD privacy-by-design checks cleared.
   - Zero hardcoded raw design literals inside component styles (100% semantic/component token consumption).
   - Zero unresolved omissions or incomplete stubs.
