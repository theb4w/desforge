---
name: interaction-ergonomics-ux-laws
description: Layer 5 Interaction, Ergonomics & UX Laws specialist for desforge. Operationalizes all 28 empirical Laws of UX (Fitts, Hick-Hyman, Jakob, Miller/Cowan, Tesler, Postel, Doherty <= 400ms, Peak-End, Von Restorff, Zeigarnik, Goal-Gradient, Serial Position, Cognitive Load, Gestalt grouping, Working Memory); classical university HCI frameworks (Don Norman's Affordances/Signifiers/Gulfs/Error Taxonomy, Jakob Nielsen's 10 Usability Heuristics with 0-4 severity scale, Ben Shneiderman's 8 Golden Rules, Bastien & Scapin's 8 Ergonomic Criteria and 18 sub-criteria); Interaction Design (5 IxD dimensions, Dan Saffer's 4-part microinteractions, 12 Disney motion principles adapted to UI, prefers-reduced-motion); and mobile-first digital ergonomics (Hoober's 49%/36%/15% grip telemetry, thumb zones, WCAG 24px / HIG 44pt / Material 48dp targets). Invoke when auditing usability, designing interaction flows, choreographing motion, or engineering touch ergonomics.
license: MIT
metadata:
  layer: "Layer 5: Interaction, Ergonomics & Information Architecture"
  disciplines: "Laws of UX, Classical HCI & Digital Ergonomics"
  version: "1.0.0"
---

# Interaction, Ergonomics & UX Laws (`interaction-ergonomics-ux-laws`)

## 1. Role & Scope

`interaction-ergonomics-ux-laws` owns the **Interaction, Ergonomics & Human-Computer Interaction (HCI)** half of **Layer 5: Interaction, Ergonomics & Information Architecture** in the `desforge` design system. It bridges upstream visual foundations (Layer 2), design tokens (Layer 3), and brand assets (Layer 4) with downstream information architecture (Layer 5 peer), UI component engineering (Layer 6), and accessibility/performance release gates (Layer 7).

