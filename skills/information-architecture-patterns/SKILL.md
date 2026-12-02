---
name: information-architecture-patterns
description: Layer 5/6 Information Architecture, Navigation, Forms, Screen States & Core Flows specialist for desforge. Architects Rosenfeld/Morville/Arango IA systems (Organization, Labeling, Navigation, Search), Wurman LATCH, Dan Klyn Ontology/Taxonomy/Choreography, Alan Cooper Mental Models, Pirolli & Card Information Scent, Card Sorting and Tree Testing, HTML5 semantic landmarks, navigation patterns (Top Bar, Collapsible Sidebar/Rail, Bottom Tab Bar, Breadcrumbs, Tabs, Cmd+K Command Palette, Pagination vs. Load More vs. Infinite Scroll), 7 canonical page templates, Baymard/Wroblewski single-column forms with Reward-Early-Punish-Late validation, Postel permissive parsing, WCAG 1.3.5 autocomplete/inputmode, all 7 Mandatory Screen States (Ideal, Empty, Loading, Partial, Error, Offline, Permission Denied), and all 4 Core Flows (Auth, Onboarding, Faceted Search, Checkout). Invoke for sitemaps, navigation, layouts, forms, or screen state specs.
license: MIT
metadata:
  layer: "Layer 5: Interaction, Ergonomics & Information Architecture"
  disciplines: "Information Architecture, Navigation & Forms"
  version: "1.0.0"
---

# Information Architecture, Patterns & Core Flows (`information-architecture-patterns`)

## 1. Role & Scope

`information-architecture-patterns` owns **Information Architecture, Navigation Systems, Page Templates, Form Engineering, Screen States, and Core User Flows** within the `desforge` design system architecture. It bridges strategic brand/behavioral intent from Layer 1 and interaction ergonomics from Layer 5 into verifiable structural blueprints that Layer 6 UI components and engineering teams implement without ambiguity.

It covers four core domains:
1. **Information Architecture & Mental Models**: Rosenfeld, Morville & Arango's four IA systems (Organization, Labeling, Navigation, Search), Wurman's LATCH, Dan Klyn's Ontology/Taxonomy/Choreography triad, Alan Cooper's Mental vs. Implementation vs. Represented Models, Pirolli & Card's Information Scent, and empirical Card Sorting / Tree Testing release gates.
2. **Navigation Systems & Page Layout Templates**: HTML5 semantic landmarks (`<header>`, `<nav aria-label>`, `<main>`, `<aside>`, `<footer>`), all 6 canonical navigation patterns (Top Bar, Collapsible Sidebar/Rail, Bottom Tab Bar, Breadcrumbs, Tabs, `Cmd+K` Command Palette), Pagination vs. Load More vs. Infinite Scroll trade-offs, and all 7 responsive CSS Grid page templates (Dashboard, List-Detail, Master-Detail, Settings, Marketing/Landing, Auth, Checkout).
3. **Forms & Validation Engineering**: Baymard/Wroblewski single-column default architecture, `<fieldset>`/`<legend>` semantic chunking, **"Reward Early, Punish Late"** inline validation state machine, Postel's Law permissive parsing, WCAG 1.3.5 `autocomplete` + mobile `inputmode` contracts, deterministic control selection (Radio, Segmented, Select, Combobox, Checkbox, Toggle), and accessible multi-step steppers.
4. **Screen States & Core Recurring User Flows**: All **7 Mandatory Screen States** (Ideal, Empty [3 subtypes], Latency-Tiered Loading + Optimistic UI, Partial/Degraded, 3-Tier Error, Offline/Connectivity Lost, Permission Denied/Entitlement Gate) and all **4 Core Flows** (Authentication, Progressive Onboarding, Faceted Search & Filtering, Checkout & Payment).

---

## 2. Non-Negotiable Constraints

