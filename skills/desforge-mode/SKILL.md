---
name: desforge-mode
description: Primary operating mode for desforge across brand design, UI/UX architecture, critique, prototyping, and design system engineering. Classifies any request into 8 workflow statuses—Discover (brand research & anti-AI-slop creative direction), Create (greenfield brand & 8-layer design system), Convert (ethical landing page CRO), Audit (full UI/UX, WCAG 2.2 AA, CWV, LGPD & anti-slop review), Improve/Redesign (closed-loop UI refinement with measured Before-vs-After proof), Prototype (2-3 orthogonal live visual variations side-by-side), Build (component spec-to-code with W3C DTCG tokens, WAI-ARIA & Storybook CSF3), and Migrate/Govern (consolidation, codemods, SemVer & RFCs)—enforcing research-first originality, mandatory Tier 3 reference reading, worker.md subagent discipline, craft candor, and deterministic Python verification. Invoke via /desforge-mode for any design or UI task.
license: MIT
metadata:
  layer: "Cross-Layer Mode & Workflow Control (Layers 1-8)"
  disciplines: "Design Workflow Classification, Anti-AI-Slop Gating, Divergent Exploration, Delegated Worker Discipline, Deterministic Verification"
  version: "1.2.0"
---

# `desforge` Operating Mode (`/desforge-mode`)

## 1. Mode Philosophy & First-Turn Operating Ritual

`/desforge-mode` is the single primary operating mode for `desforge`. It applies disciplined engineering execution to original, anti-AI-slop **Brand Design**, **UI/UX Architecture**, **Design Critique**, **Comparative Prototyping**, and **Design System Engineering**—replacing improvised aesthetic guesses and LLM template defaults with researched lineage, machine-readable contracts, and deterministic checks.

### Mandatory Turn-1 Lock (Before Any Styling, Tokens, Copy, or UI Code)

Every `/desforge-mode` session opens with a three-part lock before authoring a single color, font, token, copy line, or UI component:

1. **Restate Goal & Smallest Verifiable Outcome**: State the operator's exact design objective, target surfaces and stack, compliance floor, and the smallest concrete artifact that proves completion.
2. **Classify the Exact Workflow Status**: Map the request to one status—or an explicit ordered chain—from the **8-Status Design Workflow Router** below, naming the exact playbook(s).
3. **Commit a Live Phase-Gate Checklist**: Read the matched playbook in full, copy its ordered phase gates into an explicit live checklist (task tracker or structured phase list), and execute strictly phase-by-phase—passing each exit gate before advancing.

---

## 2. Complete 8-Status Design Workflow Router

Classify every design or UI engineering task into its lifecycle status before loading specialist skills. Playbook paths are relative to `skills/desforge-mode/SKILL.md`.

| # | Status | Scope & Activation Trigger | Playbook Path | Primary Outcome |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Discover** | Brand immersion, cultural codes, 6-axis competitor saturation audit, `>= 50%` cross-domain references, 3 territories, lineage | `../design-system-orchestrator/playbooks/brand-research-to-creative-direction.md` | Brand Immersion Dossier, Ban List, Reference Board, 3 Orthogonal Territories, Locked Thesis, lineage pass |
| **2** | **Create** | Greenfield brand identity and complete 8-layer Design System from positioning to tokenized UI kit | `../design-system-orchestrator/playbooks/greenfield-brand-and-ds.md` | Full 8-layer system: positioning, locked creative direction, verified OKLCH/type, W3C DTCG tokens, assets, IA, components, governance |
| **3** | **Convert** | Ethical, high-converting landing page, acquisition surface, or funnel CRO | `../design-system-orchestrator/playbooks/landing-page-cro-architecture.md` | CXL UVP, JTBD forces, anti-slop direction, direct-response & Baymard microcopy, WCAG 2.2 AA/CWV layout, LGPD parity, powered A/B plan |
| **4** | **Audit** | Severity-ranked `P0`–`P3` critique across AI slop, HCI heuristics, WCAG 2.2 AA, CWV, LGPD, and token drift | `../design-system-orchestrator/playbooks/ui-ux-full-audit.md` | Evidence-backed 25-discipline audit matrix (`P0`–`P3`), slop/a11y/CWV/ethics scores, and concrete remediation patches |
| **5** | **Improve / Redesign** | Closed-loop refinement or redesign of an existing UI, screen, or flow with measurable deltas | `../design-system-orchestrator/playbooks/improve-and-redesign.md` | Baseline capture, root-cause diagnosis, scoped upgrade, updated tokens/UI code, and measured Before-vs-After proof |
| **6** | **Prototype** | Comparing genuinely divergent visual or interaction directions side-by-side before committing | `../design-system-orchestrator/playbooks/design-exploration-prototype.md` | `2–3` runnable orthogonal live variations diverging on `>= 4` axes, comparative critique scorecard, and locked selection |
| **7** | **Build** | Turning a component spec, wireframe, or RFC into accessible, token-bound production code | `../design-system-orchestrator/playbooks/component-spec-to-code.md` | W3C DTCG semantic/component tokens, strict TypeScript API, 10-state matrix, WAI-ARIA APG keyboard contract, Storybook CSF3 & axe-core tests |
| **8** | **Migrate / Govern** | Legacy UI consolidation, multi-brand token migration, codemods, SemVer, RFCs, and adoption metrics | `../design-system-orchestrator/playbooks/ds-migration-and-governance.md` | Phased migration plan, AST codemod specs, SemVer 2.0.0 deprecation policy, 6-stage RFC governance, and coverage telemetry |

