# Playbook: Component Specification to Production Code

> **Scope:** Take a single UI component (primitive, composite, or complex) from initial design intent through visual token binding, interaction ergonomics, WAI-ARIA accessibility, microcopy contract, TypeScript/React implementation, Storybook CSF3 verification, and SemVer release documentation.
>
> **Orchestrator:** [`../SKILL.md`](../SKILL.md)

## When to Use This Playbook

Invoke this playbook when:
- Introducing a net-new component to the design system (primitive, composite, or complex pattern).
- Re-architecting an existing component whose API, accessibility model, or token bindings require a breaking upgrade.
- Translating a Figma component specification into production-ready React/TypeScript code with full test, accessibility, and documentation coverage.

## Prerequisites & Inputs

Before starting Phase 1, confirm the following inputs exist:
- **Problem Statement & Target Use Cases:** At least two concrete product scenarios (or one domain-critical reusable pattern) demonstrating why the component belongs in the shared system rather than local application code.
- **Design System Token Baseline:** Active W3C Design Tokens Community Group (DTCG) token files (primitive and semantic tiers) validated via `../../design-tokens-architecture/scripts/validate_dtcg_tokens.py`.
- **Target Runtime & Styling Stack:** React 18/19 + TypeScript (strict mode), CSS Custom Properties and/or Tailwind CSS v4 `@theme` bindings, Storybook 8+ (CSF3), Vitest/Jest + Testing Library + `jest-axe` / `@storybook/addon-a11y`.

## Phase-Gate Overview

| Phase | Focus Area | Primary Skills Loaded | Gate / Artifact |
| :--- | :--- | :--- | :--- |
| **1** | Use-Case, Anatomy & Governance Intake | `ui-components-engineering`, `design-system-governance` | Component Brief & RFC decision |
| **2** | Visual Foundations & Token Binding | `visual-foundations-semiotics`, `design-tokens-architecture`, `brand-assets-visual-systems` | Component-tier DTCG JSON + Contrast audit |
| **3** | Interaction, Motion, Ergonomics & 10-State Matrix | `interaction-ergonomics-ux-laws`, `ui-components-engineering` | Complete 10-state & motion contract |
| **4** | Accessibility & WAI-ARIA APG Architecture | `accessibility-wcag-audit` | Semantic HTML + ARIA + Keyboard spec |
| **5** | Content & Microcopy Contract | `content-ux-writing-copy`, `information-architecture-patterns` | Slot copy guidelines & error/empty strings |
| **6** | TypeScript API & React Implementation | `ui-components-engineering`, `design-tokens-architecture` | Zero-hardcoded-token `.tsx` + `.css` |
| **7** | Storybook CSF3, Testing & Performance Verification | `ui-components-engineering`, `accessibility-wcag-audit`, `web-performance-analytics-ab` | Passing stories, unit/a11y/visual/perf gates |
| **8** | Documentation Portal Entry & SemVer Release | `design-system-governance` | Portal MDX page + SemVer changelog |

---

## Phase 1: Use-Case, Anatomy & Governance Intake

**Skills & References:**
- [`../../ui-components-engineering/SKILL.md`](../../ui-components-engineering/SKILL.md)
  - [`../../ui-components-engineering/references/component-taxonomy-and-anatomy.md`](../../ui-components-engineering/references/component-taxonomy-and-anatomy.md)
- [`../../design-system-governance/SKILL.md`](../../design-system-governance/SKILL.md)
  - [`../../design-system-governance/references/versioning-contribution-deprecation.md`](../../design-system-governance/references/versioning-contribution-deprecation.md)

### Execution Steps

1. **Classify the Component Tier:**
   - **Primitive (Atom):** Indivisible interactive or display unit (`Button`, `Input`, `Badge`, `Checkbox`, `Switch`, `Avatar`, `Spinner`).
   - **Composite (Molecule):** Coordinated composition of primitives sharing state or layout (`TextField`, `Combobox`, `Tabs`, `Toast`, `ModalDialog`, `DatePicker`).
   - **Complex Pattern (Organism):** Domain-aware workflow structure (`DataTable`, `CommandPalette`, `FilterBar`, `MultiStepWizard`).
