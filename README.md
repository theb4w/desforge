# desforge

**A skill suite for crafting original, non-generic interfaces with consistency, craft judgment, and clear engineering handoff — grounding brand design and UI/UX in cultural study, cross-domain reference deconstruction, foundational principles, W3C DTCG tokens, accessible components, and verifiable specifications to defeat AI design slop.**

`desforge` v1.3.0 ships **16 skills**, **8 end-to-end playbooks**, **54 deep references**, **6 zero-dependency Python scripts**, and **25 design and engineering disciplines** — unified behind a single default entry point: **`/desforge-mode`** (with **Full Mode** for greenfield and structural work, plus **Fast / Lite Mode** via `/desforge-mode lite` for localized UI polish).

### Why `desforge` Exists: Defeating AI Design Slop

AI agents left to their statistical training priors recycle the same visual clichés across every project: centered SaaS heroes, repetitive bento grids, default indigo/violet gradients over dark glassmorphism, Inter-everywhere typography, stock pill badges, and hollow AI copy. **`desforge` forbids training-prior design.** Before specifying a single color token, font family, or layout block, agents must study the brand's heritage and category visual saturation, deconstruct real cross-domain references (>= 50% outside SaaS), diverge into three orthogonal creative territories, trace every styling decision back to a researched brand thesis, and pass deterministic originality and engineering checks.

Inspired by the operational discipline of single-entry agent loops — one unified operating mode backed by structured playbooks, delegated worker prompts, modular specialist skills, and deterministic verification scripts — `desforge` brings studio-grade creative direction and engineering-grade operational rigor to brand design, UI/UX architecture, redesigns, prototyping, accessibility, CRO, and design systems.

---

## Quick Start: Using `/desforge-mode`

[`skills/desforge-mode/SKILL.md`](skills/desforge-mode/SKILL.md) (`/desforge-mode`) is the single-entry operating loop for every stage of product and design-system work. State what you are trying to accomplish, and `/desforge-mode` selects the right execution tier (**Full Mode** or **Fast / Lite Mode**), locks your workflow status, executes the matching playbook via [`skills/design-system-orchestrator/SKILL.md`](skills/design-system-orchestrator/SKILL.md), loads only the specialist references required, and enforces deterministic Python verification gates before sign-off.

### Fast / Lite Mode (`/desforge-mode lite`)

Choose between **Full Mode** and **Fast / Lite Mode** based on scope and risk:

| Dimension | Full Mode (`/desforge-mode`) | Fast / Lite Mode (`/desforge-mode lite`) |
| :--- | :--- | :--- |
| **When to Use** | Greenfield brands, new pages or layouts, redesigns, prototypes, audits, new themes, multi-state components, migrations, and regulated flows (LGPD/consent, checkout, billing, destructive actions). | Surgical `<= 3`-file polish inside an already established brand and design token system (spacing/focus/contrast fix, localized Baymard microcopy edit, ARIA keyboard bugfix, or targeted responsive fix). |
| **Turn-1 Lock & Creative Direction** | Full 3-part Turn-1 Lock, live phase-gate checklist, and all 5 pre-styling creative direction artifacts before styling. | 2-line Turn-1 Micro-Lock (`Mode: Lite \| Target \| Gate`); skips the 5 pre-styling creative artifacts and bulk Tier 3 sweeps. |
| **Preserved Floors & Verification** | Full Tier 3 reading and all applicable `python -B` scripts until exit code `0`. | Strictly preserves 100% existing token consumption, WCAG 2.2 AA, WAI-ARIA APG parity, zero AI slop, and zero dark patterns; runs only targeted script(s) (`audit_design_slop.py`, `check_color_contrast.py`, or `validate_dtcg_tokens.py`). |
| **Escalation Rule** | Default highest-rigor path. | Auto-escalates immediately to Full Mode if scope exceeds `3` files, introduces net-new visual direction, touches consent/checkout/destructive flows, or fails `audit_design_slop.py` without a justified `.desforgerc.json` exception. |

