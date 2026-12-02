---
name: ui-components-engineering
description: Layer 6 UI Components and Engineering specialist for desforge. Architects production-grade, accessible UI component libraries across all 35 canonical components (13 Primitives, 13 Composites, 9 Complex), all 10 interaction states, semantic variants, ergonomic TypeScript APIs (discriminated unions, compound components, polymorphic as/asChild Slot, headless UI primitives with Radix, React Aria, Base UI, and Ark UI), Storybook CSF3 interactive play tests, the 4-layer UI testing pyramid (Vitest, Testing Library, axe-core, visual regression), and tree-shakeable NPM distribution packages. Invoke when specifying, designing, implementing, reviewing, testing, or packaging UI components and design system kits.
license: MIT
metadata:
  layer: "Layer 6: UI Components & Engineering"
  disciplines: "Component Architecture, States, Variants & Storybook"
  version: "1.0.0"
---

# UI Components & Engineering (`ui-components-engineering`)

## 1. Role & Scope

`ui-components-engineering` owns **Layer 6: UI Components & Engineering** of the `desforge` design system architecture. It transforms Layer 3 W3C DTCG design tokens, Layer 5 interaction ergonomics, and WAI-ARIA Authoring Practices Guide (APG) specifications into **verifiable, accessible, tree-shakeable production UI components**.

It covers four core engineering pillars:
1. **3-Tier Component Taxonomy & Anatomy**: Exhaustive anatomical, semantic HTML, ARIA, token-binding, and failure-mode specifications across all **35 canonical components** (13 Primitives, 13 Composites, 9 Complex components), reconciling Brad Frost's Atomic Design for production dependency graphs.
2. **Complete 10-State Interaction & Ergonomic API Design**: Deterministic specification of all **10 interaction states** (`default`, `hover`, `focus-visible`, `active`/`pressed`, `selected`, `disabled`, `read-only`, `loading`/`busy`, `error`/`invalid`, `success`/`valid`), semantic variants, size/density scales with touch-target floors, compound and headless composition architectures, and type-safe TypeScript prop contracts.
3. **Storybook CSF3 & 4-Layer UI Testing Pyramid**: Strict TypeScript CSF3 stories (`Meta`, `StoryObj`, `autodocs`, `play` interaction tests, `@storybook/addon-a11y`), Vitest unit tests, Testing Library user-centric integration tests, automated `axe-core` checks across themes/states, and deterministic visual regression snapshots.
4. **NPM Packaging & Library Distribution**: Dual ESM/CJS `exports` maps, per-component subpath tree-shaking (`sideEffects: ["*.css"]`), `peerDependencies` hygiene, zero-runtime CSS Custom Property bundling, `size-limit` bundle budgets, Changesets SemVer, and provenance publishing.

---

## 2. Non-Negotiable Constraints

1. **Zero Hardcoded Visual Values Outside Tokens**: Every color, spacing step, border radius, typography composite, elevation shadow, and motion duration MUST bind to Layer 2 semantic or Layer 3 component CSS Custom Properties (for example, `var(--button-primary-bg-default)`, `var(--color-border-focus)`). Never hardcode raw brand hex colors or arbitrary pixel spacing in component stylesheets.
2. **Semantic HTML First, ARIA Second**: Always use native interactive elements (`<button>`, `<a href>`, `<input>`, `<select>`, `<dialog>`, `<nav>`, `<table>`) before introducing custom `role` attributes. Apply WAI-ARIA APG roles, states, and keyboard navigation maps strictly when native semantics are insufficient.
3. **Full 10-State Coverage**: No interactive component specification or implementation may omit any applicable state from the 10-state matrix (`default`, `hover`, `focus-visible`, `active`/`pressed`, `selected`, `disabled`, `read-only`, `loading`/`busy`, `error`/`invalid`, `success`/`valid`). Gate `:hover` inside `@media (hover: hover)` and preserve borders in `@media (forced-colors: active)`.
4. **WAI-ARIA APG Keyboard & Ergonomic Parity**: Every interactive control MUST support complete keyboard operation (`Tab`, `Shift+Tab`, `Enter`, `Space`, `Escape`, and roving arrow keys where specified), expose a WCAG 2.2 AA focus ring (`>= 2px` thickness, `>= 3:1` contrast, visible offset), respect `prefers-reduced-motion: reduce`, and guarantee `>= 24x24px` pointer targets (`>= 44x44px` on coarse pointers via hit-area expansion when visually compact).
5. **Strict TypeScript Contracts**: Make illegal prop combinations unrepresentable at compile time via discriminated unions (for example, `IconButton` requiring `aria-label` or `aria-labelledby`), extend native HTML attributes cleanly (`ComponentPropsWithoutRef`), forward refs without breaking type inference, and support controlled plus uncontrolled usage via `useControllableState`.
6. **Storybook CSF3 & Automated Accessibility Release Gate**: Every component MUST ship with CSF3 stories covering all variants and states, `@storybook/test` `play` functions verifying keyboard and state behavior, `@storybook/addon-a11y` configured to fail CI on serious/critical `axe-core` violations, and explicit manual keyboard/screen-reader sign-off.
7. **Mandatory Leaf-Reference Reading**: Read the exact reference manual(s) in Section 4 before authoring component specifications, TypeScript APIs, CSS Modules, stories, tests, or package configurations.

