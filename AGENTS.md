# dstack — Agent Operating Guide & Routing Index

`dstack` is a modular skill suite for crafting original, non-generic interfaces with consistency, craft judgment, and clear engineering handoff — grounding brand design and UI/UX in cultural study, cross-domain reference deconstruction, foundational principles, W3C DTCG tokens, accessible components, and verifiable specifications to defeat AI design slop.

This document defines the universal operating contract for AI coding and design agents across **Antigravity**, **Cursor**, **Claude Code**, and **Codex**.

---

## 1. Progressive Disclosure Contract (3-Tier Architecture)

To preserve context budgets and keep reasoning sharp, every `dstack` skill follows a strict three-tier loading model:

| Tier | Artifact | Budget / Trigger | Purpose |
| :--- | :--- | :--- | :--- |
| **Tier 1** | YAML frontmatter (`name`, `description`) | Always indexed (~50–100 tokens/skill) | Zero-waste routing and intent matching before loading any body content. |
| **Tier 2** | `skills/<skill-name>/SKILL.md` | Loaded only on activation (`< 4,000` tokens) | Core methodology, decision trees, checklists, engineering handoff schemas, and pointers to Tier 3 resources. |
| **Tier 3** | `playbooks/`, `references/`, `assets/`, `scripts/` | Loaded or executed strictly on demand | Deep formulas, reference catalogs, templates, and deterministic Python verification/generation scripts. |

**Agent Rule:** Never bulk-read all 15 `SKILL.md` files upfront. Start with [`skills/design-system-orchestrator/SKILL.md`](skills/design-system-orchestrator/SKILL.md) for cross-layer tasks, or activate only the specific domain skill(s) required by the user's request.

---

## 2. Non-Negotiable Anti-AI-Slop, Engineering & Ethical Standards

Every specification, creative direction, audit, or implementation produced with `dstack` MUST satisfy these standards:

1. **Anti-AI-Slop & Research-First Originality (Zero Training-Prior Design)**
   - Agents MUST NOT generate brand identities, art direction, or UI/UX layouts from statistical LLM training priors — strictly rejecting generic SaaS hero clones, repetitive bento-grid templates, default indigo/purple gradients on dark glassmorphism, Inter-everywhere typography, decorative pill badges, and hollow AI marketing copy.
   - Before choosing colors, typefaces, grids, or surface styling, activate [`skills/creative-direction-anti-slop/SKILL.md`](skills/creative-direction-anti-slop/SKILL.md) and deliver five required pre-styling artifacts: (a) **Brand Immersion & Cultural Study**, (b) **Category Visual Saturation Audit** (mapping incumbent visual clichés to reject), (c) **Cross-Domain Reference Deconstruction** (with >= 50% non-SaaS references analyzed for structural mechanics rather than surface copying), (d) **3 Orthogonal Creative Territories** (divergent conceptual directions with explicit selection rationale), and (e) **Concept-to-Token Decision Lineage** (linking every styling decision back to a researched brand thesis).
2. **Verifiable Engineering Handoff Over Vague Aesthetics**
   - Express visual decisions in machine-readable artifacts: W3C DTCG token JSON (`$value`, `$type`, `$description`), OKLCH color scales with verified WCAG 2.2 / APCA contrast ratios, modular typographic scales, explicit spacing grids, and strict TypeScript component prop/state contracts.
   - Zero placeholders: never ship unfinished stubs, unresolved markers, dummy filler copy, unverified contrast numbers, or hand-waved accessibility notes.
3. **Accessibility Is a Release Gate (WCAG 2.2 A/AA)**
   - Every component and flow must specify semantic HTML, WAI-ARIA Authoring Practices Guide (APG) roles/states, complete keyboard interaction maps (`Tab`, `Shift+Tab`, `Enter`, `Space`, `Escape`, arrow keys), visible focus indicators, and `prefers-reduced-motion` fallbacks.
4. **Strict Anti-Dark-Pattern & Ethical Persuasion Mandate**
   - Behavioral psychology and CRO techniques must reduce friction and clarify value — never manipulate or coerce.
   - **Prohibited patterns (Sludge):** roach motels (asymmetric cancellation), confirmshaming, hidden costs/drip pricing, pre-checked non-essential consent boxes, fake urgency or fabricated scarcity, trick wording, nagging, and visual misdirection.
   - **Privacy-by-Design & LGPD Parity:** Consent banners, preference centers, and data controls must present "Accept" and "Reject" options with equal visual prominence, hierarchy, and click depth.
5. **Performance & Statistical Rigor**
   - Web architectures must protect Core Web Vitals budgets (LCP, INP, CLS).
   - A/B test proposals must compute required sample size, minimum detectable effect (MDE), power, and duration deterministically rather than guessing.

---

## 3. Deterministic Verification Gate

Whenever a task generates or modifies plugin structure, creative directions, visual specifications, typographic scales, color palettes, design tokens, or A/B experiment plans, run the corresponding Python 3.9+ stdlib-only script (zero third-party dependencies):