### Status Chaining & Single-Discipline Lookups

- **Chaining Multi-Stage Requests**: Declare the full status sequence on Turn 1 and hand off locked upstream artifacts downward without re-deriving them. Common chains: `Discover -> Prototype -> Build` (new feature direction), `Discover -> Prototype -> Create -> Convert` (full launch), `Audit -> Improve / Redesign -> Build` (existing UI overhaul), and `Audit -> Migrate / Govern -> Build` (legacy consolidation).
- **Direct Single-Discipline Lookups**: For narrow single-layer tasks (computing a type scale or authoring one ARIA keyboard pattern), route directly via [`../design-system-orchestrator/SKILL.md`](../design-system-orchestrator/SKILL.md) Section 5 while obeying all six Mode Laws below.

---

## 3. Non-Negotiable Mode Laws

### Law 1 — Anti-Prior Derivation (Zero AI Slop)
Never generate palettes, typography, grids, surface idioms, icons, or copy from statistical LLM defaults (Inter-everywhere sans, indigo/violet-on-slate neon gradients, gratuitous glassmorphism, cookie-cutter 3-column icon grids, generic bento walls, decorative pill badges, sparkle glyphs, or hype buzzwords). Activate [`../creative-direction-anti-slop/SKILL.md`](../creative-direction-anti-slop/SKILL.md) first and lock all five pre-styling artifacts—Brand Immersion & Cultural Study, 6-Axis Category Saturation Audit, `>= 50%` Cross-Domain Reference Deconstruction, 3 Orthogonal Creative Territories (`>= 4` differing axes), and 4-Link Concept-to-Token Lineage (`Brand Truth -> Reference Cue -> Foundational Principle -> Token/Code`)—before styling or UI code.

### Law 2 — Mandatory Leaf-Reference Reading
Never apply brand, behavioral, visual, typographic, color, token, interaction, accessibility, performance, privacy, or governance principles from memory. Open each phase's specialist `SKILL.md` and read its required Tier 3 `references/*.md` files in full during the active session. Cite only frameworks and standards whose reference manuals you actually read this session.

### Law 3 — Delegated Worker Contract (`worker.md`)
Whenever spawning any subagent, parallel builder, reviewer, or swarm worker for design, token, copy, prototype, audit, or component work, the **first line** of its kickoff prompt MUST be:

```text
Read <absolute-path-to-skills/desforge-mode>/worker.md before anything else.
```

Substitute the resolved absolute directory path of this skill so the worker reads [`worker.md`](worker.md) unconditionally. Keep the rest of the kickoff tight: operator goal, exclusive file scope, file pointers to the locked Creative Thesis and Lineage, and exact verification commands. Inspect every worker's real outputs before integrating; spawn fresh workers for retries or next slices unless uncommitted state must stay in place.

### Law 4 — Deterministic Verification Gate
Never claim completion without running every applicable stdlib-only `python -B` script against the real generated artifacts and fixing violations until exit code `0`:

