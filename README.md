# dstack

**A skill suite for crafting original, non-generic interfaces with consistency, craft judgment, and clear engineering handoff — grounding brand design and UI/UX in cultural study, cross-domain reference deconstruction, foundational principles, W3C DTCG tokens, accessible components, and verifiable specifications to defeat AI design slop.**

### Why `dstack` Exists: Defeating AI Design Slop

AI agents left to their statistical training priors recycle the same visual clichés across every project: centered SaaS heroes, repetitive bento grids, default indigo/violet gradients over dark glassmorphism, Inter-everywhere typography, stock pill badges, and hollow AI copy. **`dstack` forbids training-prior design.** Before specifying a single color token, font family, or layout block, agents must study the brand's heritage and category visual saturation, deconstruct real cross-domain references (>= 50% outside SaaS), diverge into three orthogonal creative territories, trace every styling decision back to a researched brand thesis, and pass deterministic originality and engineering checks.

Inspired by the operational model of `pstack` — a single orchestrator entry point backed by structured playbooks, modular independent skills, and deterministic verification scripts — `dstack` brings studio-grade creative direction and engineering-grade operational rigor to brand design, UI/UX architecture, accessibility, CRO, and design systems.

---

## Core Design Principles

1. **Research-First Originality (Zero AI Design Slop):** Agents never design from statistical LLM defaults. [`skills/creative-direction-anti-slop/SKILL.md`](skills/creative-direction-anti-slop/SKILL.md) mandates brand immersion, category saturation audits, cross-domain reference deconstruction (>= 50% non-SaaS), three orthogonal creative territories, and concept-to-token decision lineage before styling.
2. **Single Orchestrator, Modular Depth:** Start broad with [`skills/design-system-orchestrator/SKILL.md`](skills/design-system-orchestrator/SKILL.md) for multi-layer workflows, or invoke any of the 14 specialized domain skills directly.
3. **Progressive Disclosure by Construction:** Every skill is structured into three tiers so agents load only the exact guidance and references needed without polluting context windows.
4. **Verifiable Engineering Handoff:** Creative, visual, and behavioral decisions compile into concept-to-token lineage maps, W3C DTCG JSON tokens, OKLCH palettes with verified WCAG 2.2 / APCA contrast ratios, modular type scales, TypeScript component APIs, WAI-ARIA APG keyboard specs, and statistically powered A/B test plans.
5. **Zero-Dependency Deterministic Scripts:** All validation, originality-audit, and calculation scripts use Python 3.9+ standard library only — no `pip install`, no external binaries, no flaky approximations.
6. **Ethical Persuasion & Privacy-by-Design:** Behavioral science and CRO patterns strictly enforce LGPD privacy-by-design parity and ban dark patterns (sludge).

---

## Installation & Setup

`dstack` conforms to the **Agent Plugins Specification 1.0.0** (`plugin.json`), includes a dedicated **Claude Code** mirror manifest (`.claude-plugin/plugin.json`), and ships a universal **`AGENTS.md`** routing contract.

### Antigravity

Clone `dstack` directly into Antigravity's global plugins directory (Antigravity reads root `plugin.json`, mounts `rules/AGENTS.md`, and discovers all `skills/*/SKILL.md` files automatically):

```bash
git clone https://github.com/theb4w/desforge.git ~/.gemini/config/plugins/dstack
```

Then manage `dstack` live from Antigravity's Customizations page (no restart required).

### Claude Code

Claude Code reads `.claude-plugin/plugin.json` and resolves skills from root `skills/`:

```bash
git clone https://github.com/theb4w/desforge.git ~/plugins/dstack
claude --plugin-dir ~/plugins/dstack
```

Or register the repository through the Claude Code `/plugin` manager.

### Cursor

Clone `dstack` into your project or reference its skills and `AGENTS.md` from your workspace:

```bash
git clone https://github.com/theb4w/desforge.git .cursor/plugins/dstack
```