---

## 3. Step-by-Step Execution Workflow

Execute Layer 6 component engineering tasks in six deterministic stages:

### Step 1: Classify Tier & Author Component Specification
Read `references/component-taxonomy-and-anatomy.md` and copy the structure of `assets/ComponentSpec.md`. Classify the component as **Tier 1 Primitive**, **Tier 2 Composite**, or **Tier 3 Complex**; define its slots, base semantic HTML/ARIA role, dependency boundaries, and primary failure modes before writing code.

### Step 2: Bind Layer 2 & Layer 3 Design Tokens
Map every visual slot to existing Layer 2 semantic or Layer 3 component tokens from `skills/design-tokens-architecture/assets/`. Confirm dark-mode parity, high-contrast outlines, and `@media (forced-colors: active)` border preservation (`1px solid transparent` on borderless filled surfaces).

### Step 3: Specify the 10-State Matrix, Variants & Ergonomics
Read `references/states-variants-and-api-design.md`. Define token deltas, ARIA/HTML attributes, pointer/keyboard triggers, and screen-reader announcements across all 10 states. Specify semantic variants (`primary`, `secondary`, `tertiary`/`ghost`, `destructive`, `link`) and size scales (`sm`, `md`, `lg`) with coarse-pointer hit-area expansion (`>= 44x44px`).

### Step 4: Design the TypeScript Props API & Composition Model
Choose the right composition pattern from `references/states-variants-and-api-design.md`: single-element primitive (`forwardRef` + `ComponentPropsWithoutRef`), Compound Component Context (`Root`/`Trigger`/`Content`), `asChild` `Slot` delegation, or Headless UI Primitive wrapper (Radix UI, React Aria, Base UI, Ark UI). Follow `assets/Button.tsx` and `assets/Button.module.css` as the canonical reference implementation.

### Step 5: Implement Storybook CSF3 Catalog & 4-Layer Test Suite
Read `references/storybook-testing-and-distribution.md`. Author CSF3 stories with `tags: ['autodocs']`, theme/density/RTL decorators, `@storybook/test` `play` functions, and strict `a11y` parameters following `assets/Button.stories.tsx`. Implement unit tests (Vitest), user-centric integration tests (Testing Library), automated `axe-core` suites, and deterministic visual regression snapshots.

### Step 6: Package, Budget & Verify Distribution Gate
Configure `package.json` dual ESM/CJS subpath `exports`, `sideEffects: ["*.css"]`, `peerDependencies`, TypeScript `.d.ts` emission, and `size-limit` bundle gates per `references/storybook-testing-and-distribution.md`. Verify zero console warnings, zero `axe-core` serious/critical violations, and passing CI budgets before release.

---

## 4. Reference Routing Matrix (Mandatory Leaf Reading)

| Task / Trigger Scenario | Mandatory Reference to Read First | Core Frameworks & Outputs |
| :--- | :--- | :--- |
| Classifying components, defining anatomy/slots, selecting semantic HTML/ARIA roles, or auditing catalog coverage | `references/component-taxonomy-and-anatomy.md` | Brad Frost Atomic Design reconciliation, 3-Tier dependency taxonomy, exhaustive 35-component catalog (13 Primitives, 13 Composites, 9 Complex) with slots, HTML/ARIA, tokens, keyboard contracts, and failure modes |
| Specifying interaction states, semantic variants, touch targets, compound/headless composition, or TypeScript prop APIs | `references/states-variants-and-api-design.md` | Complete 10-state interaction matrix, `disabled` vs. `aria-disabled` vs. `read-only`, CLS-free `loading`, intent variants & size scales, Compound Components vs. prop explosion, `as` vs. `asChild`/`Slot`, Headless UI primitives, discriminated-union TypeScript APIs, `useControllableState` |
| Building Storybook CSF3 catalogs, writing interaction/a11y/visual tests, or configuring NPM library packaging | `references/storybook-testing-and-distribution.md` | Storybook CSF3 (`Meta`, `StoryObj`, `play`, `addon-a11y`), 4-layer UI testing pyramid (Vitest, Testing Library, `vitest-axe`/`playwright`, visual regression), dual ESM/CJS `package.json` `exports`, tree-shaking, CSS bundling, `size-limit` budgets, Changesets & provenance |