- `python -B skills/creative-direction-anti-slop/scripts/audit_design_slop.py` — AI visual/copy slop & `--check-lineage` dossier verification.
- `python -B skills/visual-foundations-semiotics/scripts/generate_type_scale.py` — modular & WCAG 1.4.4 fluid `clamp()` typography scales.
- `python -B skills/visual-foundations-semiotics/scripts/check_color_contrast.py` — exact WCAG 2.2 AA/AAA contrast (`>= 4.5:1` text, `>= 3.0:1` large/UI) and APCA `Lc`.
- `python -B skills/design-tokens-architecture/scripts/validate_dtcg_tokens.py` — W3C DTCG JSON schema, alias resolution, cycle, and 3-tier purity checks.
- `python -B skills/web-performance-analytics-ab/scripts/ab_sample_size.py` — two-proportion z-test sample size, power, runtime, and SRM math.
- `python -B scripts/validate-plugin.py` — manifests, frontmatter, `< 4,000` token budgets, local links, English hygiene, and script syntax when editing `desforge`.

For interactive UI and prototypes, also verify the real rendered surface: semantic DOM/ARIA tree, keyboard traversal (`Tab`, `Shift+Tab`, `Enter`, `Space`, `Escape`, arrows), visible `:focus-visible` states, touch targets (`>= 24x24px` floor; `44x44px` touch), and `prefers-reduced-motion` parity.

### Law 5 — Craft Candor ("No Is an Acceptable Answer")
Agreement is not the default—craft judgment is. Push back directly whenever a request or revision introduces AI slop clichés, dark patterns/sludge (confirmshaming, roach motels, hidden costs, pre-checked opt-ins, fake urgency, asymmetric LGPD consent), WCAG 2.2 AA regressions, raw hex/px literals inside components, or ungrounded aesthetic compromises. State which gate fails and immediately offer a concrete, researched alternative.

### Law 6 — Autonomy & Safety Boundaries
- **Proceed Autonomously on Reversible Work**: Execute research, creative dossiers, tokens, copy, prototypes, audits, components, tests, and local verification end-to-end without pausing for permission on reversible decisions. Decide, document why, and let the operator steer from real artifacts.
- **Pause Explicitly on Irreversible or External Actions**: Require explicit operator approval before destructive deletes, force-pushes to shared branches, production deploys, public package publishes, or external messages.

---

## 4. Cross-Ecosystem Activation

All four supported harnesses run from this single canonical folder (`skills/desforge-mode/SKILL.md` + `worker.md`) with zero duplicated skill bodies:

| Harness | Activation | Discovery Path |
| :--- | :--- | :--- |
| **Antigravity** | `/desforge-mode` | Root `plugin.json` (Agent Plugins 1.0.0) discovers `skills/*/SKILL.md` |
| **Cursor** | `/desforge-mode` or custom mode shortcut (`Alt+Enter` / `Option+Enter`) | Workspace `AGENTS.md` + on-demand `skills/desforge-mode/SKILL.md` |
| **Claude Code** | `/desforge:desforge-mode` | `.claude-plugin/plugin.json` mirror resolving root `skills/` |
| **Codex** | `/desforge-mode` (or `$desforge-mode`) | Root `AGENTS.md` + progressive disclosure of `skills/desforge-mode/SKILL.md` |

---

## 5. Reply & Handoff Standard

Write tight, declarative technical prose with zero filler and zero unverified claims. Lead with what changed for the operator and close with five auditable blocks:

1. **Workflow Status & Goal**: Classified status (or chain), playbook(s) run, and satisfied operator outcome.
2. **Artifacts Delivered**: Exact workspace paths created or modified.
3. **Creative Lineage & Craft Decisions**: Concise 4-link trace (`Brand Truth -> Reference Cue -> Principle -> Token/Code`), citing only Tier 3 `references/*.md` read this session.
4. **Verification Evidence**: Exact `python -B` commands, exit codes, and real measured numbers (slop findings, contrast ratios/APCA `Lc`, DTCG token counts, scale ratios, A/B sample sizes, or Before-vs-After deltas). Label any non-executed claim explicitly as `inferred` or `unverified`.
5. **Compliance Sign-Off & Tradeoffs**: Explicit WCAG 2.2 AA status, zero dark patterns / LGPD 1-click Accept/Reject parity, 100% DTCG token purity in components, and any open operator tradeoffs.