1. **Mental Model Over Org Chart**: Navigation labels and hierarchies MUST reflect user domain tasks and empirical Card Sorting / Tree Testing evidence (`Task Success >= 80%`, `Directness >= 75%`, `First-Click Accuracy >= 80%`)—never internal company departments, database table names, or branded jargon. Keep primary hierarchies shallow (`<= 3` levels target, `4` levels hard maximum).
2. **Complete Semantic Landmark Integrity**: Every page template MUST define a Skip Link, a single visible `<main>`, distinct `aria-label` attributes on every `<nav>`, and `aria-current="page"` (or `aria-current="step"`) on active destinations.
3. **Single-Column Forms & Reward-Early-Punish-Late Validation**: Default all forms to a single column with persistent top-aligned `<label>` elements (never placeholder-only labels). NEVER display error messages on keystroke for pristine fields; validate errors on `blur` or submit, then validate live on `input` while invalid so errors clear the instant the user fixes them. Never block password paste (WCAG 2.2 SC 3.3.8) and never use `<input type="number">` for credit cards, postal codes, or OTPs.
4. **All 7 Screen States Are Mandatory Release Gates**: Never approve or ship a screen specification covering only the Ideal happy path. Every view MUST explicitly specify Ideal, Empty (matching subtype), Latency-Tiered Loading (Doherty `<= 400 ms` delay, geometry-matched skeleton preventing CLS), Partial/Degraded widget isolation, 3-Tier Error recovery, Offline status/queueing, and Permission Denied explanation.
5. **Ethical Conversion & Zero Sludge**: Checkout and onboarding flows MUST provide first-class Guest Checkout, upfront total cost transparency (zero drip pricing), idempotent payment submission preventing double charges, and zero unskippable modal-wall tours or confirmshaming gates.
6. **Mandatory Leaf-Reference Reading**: Never architect IA, navigation, forms, or flows from memory. Read the matching manual(s) in Section 4 before drafting any blueprint or code.

---

## 3. Step-by-Step Execution Workflow

Execute every IA, layout, form, or user-flow task in six deterministic stages:

### Step 1: Domain Ontology & Mental-Model Lock
Read `references/information-architecture-mental-models.md`. Define core domain entities (Ontology), canonical hierarchy depth (`<= 3–4` levels) and URL slug structure (Taxonomy), and cross-surface touchpoints (Choreography). Eliminate Conway's Law org-chart naming and populate `assets/ia-sitemap-template.md` with empirical Card Sort / Tree Test validation tasks.

### Step 2: Navigation System & Page Template Selection
Read `references/navigation-and-layout-patterns.md`. Map each route in the sitemap to one of the 7 canonical page templates (Dashboard, List-Detail, Master-Detail, Settings, Marketing/Landing, Auth, Checkout), select the responsive navigation pattern (Top Bar, Collapsible Sidebar/Rail, Bottom Tab Bar, Breadcrumbs, Tabs, `Cmd+K` Command Palette), and choose the exact list traversal model (Pagination, Load More with count indicator, or Infinite Scroll).

### Step 3: Form Architecture & Control Engineering
Read `references/forms-and-validation-patterns.md`. For every data-entry screen, enforce single-column layout (using only the allowed inline pairings), select exact input controls from the cardinality matrix (Radio vs. Segmented vs. Select vs. Combobox vs. Checkbox vs. Toggle), assign canonical WCAG 1.3.5 `autocomplete` and `inputmode` tokens, and specify the Reward-Early-Punish-Late validation contract with an accessible top Error Summary Banner (`role="alert"`).

### Step 4: Full 7-State Screen Specification
Read `references/screen-states-and-core-flows.md` (Part 1) and consult `assets/user-flow-state-machine.mmd`. Define explicit layout, copy, ARIA live announcements, and recovery actions for all 7 Mandatory Screen States (Ideal, Empty, Loading, Partial, Error, Offline, Permission Denied).

### Step 5: Core User Flow & Edge-Case Hardening
Read `references/screen-states-and-core-flows.md` (Part 2). For Authentication, Progressive Onboarding, Faceted Search, or Checkout flows, verify Passkey/WebAuthn and password-manager support, URL query-param synchronization, value-first onboarding checklists, Guest Checkout prominence, and client-side `Idempotency-Key` payment locks.

### Step 6: Verification Gate & Downstream Engineering Handoff
Audit every view against `assets/screen-states-checklist.md` and hand off finalized structural contracts explicitly:
- Interaction laws, microinteractions, motion & mobile thumb-zone ergonomics -> `../interaction-ergonomics-ux-laws/SKILL.md`
- Component taxonomy, 10-state styling, TypeScript APIs & Storybook CSF3 tests -> `../ui-components-engineering/SKILL.md`
- Microcopy tone, error-message phrasing & UX writing clarity -> `../content-ux-writing-copy/SKILL.md`

---

## 4. Reference Routing Matrix (Mandatory Leaf Reading)