| Script | Purpose | When to Run |
| :--- | :--- | :--- |
| [`scripts/validate-plugin.py`](scripts/validate-plugin.py) | Validates root `plugin.json`, `.claude-plugin/plugin.json` parity, YAML frontmatter, `< 4,000` token budgets, canonical paths, and script syntax. | After any structural edit to manifests, skills, playbooks, or scripts. |
| [`skills/creative-direction-anti-slop/scripts/audit_design_slop.py`](skills/creative-direction-anti-slop/scripts/audit_design_slop.py) | Audits HTML, CSS, design tokens, and copy specifications for AI design slop clichés, palette/font homogeneity, layout tropes, and missing concept-to-token lineage with deterministic scoring. | Before finalizing any brand identity, landing page, token set, or UI prototype, and during visual audits. |
| [`skills/visual-foundations-semiotics/scripts/generate_type_scale.py`](skills/visual-foundations-semiotics/scripts/generate_type_scale.py) | Computes deterministic modular typographic scales (`rem`/`px`, line-height, fluid `clamp()`). | Whenever defining or auditing typography tokens. |
| [`skills/visual-foundations-semiotics/scripts/check_color_contrast.py`](skills/visual-foundations-semiotics/scripts/check_color_contrast.py) | Computes exact WCAG 2.2 relative luminance ratios and APCA lightness contrast (`Lc`). | Whenever selecting color pairs, semantic themes, or auditing contrast. |
| [`skills/design-tokens-architecture/scripts/validate_dtcg_tokens.py`](skills/design-tokens-architecture/scripts/validate_dtcg_tokens.py) | Validates W3C DTCG JSON schema structure, `$type`/`$value` rules, alias references, and circular reference absence. | Whenever authoring or migrating design token files. |
| [`skills/web-performance-analytics-ab/scripts/ab_sample_size.py`](skills/web-performance-analytics-ab/scripts/ab_sample_size.py) | Calculates two-proportion z-test sample sizes, power, and test duration for CRO experiments. | Whenever designing A/B experiments or conversion roadmaps. |

---

## 4. Harness Compatibility

`dstack` is packaged for cross-ecosystem portability without duplicating skill bodies:

- **Antigravity:** Loads the root `plugin.json` (Agent Plugins Specification 1.0.0 closed schema) and discovers all skills under `skills/*/SKILL.md`.
- **Claude Code:** Loads `.claude-plugin/plugin.json` (mirror manifest containing only `name`, `version`, `description`, `author`, `license`, `keywords`) and resolves skills from root `skills/`.
- **Cursor:** Reads `AGENTS.md` for global routing/policy rules and loads individual `skills/*/SKILL.md` files on demand.
- **Codex:** Reads `AGENTS.md` automatically at workspace root and resolves `skills/*/SKILL.md` via standard progressive disclosure.

---

## 5. Playbooks Routing (Multi-Skill Workflows)

For end-to-end initiatives that span multiple Design System Layers, activate [`skills/design-system-orchestrator/SKILL.md`](skills/design-system-orchestrator/SKILL.md) and execute the matching playbook:

| Playbook | Trigger Scenario |
| :--- | :--- |
| [`skills/design-system-orchestrator/playbooks/brand-research-to-creative-direction.md`](skills/design-system-orchestrator/playbooks/brand-research-to-creative-direction.md) | Executing brand immersion, category visual saturation audits, cross-domain reference deconstruction (>= 50% non-SaaS), 3 orthogonal creative territories, and concept-to-token lineage before styling. |
| [`skills/design-system-orchestrator/playbooks/greenfield-brand-and-ds.md`](skills/design-system-orchestrator/playbooks/greenfield-brand-and-ds.md) | Building a new brand identity and multi-layer design system from zero to tokenized UI kit and governance. |
| [`skills/design-system-orchestrator/playbooks/landing-page-cro-architecture.md`](skills/design-system-orchestrator/playbooks/landing-page-cro-architecture.md) | Designing or redesigning a high-converting, ethical landing page with UVP, behavioral hierarchy, copy, CWV, LGPD, and A/B test plan. |
| [`skills/design-system-orchestrator/playbooks/component-spec-to-code.md`](skills/design-system-orchestrator/playbooks/component-spec-to-code.md) | Turning a component brief into DTCG tokens, interaction states, WAI-ARIA APG keyboard specs, TypeScript API, and Storybook CSF3 tests. |
| [`skills/design-system-orchestrator/playbooks/ui-ux-full-audit.md`](skills/design-system-orchestrator/playbooks/ui-ux-full-audit.md) | Running a comprehensive heuristic, visual, anti-slop, WCAG 2.2, performance, dark-pattern, and LGPD audit on an existing product. |
| [`skills/design-system-orchestrator/playbooks/ds-migration-and-governance.md`](skills/design-system-orchestrator/playbooks/ds-migration-and-governance.md) | Migrating legacy styles/components to a governed design system with SemVer, RFCs, deprecation paths, and adoption metrics. |

---

## 6. Complete Skill Routing Index (15 Skills × 8 Layers × 25 Disciplines)

