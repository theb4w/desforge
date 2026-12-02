# Design Principles Charter (Falsifiable Trade-Off Specification)

> **Usage**: Ratify 3 to 5 strictly ranked principles using the polarized **"X even over Y"** format. Every principle must pass the `>= 80/100` Falsifiability Rubric in `references/brand-architecture-and-principles.md` and include a binary PR/design-critique verification gate.

---

## 1. Charter Rules & Tie-Breaking Protocol

1. **Strict Priority Order**: Principles are ranked `P1` through `P4`. When two principles conflict in a design critique or engineering pull request, the higher-ranked principle (`P1 > P2 > P3 > P4`) wins automatically without executive escalation.
2. **Mandatory Trade-Off**: Every principle explicitly names a desirable quality we intentionally sacrifice when conflict arises.
3. **Enforcement Point**: Reviewers cite the principle ID (for example, `Charter P1`) in Figma comments and GitHub pull-request reviews as a blocking or advisory gate.

---

## 2. Ratified Design Principles (Ranked Hierarchy)

### P1: Verifiable Accuracy Even Over Visual Minimalism
- **Polarizing Trade-Off**: Prioritize unambiguous data provenance, units, timestamps, and reconciliation state even over ultra-sparse, stripped-down minimalist aesthetics.
- **Explicit Sacrifice**: We decline to hide currency codes, timezone qualifiers, or calculation sources behind hover tooltips just to make a card look cleaner in marketing screenshots.
- **Operational PR / Critique Test**: Every monetary figure, status badge, or computed total displays its unit/currency, last-synced timestamp (or live state), and a one-click drill-down to underlying source records.
- **Exception Threshold**: Executive summary KPI sparklines on viewports `< 480px` may collapse secondary timestamps into an accessible `aria-describedby` toggle while preserving currency codes visibly.
- **Rubric Score**: `96 / 100` (Falsifiable: 25, Ranked: 20, Observable: 25, Domain-Specific: 15, Bounded: 11).

### P2: Keyboard & Batch Throughput Even Over First-Time Decorative Onboarding
- **Polarizing Trade-Off**: Prioritize high-frequency daily workflow speed (keyboard navigation, bulk actions, persistent filter state) even over elaborate animated walkthroughs for day-one visitors.
- **Explicit Sacrifice**: We decline to add multi-step full-screen product tours or oversized hero illustrations inside authenticated workspace views.
- **Operational PR / Critique Test**: Every primary table, reconciliation queue, and approval flow supports full keyboard traversal (`ArrowUp`/`ArrowDown`, `Enter`, `Space`, `Cmd+K`), retains URL-synced filter state across reloads, and executes bulk approvals in `<= 2` interactions.
- **Exception Threshold**: First-run empty states before any data source is connected may present a focused 3-step checklist card with a live read-only sample dataset option.
- **Rubric Score**: `95 / 100`.

### P3: Reversible Execution Even Over Blocking Confirmation Modals
- **Polarizing Trade-Off**: Prioritize instant action execution paired with deterministic undo and audit trails even over defensive "Are you sure?" modal dialogs on routine mutations.
- **Explicit Sacrifice**: We decline to interrupt operator flow with confirmation popups for reversible actions such as categorizing transactions, archiving drafts, or dismissing reconciliation suggestions.
- **Operational PR / Critique Test**: Soft-deletes, bulk tag assignments, and draft status changes execute optimistically and render a `6-second` accessible live-region Undo toast (`role="status"`). Blocking confirmation modals are permitted exclusively for irreversible external actions (posting locked period journals, revoking production API keys, deleting legal entities).
- **Exception Threshold**: Actions affecting `> 50` records simultaneously require a compact inline impact summary before submission.
- **Rubric Score**: `94 / 100`.

### P4: Semantic Clarity Even Over Cross-Product Layout Symmetry
- **Polarizing Trade-Off**: Prioritize domain-accurate layout density and visual hierarchy for the active job even over forcing identical card grids across unrelated product modules.
- **Explicit Sacrifice**: We decline to force high-density ledger tables into spacious marketing-style card layouts merely to look uniform alongside settings pages.
- **Operational PR / Critique Test**: High-frequency operational views adhere to compact `4px` base grid density (`32px–36px` row/control heights) while low-frequency configuration and legal consent flows use comfortable `8px` spacing and wider line heights (`1.5`), both consuming identical Layer 3 semantic tokens.
- **Exception Threshold**: Primary global navigation chrome and utility headers remain locked across all modules to preserve spatial muscle memory (Jakob's Law).
- **Rubric Score**: `92 / 100`.

---

## 3. Design Critique & PR Review Gate Checklist

Copy this checklist into pull request templates and Figma review headers:

- [ ] **P1 Verified**: All numeric/status outputs show explicit units, state provenance, and zero hidden mystery abbreviations.
- [ ] **P2 Verified**: Primary workflow actions are keyboard-accessible, URL-stateful, and free of blocking celebratory fluff.
- [ ] **P3 Verified**: Reversible mutations use optimistic execution + Undo toast; blocking modals are restricted to irreversible actions.
- [ ] **P4 Verified**: Layout density matches task frequency without breaking global navigation consistency or Layer 3 semantic token bindings.
- [ ] **Anti-Platitude Check**: No review decision was justified with subjective words ("cleaner", "more modern", "pops more") without citing `P1–P4`.
