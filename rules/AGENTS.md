# desforge — Antigravity Operating Rules (Anti-AI-Slop Brand & UI/UX Engineering)

When performing Brand Design, UI/UX Architecture, Landing Page CRO, Product Redesigns, Exploratory Prototyping, Component Engineering, Accessibility Audits, or Design System Governance with `desforge`, enforce these non-negotiable standards:

## 1. Default Operating Mode, Progressive Disclosure & Delegation

- Default to `/desforge-mode` (`skills/desforge-mode/SKILL.md`) or `design-system-orchestrator` (`skills/design-system-orchestrator/SKILL.md`) for multi-layer initiatives and route strictly to the matching workflow status and playbook:
  - **Discover:** `brand-research-to-creative-direction`
  - **Create:** `greenfield-brand-and-ds`
  - **Convert:** `landing-page-cro-architecture`
  - **Audit:** `ui-ux-full-audit`
  - **Improve / Redesign:** `improve-and-redesign`
  - **Prototype:** `design-exploration-prototype`
  - **Build:** `component-spec-to-code`
  - **Migrate / Govern:** `ds-migration-and-governance`
- Whenever delegating scoped or parallel work to subagents or workers, inject `skills/desforge-mode/worker.md` along with the exact specialist skill, reference paths, and verification commands for that slice.
- Never bulk-load all 16 `desforge` skills upfront. Always read the required Tier 3 `references/*.md` files before applying a discipline; never rely on vague recall.

## 2. Anti-AI-Slop & Research-First Originality (Mandatory Gate)

- Never generate brand identities, art direction, color palettes, typography pairings, or page layouts from LLM training-prior clichés (generic SaaS heroes, recycled bento grids, indigo/violet-on-slate glassmorphism, unmotivated Inter-everywhere stacks, decorative pill badges, emoji icons, or hollow AI marketing buzzwords).
- Before selecting colors, typefaces, grids, or surface styling in Full Mode, activate `creative-direction-anti-slop` and produce all five pre-styling artifacts:
  1. **Brand Immersion & Cultural Study** (cultural codes, domain artifacts, creative tension).
  2. **Category Visual Saturation Audit** (mapping incumbent competitor visual clichés to ban).
  3. **Cross-Domain Reference Deconstruction** (`>= 50%` non-SaaS references analyzed across 6 structural axes for grammar rather than surface copying).
  4. **3 Orthogonal Creative Territories** (divergent conceptual directions across `>= 4` structural axes with explicit critique and locked thesis).
  5. **Concept-to-Token Decision Lineage** (linking every styling decision back to a researched brand truth and academic foundation principle).
- **Fast / Lite Mode (`/desforge-mode lite`) — Surgical Exception:** For localized `<= 3`-file edits inside an established brand and design token system (single-component spacing/focus/contrast polish, localized Baymard microcopy, ARIA keyboard bugfixes, or targeted responsive fixes) with zero net-new brand direction and zero consent/LGPD, billing, checkout, or destructive flow redesigns, use a 2-line Turn-1 micro-lock to skip the five pre-styling creative artifacts and bulk Tier 3 sweeps.
- **Fast / Lite Floors & Auto-Escalation:** Lite Mode never relaxes 100% existing token consumption, WCAG 2.2 AA, WAI-ARIA APG keyboard/focus parity, zero AI slop, zero dark patterns/LGPD parity, or targeted `python -B` script verification—and MUST auto-escalate to Full Mode if scope exceeds `3` files, introduces net-new visual direction, touches regulated/high-risk flows, or fails `audit_design_slop.py` without a justified `.desforgerc.json` exception.

## 3. Verifiable Engineering Handoff, Accessibility & Ethics

- Deliver machine-readable engineering artifacts: W3C DTCG JSON tokens, OKLCH palettes with verified WCAG 2.2 / APCA contrast, modular/fluid `clamp()` typography scales, strict TypeScript component contracts, WAI-ARIA APG keyboard specs, and statistically powered A/B plans.
- Enforce **WCAG 2.2 Level AA** as a hard release gate across contrast, keyboard navigation, focus visibility, semantics, touch targets, and `prefers-reduced-motion`.
- Enforce **zero dark patterns (sludge)** and **LGPD Privacy-by-Design parity** (equal visual prominence and 1-click depth for Accept and Reject consent choices).

## 4. Deterministic Verification Scripts (6 Gates)

Run the relevant stdlib-only Python scripts (with `python -B`) from the `desforge` plugin root whenever authoring or auditing deliverables:

- `scripts/validate-plugin.py` (plugin manifest parity, frontmatter, `< 4,000` token budgets, `worker.md`, and canonical coverage)
- `audit_design_slop.py` (anti-AI-slop & concept-to-token creative lineage gate; auto-loads `.desforgerc.json` justified exceptions and per-file density calibration)
- `generate_type_scale.py` (modular & WCAG 1.4.4 fluid `clamp()` scales)
- `check_color_contrast.py` (WCAG 2.2 + APCA `Lc` contrast verification)
- `validate_dtcg_tokens.py` (W3C DTCG schema, alias, cycle, and tier validation)
- `ab_sample_size.py` (two-proportion z-test power, runtime, and SRM checks)