| # | Skill Path | Design System Layer(s) | Disciplines Covered |
| :-: | :--- | :--- | :--- |
| 1 | [`skills/design-system-orchestrator/SKILL.md`](skills/design-system-orchestrator/SKILL.md) | Cross-Layer Orchestrator | Multi-skill routing, 6 end-to-end playbooks, cross-layer artifact handoff, verification gating. |
| 2 | [`skills/brand-strategy-positioning/SKILL.md`](skills/brand-strategy-positioning/SKILL.md) | Layer 1: Identity & Principles | 1. Brand Architecture; 2. CXL Unique Value Proposition (UVP); 3. Jobs-to-be-Done (JTBD). |
| 3 | [`skills/behavioral-psychology-cro/SKILL.md`](skills/behavioral-psychology-cro/SKILL.md) | Cross-Cutting: Behavioral Science & CRO | 4. Neuromarketing & Pre-Attentive Processing; 5. Self-Determination Theory (SDT), Cognitive Biases & Nudge vs. Sludge; 6. Cognitive Load, Decision Fatigue, Friction Engineering & Time-to-Value (TTV). |
| 4 | [`skills/content-ux-writing-copy/SKILL.md`](skills/content-ux-writing-copy/SKILL.md) | Layer 1: Voice, Copy & Visual Storytelling | 7. Brand Voice & Tone; 8. Direct-Response Copywriting & Baymard UX Writing/Microcopy; 9. Visual Storytelling (Show Don't Tell). |
| 5 | [`skills/creative-direction-anti-slop/SKILL.md`](skills/creative-direction-anti-slop/SKILL.md) | Layer 1–2 Bridge: Brand Study, Visual Research & Creative Direction | 10. Brand Immersion & Cultural Study, Category Visual Saturation Audits, Cross-Domain Reference Deconstruction, 3 Orthogonal Creative Territories, Concept-to-Token Lineage & Anti-AI-Slop Verification. |
| 6 | [`skills/visual-foundations-semiotics/SKILL.md`](skills/visual-foundations-semiotics/SKILL.md) | Layer 2: Visual Foundations | 11. Visual Language Fundamentals, Semiotics & Complete Gestalt; 12. Editorial Typography & Modular Scale; 13. Color Theory (OKLCH, WCAG, APCA); 14. Grids, Proportions, Negative Space, Eye-Tracking, Elevation, Borders & Depth. |
| 7 | [`skills/design-tokens-architecture/SKILL.md`](skills/design-tokens-architecture/SKILL.md) | Layer 3: Design Tokens | 15. W3C DTCG Specification, 3-Tier Taxonomy (Primitive/Semantic/Component), Multi-Theme/Modes & Design-to-Code Pipelines. |
| 8 | [`skills/brand-assets-visual-systems/SKILL.md`](skills/brand-assets-visual-systems/SKILL.md) | Layer 4: Brand Assets | 16. Logos, Iconography & SVG Systems; 17. Illustration, DataViz, Photography, Sound & Haptics. |
| 9 | [`skills/interaction-ergonomics-ux-laws/SKILL.md`](skills/interaction-ergonomics-ux-laws/SKILL.md) | Layers 2 & 5: Interaction & Ergonomics | 18. Complete Laws of UX & Classical HCI (Norman, Nielsen, Shneiderman, Bastien & Scapin); 19. IxD, Microinteractions, Motion & Mobile-First Digital Ergonomics (Hoober). |
| 10 | [`skills/information-architecture-patterns/SKILL.md`](skills/information-architecture-patterns/SKILL.md) | Layer 6: IA & Patterns | 20. IA, Mental Models, Navigation & Layout Patterns, Forms & Validation, Screen States & Core Flows. |
| 11 | [`skills/ui-components-engineering/SKILL.md`](skills/ui-components-engineering/SKILL.md) | Layers 5 & 7: UI Kit & Code Engineering | 21. Component Taxonomy/Anatomy, States/Variants/TypeScript API, Storybook CSF3, Testing & NPM Distribution. |
| 12 | [`skills/accessibility-wcag-audit/SKILL.md`](skills/accessibility-wcag-audit/SKILL.md) | Layers 1, 5 & 7: Accessibility | 22. Complete WCAG 2.2 A/AA (POUR), WAI-ARIA APG & Keyboard Patterns. |
| 13 | [`skills/web-performance-analytics-ab/SKILL.md`](skills/web-performance-analytics-ab/SKILL.md) | Layer 7 & Growth Engineering | 23. Core Web Vitals (LCP, INP, CLS), Cookieless Privacy-First Analytics & CXL/Unbounce A/B Experimentation. |
| 14 | [`skills/trust-privacy-lgpd-engineering/SKILL.md`](skills/trust-privacy-lgpd-engineering/SKILL.md) | Layer 7 & Ethics | 24. Trust & Perceived Security, LGPD Privacy-by-Design UI & Anti-Dark Patterns Taxonomy. |
| 15 | [`skills/design-system-governance/SKILL.md`](skills/design-system-governance/SKILL.md) | Layer 8: Governance | 25. Documentation Portal Architecture, SemVer, Contribution, Deprecation, RFCs, Adoption & Coverage Metrics. |