**Ready-to-run Fast / Lite Mode prompt:**

```text
/desforge-mode lite Fix keyboard focus visibility, arrow-key navigation, and vertical spacing on src/components/FilterToolbar.tsx and src/components/FilterToolbar.module.css using our existing DTCG semantic tokens, then verify contrast and slop compliance.
```

### The 8-Status Workflow Table

| Workflow Status | Playbook | Ready-to-Run `/desforge-mode` Prompt |
| :--- | :--- | :--- |
| **Discover** | [`brand-research-to-creative-direction.md`](skills/design-system-orchestrator/playbooks/brand-research-to-creative-direction.md) | `/desforge-mode Discover original creative direction for an independent acoustic architecture studio: produce the brand immersion dossier, category cliché ban list, 6-axis cross-domain reference deconstruction (>= 50% non-SaaS), 3 orthogonal creative territories, concept-to-token lineage, and run audit_design_slop.py.` |
| **Create** | [`greenfield-brand-and-ds.md`](skills/design-system-orchestrator/playbooks/greenfield-brand-and-ds.md) | `/desforge-mode Create a greenfield brand identity and 8-layer design system for a B2B developer observability platform: positioning, anti-slop creative direction, verified OKLCH WCAG 2.2/APCA palette, fluid clamp() type scale, W3C DTCG 3-tier JSON tokens, core component contracts, and governance portal.` |
| **Convert** | [`landing-page-cro-architecture.md`](skills/design-system-orchestrator/playbooks/landing-page-cro-architecture.md) | `/desforge-mode Convert our fintech onboarding landing page: engineer the CXL UVP, anti-slop visual system, behavioral section hierarchy, Baymard UX microcopy, LGPD parity consent UI, Core Web Vitals budget, and statistically powered A/B test plan.` |
| **Audit** | [`ui-ux-full-audit.md`](skills/design-system-orchestrator/playbooks/ui-ux-full-audit.md) | `/desforge-mode Audit our checkout and account-settings flows across all 25 disciplines: detect AI design slop, classical HCI violations, WCAG 2.2 AA defects, Core Web Vitals bottlenecks, token drift, and dark patterns/LGPD issues with concrete remediation patches.` |
| **Improve / Redesign** | [`improve-and-redesign.md`](skills/design-system-orchestrator/playbooks/improve-and-redesign.md) | `/desforge-mode Improve and redesign our analytics dashboard without breaking customer muscle memory: run baseline diagnostics, build a preserve-vs-replace equity ledger, deliver an anti-slop visual and ergonomic overhaul, update semantic tokens, and verify WCAG 2.2 AA and CWV non-regression.` |
| **Prototype** | [`design-exploration-prototype.md`](skills/design-system-orchestrator/playbooks/design-exploration-prototype.md) | `/desforge-mode Prototype 3 divergent interactive layout directions for our collaborative clinical triage workspace: ground concepts in cross-domain references, enforce verified contrast and modular typography baselines, validate key ergonomic flows, and deliver a stakeholder critique matrix.` |
| **Build** | [`component-spec-to-code.md`](skills/design-system-orchestrator/playbooks/component-spec-to-code.md) | `/desforge-mode Build a production Combobox component from our spec: bind W3C DTCG semantic tokens, implement full WAI-ARIA APG keyboard and focus contracts, write strict TypeScript props and state matrices, and ship Storybook CSF3 interactive play tests.` |
| **Migrate / Govern** | [`ds-migration-and-governance.md`](skills/design-system-orchestrator/playbooks/ds-migration-and-governance.md) | `/desforge-mode Migrate and govern the consolidation of three legacy React UI libraries: produce a phased DTCG token migration plan, AST codemod strategy, SemVer deprecation policy, RFC contribution workflow, and adoption/coverage KPI telemetry.` |

### Delegated Subagent Discipline (`worker.md`)