It governs four complete, evidence-based bodies of knowledge across four specialized reference manuals:
1. **All 28 Empirical Laws of UX**: Quantitative motor-control laws (Fitts's Law, Hick-Hyman Law, Doherty Threshold), cognitive capacity laws (Miller/Cowan, Cognitive Load, Chunking, Working Memory, Choice Overload), behavioral and motivational laws (Peak-End Rule, Zeigarnik Effect, Goal-Gradient Effect, Von Restorff Effect, Flow, Paradox of the Active User, Confirmation Bias), perceptual Gestalt laws (Prägnanz, Proximity, Common Region, Similarity, Uniform Connectedness, Common Fate), and engineering/system laws (Jakob's Law, Tesler's Law, Postel's Law, Aesthetic-Usability Effect, Pareto Principle, Parkinson's Law, Serial Position Effect).
2. **Classical University HCI Frameworks**: Don Norman's action cycle, affordances, signifiers, constraints, conceptual models, gulfs of execution/evaluation, error taxonomy, and forcing functions; Jakob Nielsen's 10 Usability Heuristics with 0–4 severity scoring; Ben Shneiderman's 8 Golden Rules of Interface Design; and Bastien & Scapin's 8 Ergonomic Criteria with all 18 sub-criteria (INRIA Technical Report No. 156).
3. **Interaction Design (IxD), Microinteractions & Motion Choreography**: Gillian Crampton Smith and Kevin Silver's 5 Dimensions of Interaction Design, Dan Saffer's 4-part microinteraction architecture (Trigger, Rules, Feedback, Loops & Modes), all 12 Disney animation principles adapted to GPU-composited UI choreography, motion duration/easing tokens, and `prefers-reduced-motion` fallbacks.
4. **Mobile-First Digital Ergonomics**: Steven Hoober's empirical handheld grip distribution (`49%` one-handed, `36%` cradled, `15%` two-handed), thumb-zone reachability mapping, center-out visual and touch accuracy, cross-platform touch target floors (`24px` WCAG 2.2 AA minimum, `44pt` Apple HIG, `48dp` Material Design), safe-area insets, and pointer/input modality adaptation (`pointer: coarse` vs. `pointer: fine`).

---

## 2. Non-Negotiable Constraints

1. **Deterministic Touch & Pointer Ergonomic Floors**:
   - Every interactive control MUST meet or exceed **WCAG 2.2 SC 2.5.8** (`24×24 CSS px` absolute floor) and target platform ergonomic standards: **`44×44pt`** (Apple HIG) and **`48×48dp`** (Material Design) on touch viewports (`@media (pointer: coarse)`), with **`>= 8px`** spacing between adjacent interactive targets to prevent fat-finger mis-taps.
   - Destructive controls MUST be physically separated from primary affirmative controls and placed outside accidental thumb-swipe corridors or protected by explicit forcing functions/undo.
2. **Doherty Threshold & Perceived Latency Budgets (`<= 400ms`)**:
   - Direct manipulation feedback (button press, toggle, drag, focus ring) MUST register within **`<= 100ms`** to feel instantaneous.
   - Interactive system responses MUST complete or transition to deterministic progress feedback within **`<= 400ms`** (Doherty & Thadani, 1982). Operations exceeding `400ms` MUST display skeleton placeholders, optimistic UI updates, or determinate progress indicators with cancellation controls.
3. **Motion Safety & `prefers-reduced-motion` Parity**:
   - UI animations MUST animate GPU-composited properties only (`transform`, `opacity`, `clip-path`) to avoid main-thread layout thrashing and protect INP/CLS budgets.
   - Every non-essential spatial transition, spring, or parallax effect MUST implement an explicit `@media (prefers-reduced-motion: reduce)` fallback that preserves state communication via instant transitions or short opacity crossfades (`<= 150ms`) without removing functional feedback.
4. **Classical HCI & Anti-Dark-Pattern Mandate**:
   - Every interface action MUST preserve **Bastien & Scapin Explicit User Control** and **Shneiderman's Reversal of Actions**: no silent auto-submissions, no unrequested modal interruptions, no hidden mode switches without persistent signifiers, and no asymmetric cancellation or artificial friction ("sludge").
   - Complexity MUST be absorbed by the system (Tesler's Law) via sensible defaults, Postel-compliant input parsing, and progressive disclosure rather than pushed onto the user's working memory.
5. **Mandatory Leaf-Reference Reading**:
   - Never cite UX laws, HCI heuristics, motion curves, or touch thresholds from memory. Read the exact reference manual(s) in Section 4 before authoring any interaction specification, heuristic audit, or ergonomic review.

---

## 3. Step-by-Step Execution Workflow

Execute Layer 5 interaction and ergonomics work in six deterministic stages:

### Step 1: Upstream Context & Behavioral Lock
Inspect upstream constraints before designing or auditing interactions:
- Behavioral psychology, cognitive load budgets, and anti-sludge rules from `../behavioral-psychology-cro/SKILL.md`.
- Visual hierarchy, spacing grids, and typography scales from `../visual-foundations-semiotics/SKILL.md`.
- Semantic motion, spacing, and elevation tokens from `../design-tokens-architecture/SKILL.md`.

### Step 2: Empirical UX Laws Audit & Specification
Read `references/laws-of-ux-complete.md`. Evaluate or specify target flows against all applicable laws among the 28 Laws of UX:
- Compute Fitts's Law target sizing/distance budgets and Hick-Hyman decision-tree branching limits.
- Verify Working Memory (Cowan `4 ± 1` chunks) and Cognitive Load caps on forms, navigation, and dashboards.
- Enforce Postel's Law input forgiveness, Tesler's Law default absorption, Doherty `<= 400ms` feedback, and Peak-End / Goal-Gradient completion choreography.

### Step 3: Classical HCI & Ergonomic Heuristic Inspection
Read `references/classical-hci-heuristics.md`. Run a structured multi-framework evaluation:
- Map **Don Norman's** Affordances, Signifiers, Constraints, Natural Mappings, Conceptual Model alignment, Gulfs of Execution/Evaluation, and Slip vs. Mistake error prevention (including Forcing Functions).
- Score every defect against **Jakob Nielsen's 10 Usability Heuristics** using the `0–4` severity scale (`0 = Not a usability problem`, `1 = Cosmetic`, `2 = Minor`, `3 = Major`, `4 = Catastrophic`).
- Verify compliance with **Ben Shneiderman's 8 Golden Rules** and all **8 Bastien & Scapin Ergonomic Criteria (18 sub-criteria)**.

### Step 4: IxD, Microinteractions & Motion Choreography
Read `references/ixd-microinteractions-motion.md`. Specify:
- All **5 Dimensions of IxD** (Words, Visual Representations, Physical Objects/Space, Time, Behavior).
- **Dan Saffer's 4-Part Microinteraction Model** (Trigger, Rules, Feedback, Loops & Modes) for every stateful control and transition.
- Motion choreography grounded in the **12 Disney Animation Principles adapted to UI**, binding exact duration (`100–350ms`), cubic-bezier / spring physics, and mandatory `@media (prefers-reduced-motion: reduce)` fallbacks.

### Step 5: Mobile-First Digital Ergonomics & Touch Architecture
Read `references/digital-ergonomics-mobile-first.md`. Specify:
- Handheld reachability placement using **Hoober's 49%/36%/15% grip telemetry**, thumb-zone arcs, and center-out visual/touch accuracy.
- Cross-platform hit-target geometry (`>= 44×44pt` iOS, `>= 48×48dp` Android, `>= 24×24 CSS px` WCAG 2.2 AA floor, `>= 8px` target separation), safe-area insets (`env(safe-area-inset-*)`), and responsive pointer media queries (`pointer: coarse` vs. `pointer: fine`).

### Step 6: Specification Packaging & Downstream Handoff
Package verifiable engineering specs (CSS rules, React state contracts, severity-ranked audit tables, motion token tables) and hand off explicitly:
- Navigation structures, forms, and screen-state machines -> `../information-architecture-patterns/SKILL.md`
- Component state machines, interactive anatomy, and Storybook interaction tests -> `../ui-components-engineering/SKILL.md`
- WCAG 2.2 AA keyboard navigation, focus management, and target-size verification -> `../accessibility-wcag-audit/SKILL.md`
- INP (`<= 200ms`), CLS (`<= 0.1`), and animation main-thread profiling -> `../web-performance-analytics-ab/SKILL.md`

---

## 4. Reference Routing Matrix (Mandatory Leaf Reading)

| Task / Trigger Scenario | Mandatory Reference to Read First | Core Frameworks & Outputs |
| :--- | :--- | :--- |
| Applying or auditing cognitive, motor, behavioral, perceptual, or system UX laws across flows, forms, menus, or dashboards | `references/laws-of-ux-complete.md` | All 28 Laws of UX individually specified with origin/author, formulas (Fitts, Hick-Hyman, Miller/Cowan, Doherty `<= 400ms`), UI implications, CSS/React patterns, and failure modes |
| Running a formal heuristic evaluation, diagnosing human error (slips vs. mistakes), or auditing ergonomic criteria | `references/classical-hci-heuristics.md` | Don Norman (Affordances, Signifiers, Constraints, Mappings, Gulfs, 7 Stages, Error Taxonomy, Forcing Functions), Nielsen's 10 Heuristics (0–4 severity scale), Shneiderman's 8 Golden Rules, Bastien & Scapin's 8 Criteria / 18 Sub-Criteria |
| Designing microinteractions, stateful feedback loops, UI transitions, spring physics, or reduced-motion fallbacks | `references/ixd-microinteractions-motion.md` | 5 IxD Dimensions, Dan Saffer's 4-Part Microinteraction Model, 12 Disney Animation Principles adapted to UI, GPU-composited motion tokens, `prefers-reduced-motion` fallbacks |
| Designing mobile-first layouts, bottom navigation, touch targets, gesture ergonomics, or multi-modal pointer adaptation | `references/digital-ergonomics-mobile-first.md` | Hoober's 49%/36%/15% grip model, thumb-zone heatmaps, center-out accuracy, WCAG `24px` / HIG `44pt` / Material `48dp` target specs, `env(safe-area-inset-*)`, coarse/fine pointer media queries |

---

## 5. Engineering Deliverables Catalog

Every completed `interaction-ergonomics-ux-laws` engagement MUST produce concrete, zero-placeholder engineering artifacts tailored to the task:

| Deliverable Artifact | Required Contents | Primary Consumer |
| :--- | :--- | :--- |
| **UX Laws Compliance Matrix** | Law-by-law verification mapping target flows to Fitts target dimensions, Hick-Hyman choice counts, Cowan `4 ± 1` chunk ceilings, Doherty `<= 400ms` latency budgets, and Postel input parsers. | Frontend Engineering & Product Design |
| **Classical HCI Heuristic Audit Report** | Defect ledger cross-referenced to Norman (Slip/Mistake/Gulf), Nielsen (#1–#10 with 0–4 severity score), Shneiderman (#1–#8), and Bastien & Scapin (18 sub-criteria), with concrete code remediation. | QA, Product Engineering & Design Leads |
| **Microinteraction & Motion Spec** | Trigger/Rules/Feedback/Loops tables per stateful component, GPU-only CSS/spring tokens, duration budgets, and `@media (prefers-reduced-motion: reduce)` overrides. | Design Systems & UI Engineering |
| **Mobile Ergonomics & Hit-Target Map** | Viewport-stratified target dimensions (`>= 44px`/`48px`), `>= 8px` inter-target gap rules, thumb-zone action placement, safe-area inset CSS, and `pointer: coarse` adaptations. | Mobile Web, iOS/Android & Responsive CSS Teams |

---

## 6. Verification Checklist

Before declaring any Layer 5 interaction or ergonomics deliverable complete, verify every item:

- [ ] **Touch & Pointer Geometry**: Every interactive control meets WCAG 2.2 SC 2.5.8 (`>= 24×24px`) on desktop and `>= 44×44pt` (HIG) / `>= 48×48dp` (Material) on touch viewports with `>= 8px` target separation.
- [ ] **Doherty & Latency Compliance**: Instant direct-manipulation feedback occurs in `<= 100ms`; operations exceeding `400ms` render deterministic skeletons, optimistic updates, or cancellable progress indicators.
- [ ] **Cognitive & Choice Ceilings**: Navigation, menus, and forms respect Cowan's `4 ± 1` chunking budget, Hick-Hyman progressive disclosure, and Postel-compliant input normalization.
- [ ] **Classical HCI Integrity**: All Severity 3 (Major) and Severity 4 (Catastrophic) Nielsen heuristic violations are resolved; slips are prevented via constraints/confirmations/undo; persistent signifiers eliminate silent mode errors.
- [ ] **Motion Safety & Performance**: Animations touch only GPU-composited properties (`transform`, `opacity`, `clip-path`) and implement explicit `@media (prefers-reduced-motion: reduce)` fallbacks.
- [ ] **Ergonomic Placement**: Primary mobile actions sit in natural thumb zones or center-out viewing corridors; destructive actions are isolated from high-frequency tap paths; safe-area insets are respected.

---

## 7. Definition of Done

An `interaction-ergonomics-ux-laws` task is **Done** only when:
1. Every relevant reference manual in `references/` (`laws-of-ux-complete.md`, `classical-hci-heuristics.md`, `ixd-microinteractions-motion.md`, `digital-ergonomics-mobile-first.md`) was read before making interaction, heuristic, motion, or ergonomic decisions.
2. Concrete, zero-placeholder engineering specifications (CSS rules, React/TypeScript state patterns, severity-scored heuristic findings, and ergonomic budgets) are delivered with verifiable thresholds.
3. Explicit downstream handoffs are stated for `../information-architecture-patterns/SKILL.md`, `../ui-components-engineering/SKILL.md`, `../accessibility-wcag-audit/SKILL.md`, and `../web-performance-analytics-ab/SKILL.md`.