2. **Audit Existing Taxonomy for Overlap:**
   - Check the current component inventory before creating a new symbol. Verify whether the requirement is a **new variant** of an existing component, a **composition** of existing primitives, or genuinely a new component.
   - Apply the **Rule of Three** (or explicit core-platform mandate): a pattern should serve at least two to three distinct product surfaces before graduating to the shared library.
3. **Evaluate the Governance RFC Threshold:**
   - **RFC Required:** Any net-new component, any new public token namespace, any breaking prop/slot change, or any component introducing a new third-party runtime dependency.
   - **RFC Exempt:** Bug fixes, internal refactors with identical visual/DOM output, or additive non-breaking documentation updates.
4. **Define Component Anatomy:**
   - Enumerate every structural part (root container, leading/trailing icon slots, label, input/control, helper/error slot, trigger, popover/surface, backdrop, close action).
   - Map each anatomical part to a stable slot name (`Root`, `Trigger`, `Content`, `Item`, `Label`, `Description`, `ErrorMessage`) that remains consistent across Figma layers, CSS data-attributes, and TypeScript sub-components.

### Phase 1 Exit Criteria
- Component tier, scope boundaries (in-scope vs. explicit non-goals), and anatomical part list are documented.
- Governance RFC status is confirmed (approved RFC link or documented exemption rationale).

---

## Phase 2: Visual Foundations & Token Binding

**Skills & References:**
- [`../../visual-foundations-semiotics/SKILL.md`](../../visual-foundations-semiotics/SKILL.md)
  - [`../../visual-foundations-semiotics/references/color-theory-functional-contrast.md`](../../visual-foundations-semiotics/references/color-theory-functional-contrast.md)
  - [`../../visual-foundations-semiotics/references/editorial-typography-modular-scale.md`](../../visual-foundations-semiotics/references/editorial-typography-modular-scale.md)
  - [`../../visual-foundations-semiotics/references/grids-proportion-negative-space.md`](../../visual-foundations-semiotics/references/grids-proportion-negative-space.md)
  - [`../../visual-foundations-semiotics/references/elevation-borders-opacity-depth.md`](../../visual-foundations-semiotics/references/elevation-borders-opacity-depth.md)
- [`../../design-tokens-architecture/SKILL.md`](../../design-tokens-architecture/SKILL.md)
  - [`../../design-tokens-architecture/references/w3c-dtcg-specification.md`](../../design-tokens-architecture/references/w3c-dtcg-specification.md)
  - [`../../design-tokens-architecture/references/three-tier-token-taxonomy.md`](../../design-tokens-architecture/references/three-tier-token-taxonomy.md)
  - [`../../design-tokens-architecture/references/multi-theme-and-modes.md`](../../design-tokens-architecture/references/multi-theme-and-modes.md)
- [`../../brand-assets-visual-systems/SKILL.md`](../../brand-assets-visual-systems/SKILL.md)
  - [`../../brand-assets-visual-systems/references/iconography-and-svg-engineering.md`](../../brand-assets-visual-systems/references/iconography-and-svg-engineering.md)

**Verification Scripts:**
- `../../visual-foundations-semiotics/scripts/check_color_contrast.py`
- `../../design-tokens-architecture/scripts/validate_dtcg_tokens.py`

### Execution Steps

1. **Bind Every Visual Property to Three-Tier Tokens:**
   - Never reference raw hex, `rgb()`, or pixel literals in component definitions.
   - Bind component-tier tokens exclusively to **semantic-tier** aliases (`{color.action.primary.bg}`), never directly to primitive palette scales (`{color.blue.600}`).
   - Author the component token file in W3C DTCG JSON format (`$value`, `$type`, `$description`).
2. **Verify Multi-Mode Parity:**
   - Validate appearance across all supported modes: **Light**, **Dark**, and **High-Contrast (`forced-colors: active` / Windows High Contrast Mode)**.
   - In Dark mode, replace heavy drop shadows with tonal surface stepping and subtle luminance borders (`1px solid`).
   - In High-Contrast mode, ensure borders, focus rings, and selected states use CSS system colors (`CanvasText`, `Highlight`, `ButtonText`) or transparent borders that become visible under `forced-colors`.