Cursor automatically picks up `AGENTS.md` guidance when placed at workspace root and loads `skills/*/SKILL.md` on demand.

### Codex

Codex natively reads `AGENTS.md` and discovers `skills/*/SKILL.md`:

```bash
git clone https://github.com/theb4w/desforge.git ~/.codex/plugins/dstack
```

Alternatively, symlink or copy the desired skill folders from `skills/` into `~/.codex/skills/` or your repository's `.agents/skills/` directory.

### Verify Your Installation

Run the zero-dependency plugin validator from the repository root:

```bash
python scripts/validate-plugin.py
```

---

## 8-Layer Design System Architecture

`dstack` organizes 25 design, research, behavioral, and engineering disciplines across 8 canonical Design System Layers plus a cross-layer orchestrator (15 skills total):

```text
+-------------------------------------------------------------------------+
|                    CROSS-LAYER ORCHESTRATOR & PLAYBOOKS                 |
|                 skills/design-system-orchestrator/SKILL.md              |
+-------------------------------------------------------------------------+
  |
  +-- Layer 1: Identity, Principles & Voice
  |     |-- brand-strategy-positioning      (Brand Arch, CXL UVP, JTBD)
  |     |-- content-ux-writing-copy         (Voice/Tone, Copy, Microcopy)
  |     `-- accessibility-wcag-audit        (Inclusive Principles / POUR)
  |
  +-- Layer 1-2 Bridge: Brand Study, Visual Research & Creative Direction
  |     `-- creative-direction-anti-slop    (Immersion, References, Concept)
  |
  +-- Cross-Cutting: Behavioral Science & CRO
  |     `-- behavioral-psychology-cro       (Neuromarketing, SDT, Nudge)
  |
  +-- Layer 2: Visual Foundations
  |     |-- visual-foundations-semiotics    (Gestalt, Type, OKLCH, Grids)
  |     `-- interaction-ergonomics-ux-laws  (Motion, Laws of UX, HCI)
  |
  +-- Layer 3: Design Tokens
  |     `-- design-tokens-architecture      (W3C DTCG, 3-Tier, Themes)
  |
  +-- Layer 4: Brand Assets
  |     `-- brand-assets-visual-systems     (Logos, SVG, DataViz, Audio)
  |
  +-- Layer 5: UI Kit & Interaction Ergonomics
  |     |-- interaction-ergonomics-ux-laws  (IxD, Microinteractions, Touch)
  |     |-- ui-components-engineering       (Taxonomy, Anatomy, Variants)
  |     `-- accessibility-wcag-audit        (WAI-ARIA APG & Keyboard)
  |
  +-- Layer 6: Information Architecture & Patterns
  |     `-- information-architecture-patterns (IA, Nav, Forms, Flows)
  |
  +-- Layer 7: Code Engineering, Performance, Accessibility & Ethics
  |     |-- ui-components-engineering       (TS API, Storybook CSF3, NPM)
  |     |-- accessibility-wcag-audit        (WCAG 2.2 A/AA Audit Gate)
  |     |-- web-performance-analytics-ab    (CWV, Cookieless, A/B Stats)
  |     `-- trust-privacy-lgpd-engineering  (Trust UI, LGPD, Anti-Sludge)
  |
  `-- Layer 8: Governance
        `-- design-system-governance        (Docs, SemVer, RFCs, Metrics)