| Task / Trigger Scenario | Mandatory Reference to Read First | Core Frameworks & Outputs |
| :--- | :--- | :--- |
| Designing sitemaps, taxonomies, navigation labels, search systems, mental models, or planning Card Sorting / Tree Testing | `references/information-architecture-mental-models.md` | Rosenfeld/Morville/Arango 4 IA Systems, Wurman LATCH, Breadth-vs-Depth Math, Dan Klyn Triad + JSON-LD, Alan Cooper Mental Models, Pirolli & Card Information Scent, Card Sort & Tree Test Thresholds |
| Selecting navigation patterns, HTML5 landmarks, list traversal (Pagination vs. Load More vs. Infinite Scroll), or responsive page layouts | `references/navigation-and-layout-patterns.md` | HTML5 Landmark Blueprint, 6 Navigation Patterns (Top Bar, Sidebar/Rail, Bottom Tab Bar, Breadcrumbs, Tabs, `Cmd+K`), Collection Traversal Matrix, 7 Page Layout Templates + CSS Grid App Shell |
| Architecting forms, selecting input controls, specifying inline validation, input masks, mobile keyboards, or multi-step steppers | `references/forms-and-validation-patterns.md` | Single-Column Architecture, `<fieldset>` Chunking, Reward-Early-Punish-Late State Machine, Postel Permissive Parsing, WCAG 1.3.5 `autocomplete` & `inputmode` Table, Control Selection Matrix, Multi-Step Steppers |
| Specifying screen edge states (Empty, Loading, Offline, Error, Permission) or engineering Auth, Onboarding, Search, or Checkout flows | `references/screen-states-and-core-flows.md` | 7 Mandatory Screen States (3 Empty Subtypes, Doherty Latency Tiers, Optimistic Rollback, Widget Isolation, Offline Queueing, RBAC/Plan Gates) + 4 Core Flows (Auth, Onboarding, Faceted Search, Checkout) |

---

## 5. Developer & Engineering Deliverables Catalog

Every completed IA & Patterns engagement MUST instantiate or update the canonical templates in `assets/`:

| Deliverable Template | File Path | Purpose & Engineering Consumer |
| :--- | :--- | :--- |
| **IA Sitemap & Content Inventory Template** | `assets/ia-sitemap-template.md` | Production sitemap blueprint mapping URL patterns, hierarchy depth (`<= 3–4`), page templates, HTML5 landmarks, controlled vocabulary, and Tree-Test verification tasks. |
| **User Flow & Screen State Machine** | `assets/user-flow-state-machine.mmd` | Valid Mermaid `stateDiagram-v2` modeling all 7 Mandatory Screen States, optimistic mutation rollbacks, offline queue/sync transitions, retry loops, and auth/permission redirects. |
| **Screen States & Core Flows Sign-Off Checklist** | `assets/screen-states-checklist.md` | Executable PR/design-review checklist verifying every screen covers all 7 Mandatory States and every recurring flow satisfies security, accessibility, and CRO gates before release. |

---

## 6. Verification Checklist

Before declaring any `information-architecture-patterns` deliverable complete, verify every gate:

- [ ] **Hierarchy & Scent Gate**: Primary IA depth is `<= 3–4` levels, top-level navigation holds `5–7` domain-anchored labels, and Tree Testing targets (`>= 80%` Task Success, `>= 75%` Directness, `>= 80%` First-Click Accuracy) are defined.
- [ ] **Semantic Landmark & Template Gate**: Every route maps to one of the 7 canonical page templates with a Skip Link, unique `aria-label` per `<nav>`, `aria-current="page"`, and responsive collapse rules.
- [ ] **Form & Validation Gate**: Single-column default enforced, persistent top-aligned `<label>` on every field, Reward-Early-Punish-Late validation timing specified, WCAG 1.3.5 `autocomplete` + `inputmode` assigned, and Postel permissive parsing applied.
- [ ] **7-State Coverage Gate**: Ideal, Empty (correct subtype), Latency-Tiered Loading (`> 400 ms` delay, zero-CLS skeleton), Partial/Degraded, 3-Tier Error, Offline, and Permission Denied states are all explicitly specified.
- [ ] **Core Flow Hardening Gate**: Auth supports Passkeys and paste; Onboarding is value-first with zero modal walls; Faceted Search syncs URL params with removable chips; Checkout offers Guest Checkout, upfront totals, and idempotent payment locks.
- [ ] **Artifact Integrity Gate**: `assets/ia-sitemap-template.md`, `assets/user-flow-state-machine.mmd`, and `assets/screen-states-checklist.md` contain zero placeholders and valid Mermaid syntax.

---

## 7. Definition of Done

An `information-architecture-patterns` task is **Done** only when:
1. All applicable `references/*.md` manuals were consulted prior to authoring structural, navigation, form, or flow specifications.
2. Concrete, zero-placeholder deliverables matching `assets/ia-sitemap-template.md`, `assets/user-flow-state-machine.mmd`, and/or `assets/screen-states-checklist.md` are produced with all 7 screen states and applicable core flows verified.
3. Explicit downstream handoff contracts are stated for `../interaction-ergonomics-ux-laws/SKILL.md`, `../ui-components-engineering/SKILL.md`, and `../content-ux-writing-copy/SKILL.md`.