3. **Enforce Geometric & Spatial Precision:**
   - **Concentric Radii:** When nesting rounded surfaces, enforce $R_{\text{inner}} = \max(0, R_{\text{outer}} - \text{padding})$.
   - **Spacing & Rhythm:** Align all internal padding, gaps, and min-heights to the 4px/8px spatial grid.
   - **Elevation:** Assign a single semantic elevation token (`elevation.surface`, `elevation.raised`, `elevation.overlay`, `elevation.modal`) with matching z-index layer token.
   - **Iconography:** Specify optical icon sizes (16px, 20px, 24px), consistent stroke weight, `aria-hidden="true"` for decorative icons, and `currentColor` inheritance.
4. **Run Deterministic Validation Scripts:**
   - Run `python ../../design-tokens-architecture/scripts/validate_dtcg_tokens.py <path-to-component-tokens.json>` to confirm valid W3C DTCG schema and zero unresolved aliases.
   - Run `python ../../visual-foundations-semiotics/scripts/check_color_contrast.py` on every foreground/background pair across Light, Dark, and High-Contrast modes:
     - Body text and labels: WCAG 2.2 AA $\ge 4.5:1$ (APCA $L_c \ge 60$).
     - Large text ($\ge 18\text{pt}$ / $24\text{px}$ regular or $\ge 14\text{pt}$ / $18.67\text{px}$ bold) and UI components / graphical objects / focus rings: WCAG 2.2 AA $\ge 3.0:1$ (APCA $L_c \ge 45$).

### Phase 2 Exit Criteria
- Component-tier W3C DTCG token JSON passes `validate_dtcg_tokens.py` with zero errors.
- All color pairings pass `check_color_contrast.py` across Light and Dark modes (with `forced-colors` fallback verified).
- Concentric radius, elevation, typography scale, and icon optical-size rules are specified.

---

## Phase 3: Interaction, Motion, Ergonomics & 10-State Matrix

**Skills & References:**
- [`../../interaction-ergonomics-ux-laws/SKILL.md`](../../interaction-ergonomics-ux-laws/SKILL.md)
  - [`../../interaction-ergonomics-ux-laws/references/laws-of-ux-complete.md`](../../interaction-ergonomics-ux-laws/references/laws-of-ux-complete.md)
  - [`../../interaction-ergonomics-ux-laws/references/ixd-microinteractions-motion.md`](../../interaction-ergonomics-ux-laws/references/ixd-microinteractions-motion.md)
  - [`../../interaction-ergonomics-ux-laws/references/digital-ergonomics-mobile-first.md`](../../interaction-ergonomics-ux-laws/references/digital-ergonomics-mobile-first.md)
- [`../../ui-components-engineering/SKILL.md`](../../ui-components-engineering/SKILL.md)
  - [`../../ui-components-engineering/references/states-variants-and-api-design.md`](../../ui-components-engineering/references/states-variants-and-api-design.md)

### Execution Steps