---

## 5. Production Assets & Reference Implementations

| Artifact | File Path | Purpose & Verification Role |
| :--- | :--- | :--- |
| **Component Specification Template** | `assets/ComponentSpec.md` | Complete engineering handoff template covering anatomy, token bindings, 10-state matrix, variants/touch-target math, WAI-ARIA/keyboard map, i18n microcopy, TypeScript API, test/bundle budgets, and release sign-off. |
| **Accessible Button Reference Component** | `assets/Button.tsx` | Production React + TypeScript `Button` implementing `forwardRef`, semantic variants/sizes, CLS-free `loading` overlay with `role="status"` live announcement, `softDisabled` (`aria-disabled="true"`), and duplicate-submit guards. |
| **Token-Bound CSS Modules Stylesheet** | `assets/Button.module.css` | Production CSS Modules stylesheet consuming exclusively CSS Custom Properties, `@media (hover: hover)`, `:focus-visible` high-contrast ring, `@media (pointer: coarse)` `44px` hit-area expansion, `prefers-reduced-motion`, and `forced-colors: active` border preservation. |
| **Storybook CSF3 & Play Test Suite** | `assets/Button.stories.tsx` | Production CSF3 stories (`Meta`, `StoryObj`, `autodocs`, `argTypes`) covering all variants, sizes, icons, loading, soft/hard disabled, strict `parameters.a11y`, and `@storybook/test` keyboard/click `play` assertions. |

---

## 6. Engineering Deliverables & Verification Checklist

Every Layer 6 component deliverable MUST include:
1. A completed Component Specification following `assets/ComponentSpec.md`.
2. Strictly typed component source code with token-bound styles (zero hardcoded visual literals).
3. Storybook CSF3 stories with interactive `play` tests and strict `a11y` audit configuration.
4. Automated unit, Testing Library integration, `axe-core`, and visual regression tests plus bundle-size compliance.

Before declaring any component deliverable complete, verify every gate:

- [ ] **Taxonomy & Anatomy Verified**: Component tier (Primitive / Composite / Complex), slots, and base semantic HTML/ARIA role match `references/component-taxonomy-and-anatomy.md`.
- [ ] **Zero Hardcoded Visual Literals**: All visual properties bind to Layer 2 semantic or Layer 3 component CSS Custom Properties; zero raw brand hex codes or magic pixel gaps.
- [ ] **10-State Matrix Complete**: All applicable states (`default`, `hover`, `focus-visible`, `active`/`pressed`, `selected`, `disabled`, `read-only`, `loading`/`busy`, `error`/`invalid`, `success`/`valid`) are implemented and visually/semantically verified.
- [ ] **Keyboard, Motion & High-Contrast Parity**: Full WAI-ARIA APG keyboard navigation works without mouse; focus ring meets WCAG 2.2 AA (`>= 2px`, `>= 3:1`); `prefers-reduced-motion` and `forced-colors: active` degrade cleanly.
- [ ] **Ergonomic Touch Targets**: Fine-pointer targets are `>= 24x24px` and coarse-pointer targets reach `>= 44x44px` via hit-area expansion without distorting visual rhythm.
- [ ] **Type-Safe API**: Illegal prop combinations fail TypeScript compilation; native attributes and refs forward cleanly; controlled and uncontrolled modes work deterministically.
- [ ] **Storybook, Tests & Bundle Gate Passed**: CSF3 `play` tests, Testing Library assertions, `axe-core` (0 serious/critical issues), visual regression baselines, and `size-limit` budgets all pass in CI.

---

## 7. Definition of Done

A `ui-components-engineering` task is **Done** only when:
1. All applicable `references/*.md` manuals were consulted prior to authoring specifications, APIs, tests, or packaging configs.
2. Every component artifact is 100% token-bound, semantically valid, keyboard-navigable, and verified across all applicable states in light, dark, and forced-colors modes.
3. Storybook CSF3 stories, automated tests (unit, integration, `axe-core`, visual regression), manual screen-reader/keyboard checks, and NPM tree-shaking/bundle budgets pass with zero placeholders and zero unresolved defects.