When `/desforge-mode` fans out parallel research, token authoring, accessibility auditing, or component implementation across subagents or swarm workers, the coordinator injects [`skills/desforge-mode/worker.md`](skills/desforge-mode/worker.md) into every worker's prompt alongside its scoped specialist skill, required `references/*.md` paths, and verification commands. This guarantees every delegated worker obeys the anti-AI-slop lineage gate, WCAG 2.2 AA floor, zero-sludge rule, and `python -B` script verification without bulk-loading all 16 skills into worker context.

### Invoking `/desforge-mode` Across Harnesses

- **Antigravity:** Type `/desforge-mode <your goal>` (or `/desforge-mode lite <surgical fix>`) directly in chat; Antigravity auto-discovers `skills/desforge-mode/SKILL.md` and loads `rules/AGENTS.md` automatically.
- **Cursor:** Reference `@skills/desforge-mode/SKILL.md` or start your prompt with `/desforge-mode <your goal>` (or `/desforge-mode lite <surgical fix>`); workspace `AGENTS.md` routes multi-layer work through `/desforge-mode` and enforces `worker.md` on subagents.
- **Claude Code:** Run `/desforge-mode <your goal>` or `/desforge-mode lite <surgical fix>` (or `/desforge:desforge-mode` when loaded via `--plugin-dir`).
- **Codex:** Prompt `Use skills/desforge-mode/SKILL.md (/desforge-mode) to <your goal>` (or specify `Mode: Lite` for `<= 3`-file polish); Codex reads root `AGENTS.md` automatically and loads only the required specialist references on demand.

---

## Core Design Principles

1. **Research-First Originality (Zero AI Design Slop):** Agents never design from statistical LLM defaults. [`skills/creative-direction-anti-slop/SKILL.md`](skills/creative-direction-anti-slop/SKILL.md) mandates brand immersion, category saturation audits, cross-domain reference deconstruction (>= 50% non-SaaS), three orthogonal creative territories, and concept-to-token decision lineage before styling.
2. **Unified Operating Loop, Modular Depth:** Start any design or UI engineering task with [`skills/desforge-mode/SKILL.md`](skills/desforge-mode/SKILL.md) (backed by [`skills/design-system-orchestrator/SKILL.md`](skills/design-system-orchestrator/SKILL.md) and its 8 playbooks), or invoke any of the 14 specialized domain skills directly.
3. **Progressive Disclosure by Construction:** All 16 skills follow a strict three-tier loading model so agents load only the exact guidance and subset of the 54 references needed without polluting context windows.
4. **Verifiable Engineering Handoff:** Creative, visual, and behavioral decisions compile into concept-to-token lineage maps, W3C DTCG JSON tokens, OKLCH palettes with verified WCAG 2.2 / APCA contrast ratios, modular type scales, TypeScript component APIs, WAI-ARIA APG keyboard specs, and statistically powered A/B test plans.
5. **Zero-Dependency Deterministic Scripts:** All 6 validation, originality-audit, and calculation scripts use Python 3.9+ standard library only — no `pip install`, no external binaries, no flaky approximations.
6. **Ethical Persuasion & Privacy-by-Design:** Behavioral science and CRO patterns strictly enforce LGPD privacy-by-design parity and ban dark patterns (sludge).

---

## Installation & Setup

`desforge` conforms to the **Agent Plugins Specification 1.0.0** (`plugin.json`), includes a dedicated **Claude Code** mirror manifest (`.claude-plugin/plugin.json`), and ships a universal **`AGENTS.md`** routing contract.

### Antigravity

Clone `desforge` directly into Antigravity's global plugins directory (Antigravity reads root `plugin.json`, mounts `rules/AGENTS.md`, and discovers all 16 `skills/*/SKILL.md` files automatically):

```bash
git clone https://github.com/theb4w/desforge.git ~/.gemini/config/plugins/desforge
```

Then manage `desforge` live from Antigravity's Customizations page (no restart required).