```

---

## Complete 15-Skill Catalog

| Skill | Layer(s) | Scope & Disciplines |
| :--- | :--- | :--- |
| [`design-system-orchestrator`](skills/design-system-orchestrator/SKILL.md) | Cross-Layer | Master router, 6 end-to-end playbooks, cross-layer artifact handoff, and verification gates. |
| [`brand-strategy-positioning`](skills/brand-strategy-positioning/SKILL.md) | Layer 1 | Brand architecture, CXL Unique Value Proposition (UVP), and Jobs-to-be-Done (JTBD) positioning. |
| [`behavioral-psychology-cro`](skills/behavioral-psychology-cro/SKILL.md) | Behavioral & CRO | Neuromarketing & pre-attentive visual cues, Self-Determination Theory (SDT), cognitive biases, Nudge vs. Sludge, cognitive load/decision fatigue, and friction engineering (TTV). |
| [`content-ux-writing-copy`](skills/content-ux-writing-copy/SKILL.md) | Layer 1 | Brand voice & tone matrices, direct-response copywriting, Baymard UX writing & microcopy, and visual storytelling (Show Don't Tell). |
| [`creative-direction-anti-slop`](skills/creative-direction-anti-slop/SKILL.md) | Layer 1–2 Bridge | Brand immersion & cultural study, category visual saturation audits, cross-domain reference deconstruction (>= 50% non-SaaS), 3 orthogonal creative territories, concept-to-token lineage, and AI slop kill-list auditing. |
| [`visual-foundations-semiotics`](skills/visual-foundations-semiotics/SKILL.md) | Layer 2 | Visual language fundamentals, semiotics & complete Gestalt laws, editorial typography & modular scale, OKLCH/WCAG/APCA color theory, grids/proportions/negative space/eye-tracking, and elevation/borders/depth. |
| [`design-tokens-architecture`](skills/design-tokens-architecture/SKILL.md) | Layer 3 | W3C DTCG token format, 3-tier taxonomy (primitive, semantic, component), multi-theme/mode architecture, and design-to-code pipelines. |
| [`brand-assets-visual-systems`](skills/brand-assets-visual-systems/SKILL.md) | Layer 4 | Logo systems, iconography & SVG architecture, illustration & data visualization standards, photography direction, and sound/haptics. |
| [`interaction-ergonomics-ux-laws`](skills/interaction-ergonomics-ux-laws/SKILL.md) | Layers 2 & 5 | Complete Laws of UX, classical HCI (Norman, Nielsen, Shneiderman, Bastien & Scapin), IxD/microinteractions/motion choreography, and mobile-first digital ergonomics (Hoober). |
| [`information-architecture-patterns`](skills/information-architecture-patterns/SKILL.md) | Layer 6 | Information architecture & mental models, navigation & layout patterns, forms & inline validation, and screen states & core user flows. |
| [`ui-components-engineering`](skills/ui-components-engineering/SKILL.md) | Layers 5 & 7 | Component taxonomy & anatomy, state/variant matrices, strict TypeScript prop APIs, Storybook CSF3 documentation, testing, and NPM package distribution. |
| [`accessibility-wcag-audit`](skills/accessibility-wcag-audit/SKILL.md) | Layers 1, 5 & 7 | Complete WCAG 2.2 Level A/AA (POUR) audit methodology, WAI-ARIA APG widget contracts, and full keyboard interaction patterns. |
| [`web-performance-analytics-ab`](skills/web-performance-analytics-ab/SKILL.md) | Layer 7 & Growth | Core Web Vitals engineering (LCP, INP, CLS), cookieless privacy-first analytics, and CXL/Unbounce A/B experimentation statistics. |
| [`trust-privacy-lgpd-engineering`](skills/trust-privacy-lgpd-engineering/SKILL.md) | Layer 7 & Ethics | Trust signals & perceived security, LGPD Privacy-by-Design UI contracts, and a formal anti-dark-patterns (sludge) taxonomy. |
| [`design-system-governance`](skills/design-system-governance/SKILL.md) | Layer 8 | Documentation portal architecture, SemVer release policy, contribution workflows, deprecation & RFC lifecycles, and adoption/coverage metrics. |

---

## The 6 End-to-End Playbooks

All playbooks live under `skills/design-system-orchestrator/playbooks/` and coordinate multiple skills in a strict sequence with explicit handoff artifacts:

| Playbook | Objective | Primary Skill Chain |
| :--- | :--- | :--- |
| [`brand-research-to-creative-direction.md`](skills/design-system-orchestrator/playbooks/brand-research-to-creative-direction.md) | Execute brand immersion, category saturation audits, cross-domain reference deconstruction (>= 50% non-SaaS), 3 orthogonal creative territories, and concept-to-token lineage before visual styling. | Brand Strategy (UVP/JTBD) → Creative Direction & Anti-Slop (Immersion, Saturation Audit, References, 3 Territories, Concept-to-Token Lineage) → Visual Foundations & Slop Audit |
| [`greenfield-brand-and-ds.md`](skills/design-system-orchestrator/playbooks/greenfield-brand-and-ds.md) | Launch a cohesive, original brand identity and multi-layer design system from scratch. | Brand Strategy → Voice & Copy → Creative Direction & Anti-Slop → Visual Foundations → DTCG Tokens → Brand Assets → IA & Interaction → UI Components → WCAG 2.2 → Governance |
| [`landing-page-cro-architecture.md`](skills/design-system-orchestrator/playbooks/landing-page-cro-architecture.md) | Architect a high-converting, ethical landing page backed by behavioral science and statistical experimentation. | Brand Strategy (UVP/JTBD) → Behavioral Psychology & CRO → Copy & Visual Storytelling → Creative Direction & Anti-Slop → Visual Foundations → IA & Forms → Trust/LGPD → CWV & A/B Plan |
| [`component-spec-to-code.md`](skills/design-system-orchestrator/playbooks/component-spec-to-code.md) | Produce a production-ready component specification, token bindings, accessible markup, and Storybook CSF3 suite. | DTCG Tokens → Interaction & Ergonomics → Accessibility (WAI-ARIA APG) → UI Components Engineering |
| [`ui-ux-full-audit.md`](skills/design-system-orchestrator/playbooks/ui-ux-full-audit.md) | Conduct a rigorous, severity-ranked audit across originality/anti-slop, heuristics, visual hierarchy, WCAG 2.2, performance, and ethical compliance. | Creative Direction & Slop Audit → Visual Foundations → Interaction & HCI → IA & Patterns → Accessibility (WCAG 2.2) → Trust/LGPD & Anti-Dark-Patterns → Web Performance |
| [`ds-migration-and-governance.md`](skills/design-system-orchestrator/playbooks/ds-migration-and-governance.md) | Migrate a legacy UI codebase onto a tokenized, versioned, and governed design system without regressions. | DTCG Tokens → UI Components Engineering → Accessibility Audit → Governance (SemVer, RFCs, Deprecation, Adoption Metrics) |

---

## Executable Python Scripts (Stdlib-Only)

Every script runs on **Python 3.9+** using only the Python standard library — zero external dependencies, deterministic CLI output, and JSON-friendly formatting for agent verification loops:

| Script Path | Capability | Example Invocation |
| :--- | :--- | :--- |
| [`scripts/validate-plugin.py`](scripts/validate-plugin.py) | Validates plugin manifests, schema compliance, frontmatter, `< 4,000` token budgets, links, and Python script syntax. | `python scripts/validate-plugin.py` |
| [`skills/creative-direction-anti-slop/scripts/audit_design_slop.py`](skills/creative-direction-anti-slop/scripts/audit_design_slop.py) | Audits HTML, CSS, design tokens, and copy specifications for AI design slop clichés, palette/font homogeneity, layout tropes, and missing concept-to-token lineage with deterministic scoring. | `python skills/creative-direction-anti-slop/scripts/audit_design_slop.py --help` |
| [`skills/visual-foundations-semiotics/scripts/generate_type_scale.py`](skills/visual-foundations-semiotics/scripts/generate_type_scale.py) | Generates modular typographic scales (`px`, `rem`, line-height, and fluid CSS `clamp()`) from a base size and ratio. | `python skills/visual-foundations-semiotics/scripts/generate_type_scale.py --help` |
| [`skills/visual-foundations-semiotics/scripts/check_color_contrast.py`](skills/visual-foundations-semiotics/scripts/check_color_contrast.py) | Evaluates foreground/background color pairs against WCAG 2.2 (AA/AAA) and APCA (`Lc`) thresholds. | `python skills/visual-foundations-semiotics/scripts/check_color_contrast.py --help` |
| [`skills/design-tokens-architecture/scripts/validate_dtcg_tokens.py`](skills/design-tokens-architecture/scripts/validate_dtcg_tokens.py) | Validates W3C DTCG JSON files for valid `$type`/`$value` definitions, alias resolution, and cycle detection. | `python skills/design-tokens-architecture/scripts/validate_dtcg_tokens.py --help` |
| [`skills/web-performance-analytics-ab/scripts/ab_sample_size.py`](skills/web-performance-analytics-ab/scripts/ab_sample_size.py) | Computes required sample size per variant, statistical power, and estimated experiment runtime for A/B tests. | `python skills/web-performance-analytics-ab/scripts/ab_sample_size.py --help` |

---

## Progressive Disclosure Architecture

`dstack` is engineered to scale across 15 modular skills and 25 deep disciplines without overwhelming agent context windows:

1. **Tier 1 — Frontmatter Discovery:** Each skill declares a tight `name` and trigger-oriented `description` in YAML frontmatter. Agents scan metadata across all 15 skills at negligible token cost.
2. **Tier 2 — Focused Skill Manuals (`SKILL.md`):** Activated skills stay strictly under **4,000 tokens**, presenting actionable frameworks, decision matrices, anti-patterns, and exact handoff contracts.
3. **Tier 3 — On-Demand References, Playbooks & Scripts:** Deep reference catalogs, reusable templates, multi-skill playbooks, and executable Python calculators live alongside each skill and are loaded or run only when the active task requires them.

---

## Quickstart Prompts

Use these prompts directly in Antigravity, Cursor, Claude Code, or Codex:

- **Brand Research & Original Creative Direction:**
  > "Run the `dstack` `brand-research-to-creative-direction` playbook for an independent acoustic architecture studio: complete the brand immersion brief, category visual saturation audit, cross-domain reference deconstruction (>= 50% non-SaaS), 3 orthogonal creative territories, concept-to-token decision lineage, and verify zero AI design slop."
- **Greenfield Brand & Design System:**
  > "Use `dstack` (`greenfield-brand-and-ds`) to define the brand positioning, research-grounded creative direction, OKLCH color palette with verified WCAG 2.2/APCA contrast, modular type scale, and W3C DTCG 3-tier token JSON for a B2B developer observability SaaS."
- **High-Converting Ethical Landing Page:**
  > "Run the `dstack` `landing-page-cro-architecture` playbook for our fintech onboarding page: draft the CXL UVP, original art direction, section hierarchy, Baymard microcopy, LGPD-compliant consent UI, and an A/B test plan with calculated sample sizes."
- **Component Spec to Production Code:**
  > "Use `dstack` (`component-spec-to-code`) to specify and implement an accessible `Combobox` component with DTCG semantic tokens, WAI-ARIA APG keyboard navigation, strict TypeScript props, and Storybook CSF3 stories."
- **Full UI/UX, Anti-Slop, Accessibility & Ethics Audit:**
  > "Execute the `dstack` `ui-ux-full-audit` playbook on our checkout flow: evaluate AI design slop signatures, classical HCI heuristics, WCAG 2.2 AA compliance, Core Web Vitals risks, and dark-pattern / LGPD violations."
- **Design System Migration & Governance:**
  > "Use `dstack` (`ds-migration-and-governance`) to create a SemVer deprecation roadmap, RFC template, token migration plan, and adoption KPI dashboard for consolidating three legacy React UI libraries."

---

## License

MIT