1. **Apply Ergonomic & UX Law Constraints:**
   - **Target Size (Fitts's Law & WCAG 2.5.8):**
     - Minimum pointer target: `24x24px` (WCAG 2.2 AA floor) with adequate spacing.
     - Recommended comfortable touch target: `44x44px` (Apple HIG) to `48x48px` (Material / mobile-first ergonomic target). Use invisible hit-area expansion (`::after` pseudo-element) when visual density requires a smaller visible icon.
   - **Choice Complexity (Hick's Law):** Cap inline action groups and segmented controls to avoid cognitive overload; provide progressive disclosure for secondary actions.
   - **Response Latency (Doherty Threshold):** Immediate visual feedback within `< 100ms`; optimistic or skeleton/spinner state for async operations exceeding `400ms`.
2. **Define the Complete 10-State Interaction Matrix:**
   Every interactive component must explicitly define visual tokens, cursor behavior, and ARIA/DOM attributes across all 10 states (mark genuinely inapplicable states as `N/A` with justification):

| # | State | Visual / Token Spec | DOM / Attribute Hook | Pointer / Keyboard Behavior |
| :--- | :--- | :--- | :--- | :--- |
| 1 | **Default (Rest)** | Base surface, text, border tokens | Default element | Focusable and interactive |
| 2 | **Hover** | Subtle surface/border shift (`@media (hover: hover)`) | `:hover` | Only applied on fine-pointer hover-capable devices |
| 3 | **Active / Pressed** | Pressed surface token + subtle scale/inset shift | `:active`, `[data-state="active"]` | Triggered on pointer down or Space/Enter keydown |
| 4 | **Focus-Visible** | Outer focus ring ($\ge 2\text{px}$ width, $\ge 3:1$ contrast, `2px` offset) | `:focus-visible` | Never suppressed; visible on keyboard navigation |
| 5 | **Selected / Checked** | Accent/selected fill + non-color indicator (icon/check/border) | `[aria-selected="true"]` / `[aria-checked="true"]` | Persists across focus/blur |
| 6 | **Disabled** | Reduced-emphasis semantic tokens (`cursor: not-allowed`) | `disabled` or `aria-disabled="true"` | Decide whether focusable (`aria-disabled`) for discoverability |
| 7 | **Read-Only** | Distinct non-editable surface; text remains selectable | `readonly` / `aria-readonly="true"` | Focusable and copyable; rejects edits |
| 8 | **Loading / Busy** | Preserves component width (zero layout shift) + spinner/skeleton | `aria-busy="true"` | Blocks duplicate submissions; announces status |
| 9 | **Error / Invalid** | Danger border ($\ge 3:1$) + error icon + linked error text | `aria-invalid="true"`, `aria-describedby` | Color is never the sole indicator |
| 10 | **Empty / Placeholder** | Muted placeholder or structured empty-state slot | `:placeholder-shown` / `[data-empty]` | Placeholder contrast $\ge 4.5:1$ when conveying instructions |

3. **Specify Motion & Reduced-Motion Fallbacks:**
   - Restrict animations to GPU-composited properties (`transform`, `opacity`, `clip-path`). Never animate `width`, `height`, `top`, `left`, or `margin`.
   - Bind durations (`motion.duration.fast` 100–150ms for micro-states, `motion.duration.normal` 200–250ms for overlays) and easing curves (`cubic-bezier`) to design tokens.
   - Define mandatory `@media (prefers-reduced-motion: reduce)` behavior: replace spatial translations and bounces with instant transitions or subtle cross-fades (`opacity` only, $\le 100\text{ms}$).

### Phase 3 Exit Criteria
- All 10 states are specified with token mappings and DOM hooks.
- Touch-target dimensions and `prefers-reduced-motion` fallbacks are explicitly documented.

---

## Phase 4: Accessibility & WAI-ARIA APG Architecture

**Skills & References:**
- [`../../accessibility-wcag-audit/SKILL.md`](../../accessibility-wcag-audit/SKILL.md)
  - [`../../accessibility-wcag-audit/references/wcag-2-2-complete-aa.md`](../../accessibility-wcag-audit/references/wcag-2-2-complete-aa.md)
  - [`../../accessibility-wcag-audit/references/wai-aria-and-keyboard-patterns.md`](../../accessibility-wcag-audit/references/wai-aria-and-keyboard-patterns.md)

### Execution Steps

1. **Enforce Semantic HTML First (First Rule of ARIA):**
   - Prefer native elements (`<button>`, `<a href>`, `<input>`, `<select>`, `<dialog>`, `<details>`) over generic `<div>`/`<span>` with bolted-on roles.
   - Use custom ARIA roles only when native semantics cannot express the widget pattern (e.g., `combobox`, `tablist`/`tab`/`tabpanel`, `menu`/`menuitem`, `listbox`).
2. **Specify Exact ARIA Roles, States & Properties:**
   - Map every interactive and container element to its WAI-ARIA Authoring Practices Guide (APG) pattern.
   - Document required accessible name sources (`<label htmlFor>`, `aria-label`, `aria-labelledby`), descriptions (`aria-describedby`), ownership/controls (`aria-controls`, `aria-owns`, `aria-activedescendant`), and dynamic state attributes (`aria-expanded`, `aria-haspopup`, `aria-pressed`, `aria-current`, `aria-live`).
3. **Author the Keyboard Interaction Contract:**
   Document every supported key binding in a deterministic table:
   - `Tab` / `Shift+Tab`: Sequence entry/exit behavior.
   - `Enter` / `Space`: Activation semantics (note `<button>` activates on both; `<a href>` activates on `Enter` only).
   - `ArrowUp` / `ArrowDown` / `ArrowLeft` / `ArrowRight` / `Home` / `End`: Roving `tabindex` (`0` on active item, `-1` on inactive items) or `aria-activedescendant` traversal for composite widgets.
   - `Escape`: Dismisses overlays/popovers/modals and restores focus cleanly.
   - Type-ahead character search for `listbox`, `menu`, and `combobox` patterns.
4. **Define Focus Management & Screen Reader Announcements:**
   - **Focus Trap (Modal Dialogs / Drawers):** Constrain `Tab` cycling within the active modal; apply `inert` to background DOM siblings.
   - **Focus Restoration:** On close/dismiss, return focus synchronously to the exact trigger element that opened the overlay (or a safe fallback if the trigger was unmounted).
   - **Live Regions:** Use `aria-live="polite"` (`role="status"`) for non-blocking feedback (e.g., toast, async save) and `aria-live="assertive"` (`role="alert"`) strictly for critical errors or session interruptions. Never flood live regions on every keystroke.
   - **Reflow & Text Resize:** Verify full usability at `200%` text zoom and `320px` viewport width without horizontal scrolling or clipped labels (WCAG 1.4.4, 1.4.10, 1.4.12).

### Phase 4 Exit Criteria
- Semantic HTML tree, WAI-ARIA attribute map, keyboard shortcut table, focus lifecycle, and live-region rules are fully specified.

---

## Phase 5: Content & Microcopy Contract

**Skills & References:**
- [`../../content-ux-writing-copy/SKILL.md`](../../content-ux-writing-copy/SKILL.md)
  - [`../../content-ux-writing-copy/references/brand-voice-and-tone.md`](../../content-ux-writing-copy/references/brand-voice-and-tone.md)
  - [`../../content-ux-writing-copy/references/ux-writing-microcopy-baymard.md`](../../content-ux-writing-copy/references/ux-writing-microcopy-baymard.md)
- [`../../information-architecture-patterns/SKILL.md`](../../information-architecture-patterns/SKILL.md)
  - [`../../information-architecture-patterns/references/forms-and-validation-patterns.md`](../../information-architecture-patterns/references/forms-and-validation-patterns.md)

### Execution Steps

1. **Define Slot Content Constraints:**
   - **Labels:** Concise, sentence-case, action-oriented for triggers (`Save changes`, not `Submit`), noun-based for form fields (`Work email`, not `Enter your work email here`). Specify truncation/wrapping rules (prefer multi-line wrap over silent ellipsis for interactive controls).
   - **Helper Text:** Persistent below or above the control, never hidden solely inside a `placeholder` attribute.
   - **Validation & Error Microcopy:** Follow the **What happened + How to fix it** formula in plain, non-blaming language (e.g., `"Password must include at least 12 characters"` rather than `"Invalid input"`).
   - **Empty & Loading Copy:** Provide meaningful default fallback strings (`"No matching results"`, `"Loading options..."`) and expose props/i18n slots so consuming apps can localize every screen-reader and visible string.
2. **Internationalization (i18n) & Expansion Resilience:**
   - Test layout against 30–40% string expansion (e.g., German/French translations) and RTL (`dir="rtl"`) mirroring using CSS logical properties (`margin-inline`, `padding-inline`, `inset-inline-start`).

### Phase 5 Exit Criteria
- Every text slot has length guidance, tone rules, i18n prop exposure, and RTL logical-property compatibility.

---

## Phase 6: TypeScript API & React Implementation

**Skills & References:**
- [`../../ui-components-engineering/SKILL.md`](../../ui-components-engineering/SKILL.md)
  - [`../../ui-components-engineering/references/states-variants-and-api-design.md`](../../ui-components-engineering/references/states-variants-and-api-design.md)
- [`../../design-tokens-architecture/SKILL.md`](../../design-tokens-architecture/SKILL.md)
  - [`../../design-tokens-architecture/references/design-to-code-pipelines.md`](../../design-tokens-architecture/references/design-to-code-pipelines.md)

### Execution Steps

1. **Design an Ergonomic, Strict TypeScript API:**
   - **Composition Pattern:** Choose the right pattern for the component tier:
     - *Flat props* for simple primitives (`Button`, `Badge`, `Spinner`).
     - *Compound components* (`Tabs.Root`, `Tabs.List`, `Tabs.Trigger`, `Tabs.Content`) for structured composites to prevent prop explosion.
     - *Polymorphic / `asChild` Slot pattern* when consumers need to render custom routing links or native elements without breaking styles or ARIA forwarding.
   - **Controlled & Uncontrolled Parity:** For stateful components, support both uncontrolled (`defaultValue` / `defaultOpen`) and controlled (`value` + `onValueChange` / `open` + `onOpenChange`) modes via a shared `useControllableState` hook.
   - **Native Attribute & Ref Forwarding:** Extend `React.ComponentPropsWithoutRef<'button'>` (or equivalent native element), forward `ref` cleanly, merge `className` and `style`, and compose event handlers without overwriting consumer callbacks.
   - **Discriminated Unions for Variant Safety:** Prevent illegal prop combinations at compile time (e.g., an `iconOnly` button requires `aria-label: string` via TypeScript discriminated union).
2. **Implement Styling with Zero Hardcoded Tokens:**
   - Bind all colors, spacing, typography, radii, shadows, and motion to generated CSS Custom Properties (`var(--ds-button-bg-default)`) or Tailwind v4 `@theme` semantic utilities.
   - Use CSS logical properties (`padding-inline`, `border-start-start-radius`) for automatic RTL support.
   - Preserve `data-state`, `data-disabled`, and `data-variant` attributes on the DOM for clean styling hooks and automated testing.
3. **Eliminate Anti-Patterns:**
   - Zero hardcoded hex/RGB/pixel literals in component stylesheets or JSX.
   - Zero `!important` overrides.
   - Zero SSR hydration mismatches (use `React.useId()` for deterministic `aria-labelledby`/`aria-describedby` IDs).

### Phase 6 Exit Criteria
- Component compiles cleanly under `tsc --noEmit` (strict mode) with exported prop types and JSDoc comments.
- Zero hardcoded visual literals exist in the component source; all styling resolves through design tokens.

---

## Phase 7: Storybook CSF3, Testing & Performance Verification

**Skills & References:**
- [`../../ui-components-engineering/SKILL.md`](../../ui-components-engineering/SKILL.md)
  - [`../../ui-components-engineering/references/storybook-testing-and-distribution.md`](../../ui-components-engineering/references/storybook-testing-and-distribution.md)
- [`../../accessibility-wcag-audit/SKILL.md`](../../accessibility-wcag-audit/SKILL.md)
- [`../../web-performance-analytics-ab/SKILL.md`](../../web-performance-analytics-ab/SKILL.md)
  - [`../../web-performance-analytics-ab/references/core-web-vitals-and-ui-perf.md`](../../web-performance-analytics-ab/references/core-web-vitals-and-ui-perf.md)

### Execution Steps

1. **Author Storybook CSF3 Stories & Autodocs:**
   - Export `meta` with `tags: ['autodocs']`, typed `argTypes`, and default `args`.
   - Include stories covering: `Default`, all visual `Variants` and `Sizes`, `AllStatesMatrix` (all 10 states side-by-side), `DarkAndHighContrastModes`, `LongTextAndRTL`, and `KeyboardInteraction`.
   - Add Storybook `play` functions (`@storybook/test`) verifying click, keyboard navigation (`Tab`, `Enter`, `Space`, `Escape`, `Arrow*`), focus restoration, and state transitions.
2. **Write Automated Unit, Interaction & Accessibility Tests:**
   - **Testing Library:** Query elements by accessible role (`getByRole`, `getByLabelText`) rather than brittle test IDs or CSS classes. Assert controlled/uncontrolled behavior, ref forwarding, and edge cases.
   - **Automated a11y (`axe-core` / `vitest-axe` / Storybook a11y addon):** Assert **0 critical, 0 serious, and 0 moderate** WCAG 2.2 AA violations across every variant and state.
   - **Manual Keyboard & Screen Reader Verification:** Tab through the component with mouse unplugged; verify screen reader announcements (NVDA/VoiceOver) for name, role, value, state, and live-region updates.
3. **Run Visual Regression & Performance Budgets:**
   - **Visual Regression:** Capture baseline snapshots across Light, Dark, and RTL modes at desktop and mobile viewports (Chromatic / Playwright visual diff).
   - **Bundle Size & Tree-Shaking:** Verify component ESM output is side-effect free (`"sideEffects": false`), tree-shakeable, and within the package size budget (typically `< 3 kB` gzipped for primitives, `< 10 kB` for composites).
   - **Core Web Vitals Impact:** Verify zero Cumulative Layout Shift (`CLS = 0` during hover/loading/error transitions) and fast Interaction to Next Paint (`INP < 200ms` with no main-thread long tasks `> 50ms` on interaction).

### Phase 7 Exit Criteria
- All unit tests, Storybook `play` functions, and `axe-core` checks pass with zero violations.
- Visual regression snapshots are approved across Light/Dark/RTL.
- Bundle budget, `CLS = 0`, and `INP < 200ms` checks pass.

---

## Phase 8: Documentation Portal Entry & SemVer Release

**Skills & References:**
- [`../../design-system-governance/SKILL.md`](../../design-system-governance/SKILL.md)
  - [`../../design-system-governance/references/documentation-portal-architecture.md`](../../design-system-governance/references/documentation-portal-architecture.md)
  - [`../../design-system-governance/references/versioning-contribution-deprecation.md`](../../design-system-governance/references/versioning-contribution-deprecation.md)

### Execution Steps

1. **Publish the Canonical Documentation Page:**
   Create the portal MDX entry with all required sections:
   - **Overview & When to Use / When Not to Use** (with links to sibling alternatives).
   - **Anatomy & Interactive Playground** (live Storybook embed).
   - **Variants, Sizes & 10-State Behavior**.
   - **Design Tokens Table** (component token name, semantic alias, Light/Dark resolved values).
   - **Accessibility & Keyboard Contract** (roles, attributes, key table, screen reader notes).
   - **Content & Microcopy Guidelines** (Do / Don't side-by-side examples).
   - **API Reference** (auto-generated from TypeScript interfaces).
2. **Prepare SemVer Release & Changelog:**
   - Classify the release impact:
     - `MAJOR` (`X.0.0`): Removed/renamed props, breaking DOM/token renames, altered accessibility contracts. Include a migration guide and codemod when applicable.
     - `MINOR` (`0.X.0`): Net-new component, new variant, additive non-breaking prop or slot.
     - `PATCH` (`0.0.X`): Visual/a11y bug fix, internal refactor, documentation update.
   - Update package exports (`src/index.ts`), changeset entry, and Figma-to-Code Connect mappings so design and engineering stay synchronized.

### Final Handoff Checklist
- [ ] Component anatomy, tier, and RFC governance record approved.
- [ ] Component-tier W3C DTCG tokens validated via `validate_dtcg_tokens.py` and contrast verified via `check_color_contrast.py`.
- [ ] All 10 interaction states, touch targets ($\ge 24\text{px}$ floor, $44\text{–}48\text{px}$ mobile target), and `prefers-reduced-motion` rules implemented.
- [ ] Semantic HTML, WAI-ARIA APG roles/attributes, keyboard matrix, and focus lifecycle verified.
- [ ] Microcopy, error formulas, i18n props, and RTL logical properties implemented.
- [ ] Strict TypeScript API implemented with zero hardcoded visual literals.
- [ ] Storybook CSF3 stories, `play` tests, Testing Library specs, `axe-core` (0 violations), visual diffs, and CWV/bundle checks passing.
- [ ] Portal documentation page and SemVer changelog entry published.