### Claude Code

Claude Code reads `.claude-plugin/plugin.json` and resolves all 16 skills from root `skills/`:

```bash
git clone https://github.com/theb4w/desforge.git ~/plugins/desforge
claude --plugin-dir ~/plugins/desforge
```

Or register the repository through the Claude Code `/plugin` manager.

### Cursor

Clone `desforge` into your project or reference its skills and `AGENTS.md` from your workspace:

```bash
git clone https://github.com/theb4w/desforge.git .cursor/plugins/desforge
```

Cursor automatically picks up `AGENTS.md` guidance when placed at workspace root and loads `skills/*/SKILL.md` on demand.

### Codex

Codex natively reads `AGENTS.md` and discovers `skills/*/SKILL.md`:

```bash
git clone https://github.com/theb4w/desforge.git ~/.codex/plugins/desforge
```

Alternatively, symlink or copy the desired skill folders from `skills/` into `~/.codex/skills/` or your repository's `.agents/skills/` directory.

### Verify Your Installation

Run the zero-dependency plugin validator from the repository root:

```bash
python -B scripts/validate-plugin.py
```

---

## 8-Layer Design System Architecture

`desforge` organizes **25 disciplines** across **8 canonical Design System Layers**, **8 end-to-end playbooks**, **54 references**, and **6 Python scripts** — fronted by `/desforge-mode` and the cross-layer orchestrator (**16 skills total**):

```text
+-------------------------------------------------------------------------+
|               DEFAULT SINGLE-ENTRY MODE & WORKER CONTRACT               |
|         skills/desforge-mode/SKILL.md  +  skills/desforge-mode/worker.md|
+-------------------------------------------------------------------------+
                                    |
                                    v
+-------------------------------------------------------------------------+
|             CROSS-LAYER ORCHESTRATOR & 8 STRUCTURED PLAYBOOKS           |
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

## Complete 16-Skill Catalog

| Skill | Layer(s) | Scope & Disciplines |
| :--- | :--- | :--- |
| [`desforge-mode`](skills/desforge-mode/SKILL.md) | Cross-Layer Operating Mode | Default single-entry `/desforge-mode` operating loop covering Full Mode across all 8 workflow statuses (`Discover`, `Create`, `Convert`, `Audit`, `Improve / Redesign`, `Prototype`, `Build`, `Migrate / Govern`), Fast / Lite Mode (`/desforge-mode lite`) for surgical `<= 3`-file polish, phase gating, verification enforcement, and delegated subagent discipline via [`worker.md`](skills/desforge-mode/worker.md). |
| [`design-system-orchestrator`](skills/design-system-orchestrator/SKILL.md) | Cross-Layer | Master router, 8 end-to-end playbooks, cross-layer artifact handoff, and verification gates. |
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

## The 8 End-to-End Playbooks

All 8 playbooks live under `skills/design-system-orchestrator/playbooks/` and map 1:1 to the 8 `/desforge-mode` workflow statuses, coordinating multiple skills in a strict sequence with explicit handoff artifacts:

| Workflow Status | Playbook | Objective | Primary Skill Chain |
| :--- | :--- | :--- | :--- |
| **Discover** | [`brand-research-to-creative-direction.md`](skills/design-system-orchestrator/playbooks/brand-research-to-creative-direction.md) | Execute brand immersion, category saturation audits, cross-domain reference deconstruction (>= 50% non-SaaS), 3 orthogonal creative territories, and concept-to-token lineage before visual styling. | Brand Strategy (UVP/JTBD) → Creative Direction & Anti-Slop (Immersion, Saturation Audit, References, 3 Territories, Concept-to-Token Lineage) → Visual Foundations & Slop Audit |
| **Create** | [`greenfield-brand-and-ds.md`](skills/design-system-orchestrator/playbooks/greenfield-brand-and-ds.md) | Launch a cohesive, original brand identity and multi-layer design system from scratch. | Brand Strategy → Voice & Copy → Creative Direction & Anti-Slop → Visual Foundations → DTCG Tokens → Brand Assets → IA & Interaction → UI Components → WCAG 2.2 → Governance |
| **Convert** | [`landing-page-cro-architecture.md`](skills/design-system-orchestrator/playbooks/landing-page-cro-architecture.md) | Architect a high-converting, ethical landing page backed by behavioral science and statistical experimentation. | Brand Strategy (UVP/JTBD) → Behavioral Psychology & CRO → Copy & Visual Storytelling → Creative Direction & Anti-Slop → Visual Foundations → IA & Forms → Trust/LGPD → CWV & A/B Plan |
| **Audit** | [`ui-ux-full-audit.md`](skills/design-system-orchestrator/playbooks/ui-ux-full-audit.md) | Conduct a rigorous, severity-ranked audit across originality/anti-slop, heuristics, visual hierarchy, WCAG 2.2, performance, and ethical compliance. | Creative Direction & Slop Audit → Visual Foundations → Interaction & HCI → IA & Patterns → Accessibility (WCAG 2.2) → Trust/LGPD & Anti-Dark-Patterns → Web Performance |
| **Improve / Redesign** | [`improve-and-redesign.md`](skills/design-system-orchestrator/playbooks/improve-and-redesign.md) | Upgrade an existing screen, flow, or visual language without eroding brand equity or breaking established user habits. | Baseline Diagnostic & Slop Audit → Preserve-vs-Replace Equity Ledger → Creative Direction & Visual Foundations Refresh → DTCG Token & Component Updates → Interaction/IA Ergonomics → WCAG 2.2 & CWV Non-Regression |
| **Prototype** | [`design-exploration-prototype.md`](skills/design-system-orchestrator/playbooks/design-exploration-prototype.md) | Explore divergent, research-grounded visual and interaction concepts rapidly and validate interactive prototypes before production lock. | Rapid Brand Immersion & Cross-Domain References → Divergent Creative Territories → Verified Type/Contrast & Token Seed → Interactive Layout & Flow Prototypes → Critique Matrix & Promotion Spec |
| **Build** | [`component-spec-to-code.md`](skills/design-system-orchestrator/playbooks/component-spec-to-code.md) | Produce a production-ready component specification, token bindings, accessible markup, and Storybook CSF3 suite. | DTCG Tokens → Interaction & Ergonomics → Accessibility (WAI-ARIA APG) → UI Components Engineering |
| **Migrate / Govern** | [`ds-migration-and-governance.md`](skills/design-system-orchestrator/playbooks/ds-migration-and-governance.md) | Migrate a legacy UI codebase onto a tokenized, versioned, and governed design system without regressions. | DTCG Tokens → UI Components Engineering → Accessibility Audit → Governance (SemVer, RFCs, Deprecation, Adoption Metrics) |

---

## Executable Python Scripts (6 Stdlib-Only Gates)

Every script runs on **Python 3.9+** using only the Python standard library — zero external dependencies, deterministic CLI output, and JSON-friendly formatting for agent verification loops:

| Script Path | Capability | Example Invocation |
| :--- | :--- | :--- |
| [`scripts/validate-plugin.py`](scripts/validate-plugin.py) | Validates plugin manifests, schema compliance, frontmatter, `< 4,000` token budgets, `worker.md` presence, links, canonical coverage, and Python script syntax. | `python -B scripts/validate-plugin.py` |
| [`skills/creative-direction-anti-slop/scripts/audit_design_slop.py`](skills/creative-direction-anti-slop/scripts/audit_design_slop.py) | Audits HTML, CSS, design tokens, and copy specifications for AI design slop clichés, palette/font homogeneity, layout tropes, and missing concept-to-token lineage with deterministic scoring; auto-loads project-level `.desforgerc.json` calibration. | `python -B skills/creative-direction-anti-slop/scripts/audit_design_slop.py --help` |
| [`skills/visual-foundations-semiotics/scripts/generate_type_scale.py`](skills/visual-foundations-semiotics/scripts/generate_type_scale.py) | Generates modular typographic scales (`px`, `rem`, line-height, and fluid CSS `clamp()`) from a base size and ratio. | `python -B skills/visual-foundations-semiotics/scripts/generate_type_scale.py --help` |
| [`skills/visual-foundations-semiotics/scripts/check_color_contrast.py`](skills/visual-foundations-semiotics/scripts/check_color_contrast.py) | Evaluates foreground/background color pairs against WCAG 2.2 (AA/AAA) and APCA (`Lc`) thresholds. | `python -B skills/visual-foundations-semiotics/scripts/check_color_contrast.py --help` |
| [`skills/design-tokens-architecture/scripts/validate_dtcg_tokens.py`](skills/design-tokens-architecture/scripts/validate_dtcg_tokens.py) | Validates W3C DTCG JSON files for valid `$type`/`$value` definitions, alias resolution, and cycle detection. | `python -B skills/design-tokens-architecture/scripts/validate_dtcg_tokens.py --help` |
| [`skills/web-performance-analytics-ab/scripts/ab_sample_size.py`](skills/web-performance-analytics-ab/scripts/ab_sample_size.py) | Computes required sample size per variant, statistical power, and estimated experiment runtime for A/B tests. | `python -B skills/web-performance-analytics-ab/scripts/ab_sample_size.py --help` |

### Project-Level Calibration (`.desforgerc.json`)

Real-world brands sometimes have intentional, researched visual or domain choices—such as a trademarked hue, an established sans-serif paired deliberately with an editorial display font, domain-specific vocabulary, or a denser analytical workspace—that should not trigger false positives in `audit_design_slop.py`.

Copy [`skills/creative-direction-anti-slop/assets/desforgerc.template.json`](skills/creative-direction-anti-slop/assets/desforgerc.template.json) to `.desforgerc.json` at your project root. `audit_design_slop.py` automatically discovers `.desforgerc.json` and applies calibrated project rules without weakening anti-slop enforcement:

- **Justified Exceptions (`allowFonts`, `allowColors`, `allowPhrases`, `ruleOverrides`)**: Declare explicit project-approved font families, hex/token colors, domain phrases, or per-rule overrides (`off`, `warn`, `error`) paired with a documented brand rationale.
- **Calibrated Density Thresholds (`thresholds`)**: Tune per-file and bundle density thresholds (`roundedBentoPerFile`, `roundedBentoBundleDensity`, `backdropBlurPerFile`, `backdropBlurBundleDensity`, `accentClusterMinHits`) alongside `minScore`, `mode` (`full` or `lite`), and `ignorePaths` to match your product's verified UI profile.

Any violation not backed by a justified `.desforgerc.json` entry still fails `audit_design_slop.py`—and inside `/desforge-mode lite`, triggers immediate auto-escalation to Full Mode.

---

## Progressive Disclosure Architecture

`desforge` is engineered to scale across **16 modular skills**, **8 end-to-end playbooks**, **54 deep references**, **6 executable scripts**, and **25 disciplines** without overwhelming agent context windows:

1. **Tier 1 — Frontmatter Discovery:** Each skill declares a tight `name` and trigger-oriented `description` in YAML frontmatter. Agents scan metadata across all 16 skills at negligible token cost.
2. **Tier 2 — Focused Skill Manuals (`SKILL.md`):** Activated skills stay strictly under **4,000 tokens**, presenting actionable frameworks, decision matrices, anti-patterns, and exact handoff contracts.
3. **Tier 3 — On-Demand References, Playbooks, Worker Prompts & Scripts:** All 54 reference catalogs, reusable assets, 8 multi-skill playbooks, the delegated `worker.md` prompt, and all 6 executable Python calculators live alongside their owning skills and are loaded or run only when the active task requires them.

---

## License

MIT
