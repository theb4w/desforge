# Versioning, Governance, Contribution & Deprecation

> **Canonical Sources:** SemVer 2.0.0 (*semver.org*), Olivier Lacan (*Keep a Changelog 1.1.0*), Changesets (*@changesets/cli*), Nathan Curtis (*Team Models for Scaling a Design System*), Alla Kholmatova (*Design Systems*), and W3C WAI-ARIA Authoring Practices Guide (APG).

---

## 1. Semantic Versioning (SemVer 2.0.0) for Design Systems

Standard software libraries evaluate breaking changes purely along one axis: the programmatic API. A design system is uniquely complex because consumers depend on **three coupled contracts**: the **Code/TypeScript API**, the **Design Token surface**, and the **Visual & Layout geometry**. A change that compiles cleanly in TypeScript can still break production checkout layouts if a button's height grows by `8px` or a semantic color token changes polarity.

Every release MUST be classified against all three dimensions using the highest impact level triggered across any single dimension (`MAJOR > MINOR > PATCH`).

### 1.1 Three-Dimensional SemVer Classification Matrix

| Dimension | **MAJOR (`X.0.0`) — Breaking** | **MINOR (`0.Y.0`) — Additive / Backward-Compatible** | **PATCH (`0.0.Z`) — Bug Fix / Non-Breaking** |
| :--- | :--- | :--- | :--- |
| **1. Code & TypeScript API Surface** | Removing a component, prop, event handler, or named export; renaming a prop or enum union value; changing an optional prop to required; narrowing a TypeScript prop type; dropping support for a framework major (e.g., React 18 -> 19) or raising `peerDependencies` major floor; changing default prop behavior that alters runtime logic. | Adding a new component, sub-component, or optional prop with a backward-compatible default; widening a TypeScript union type (adding a new `variant` or `size`); adding a new callback hook; marking an existing prop or component `@deprecated` (while keeping it fully functional). | Fixing internal runtime bugs, memory leaks, or event bubbling defects without changing public signatures; tightening internal state handling; fixing TypeScript JSDoc comments; fixing broken SSR hydration mismatches; upgrading internal non-peer dependencies. |
| **2. Design Token Surface (W3C DTCG)** | Deleting or renaming any Tier 2 semantic or Tier 3 component token key; changing a token's `$type` (e.g., `dimension` -> `number`); changing the semantic intent or polarity of a token (e.g., repurposing `color.surface.subtle` from light neutral to high-chroma brand); removing a supported theme mode. | Adding new Tier 1 primitives, Tier 2 semantic tokens, or Tier 3 component tokens; adding a new theme mode (e.g., `high-contrast` or a new brand tenant); marking a token `$deprecated: true` while preserving its resolved alias value. | Adjusting a Tier 1/Tier 2 value strictly to fix a WCAG contrast failure (`< 4.5:1` -> `>= 4.5:1`) while preserving hue family and polarity; fixing a malformed CSS custom property output or Style Dictionary transform bug. |
| **3. Visual & Layout Behavior** | Changing default component bounding-box dimensions (height, width, outer margin, default padding) in a way that causes overflow, clipping, or reflow in consumer layouts; changing typography scale line-height or base font size globally; altering z-index stacking layers that break consumer overlays; removing a visual affordance users rely on. | Adding an opt-in visual variant, density mode, or new icon; adding subtle, non-layout-shifting interactive polish (e.g., adding a `hover` background transition or `focus-visible` outline rendered via `outline-offset` without altering box-model dimensions). | Fixing visual rendering bugs (misaligned icons, truncated text in RTL, broken dark-mode border visibility, missing focus ring in Windows Forced Colors Mode, Safari flexbox clipping); fixing WCAG 2.2 AA contrast or touch-target bugs without breaking surrounding grid geometry. |

### 1.2 Monorepo Package Versioning: Fixed vs. Independent

When a design system distributes multiple packages (`@org/ds-tokens`, `@org/ds-icons`, `@org/ds-react`, `@org/ds-css`), choose a versioning strategy explicitly based on organizational scale:

| Strategy | Mechanism | Advantages | Trade-Offs & Failure Modes | Best Fit |
| :--- | :--- | :--- | :--- | :--- |
| **Fixed / Lockstep** (e.g., all packages at `v4.2.0`) | Every package shares one version number; a breaking change in one package bumps all packages to the next major. | Simple mental model for consumers ("Are we on DS v4?"); guaranteed cross-package compatibility matrix; unified release notes and docs snapshots. | Noisy major bumps for untouched packages (e.g., `@org/ds-icons` jumps to `v5.0.0` because `DatePicker` broke). | Organizations with `<= 15` product teams or unified single-bundle distribution (`@org/design-system`). |
| **Independent** (e.g., `tokens@3.1.0`, `button@2.4.1`, `modal@4.0.0`) | Each package versions independently via Changesets based strictly on its own diff. | Teams can upgrade `Button` without taking a breaking `Modal` rewrite; smaller, lower-risk PRs; accurate SemVer signal per component. | Dependency-graph complexity (peer version drift between `tokens` and `react`); risk of duplicate bundles in consumer apps if two packages require incompatible shared primitives. | Large enterprises (`15+` product teams) with mature automated dependency management (Renovate/Dependabot) and strict peerDependency ranges. |
| **Hybrid Layered** (Recommended Default) | Core foundations (`@org/ds-tokens`, `@org/ds-core`) lockstep; umbrella `@org/ds-react` lockstep; specialized domain kits (`@org/ds-charts`, `@org/ds-editor`) version independently. | Balances consumer simplicity for core UI with independent velocity for heavy, rapidly evolving domain packages. | Requires clear package boundary rules so domain kits never leak into core bundles. | Most scaling SaaS and enterprise engineering organizations (`5–100+` product teams). |

---

## 2. Structured Changelog & Changesets Automation

### 2.1 Keep a Changelog Standard (Extended for Design Systems)

Every release MUST publish a human-curated changelog adhering to **Keep a Changelog 1.1.0**, extended with a dedicated **`Accessibility`** category so compliance teams and consumers can audit WCAG improvements and remediations at a glance:

1. `Added` — New components, variants, tokens, modes, or capabilities.
2. `Changed` — Behavior, visual geometry, or API changes to existing functionality (explicitly flag `[BREAKING]` at the start of any MAJOR bullet).
3. `Deprecated` — Soon-to-be removed APIs or tokens, including exact replacement and scheduled removal version/date.
4. `Removed` — Previously deprecated APIs or tokens removed in this MAJOR release.
5. `Fixed` — Functional, layout, cross-browser, or token compilation bug fixes.
6. `Security` — XSS sanitization fixes, dependency vulnerability patches, or CSP compliance updates.
7. `Accessibility` — WCAG 2.2 AA remediations, ARIA role/state corrections, keyboard navigation fixes, or contrast improvements.

### 2.2 Automated Release PR Workflow with Changesets

Never edit `package.json` versions or `CHANGELOG.md` manually on feature branches. Enforce an automated **Changesets** pipeline:

1. **PR Authoring**: Every feature or fix PR includes a markdown file generated via `pnpm changeset` declaring affected packages, SemVer bump (`major` / `minor` / `patch`), category (`Added`, `Changed`, `Accessibility`, `Fixed`), and consumer-facing summary. A CI check blocks merge if source files changed without a changeset (unless labeled `no-changeset` for internal docs/tests).
2. **Automated Version Packages PR**: Merging to `main` triggers the Changesets GitHub Action, which maintains a continuously updated `"Release: Version Packages"` PR that aggregates all pending changesets, computes exact SemVer bumps, and updates every `CHANGELOG.md`.
3. **Human Release Cut**: When ready to ship (weekly minor/patch cadence; quarterly/biannual major cadence), the Release Captain reviews the aggregated changelog, verifies the upgrade checklist and codemods, and merges the Version Packages PR.
4. **Immutable Publish**: CI builds, runs the full test/a11y suite, publishes to npm with provenance (`npm publish --provenance`), creates GitHub Releases, deploys the versioned docs portal, and posts a structured summary to `#design-system-releases`.

---

## 3. Design System Governance Operating Models

Following Nathan Curtis (*Team Models for Scaling a Design System*), governance structures fail when they mismatch organizational headcount and funding reality.

### 3.1 Model Comparison Matrix

| Attribute | **Centralized (Core Team Only)** | **Federated (Guild / Volunteer Only)** | **Hybrid / Cyclical (Core Platform Team + Federated Guild)** |
| :--- | :--- | :--- | :--- |
| **Structure** | Dedicated DS engineers & designers build and maintain 100% of components; product teams are strictly consumers. | No dedicated DS headcount; representatives from product teams contribute components part-time. | A funded **Core DS Team** owns architecture, tokens, tooling, docs, and review gates; **Federated Contributors** from product teams co-author new components and domain recipes. |
| **Ideal Org Size** | Early-stage (`2–6` product teams; `< 50` engineers) establishing v1 foundations rapidly. | Rarely sustainable beyond `3–4` teams; viable only for lightweight shared brand guidelines without complex code. | Scaling to enterprise (`6–100+` product teams; `50–1,000+` engineers). **Recommended production standard.** |
| **Headcount Ratio** | `1` DS core member per `10–15` product engineers/designers. | `0` dedicated FTEs (`10–20%` allocated time per squad rep). | Core team of `4–8` FTEs (`1` PM/Lead, `1–2` Staff Designers, `2–4` Staff/Senior Engineers, `1` A11y/Docs Specialist) + `1` rotating Guild Rep per product domain. |
| **Primary Strength** | High architectural consistency, rapid initial delivery, cohesive API ergonomics. | Deep empathy for product edge cases; zero dedicated salary budget required upfront. | Scales throughput without sacrificing quality; balances core rigor with real product demand. |
| **Primary Failure Mode** | **Ivory Tower Bottleneck**: Core team falls behind product roadmap; teams fork components because wait times exceed 2 sprints. | **Tragedy of the Commons**: Product deadlines always preempt DS work; quality, a11y, and docs decay; inconsistent APIs proliferate. | **Contribution Friction**: If RFC/review SLAs slip past 5 business days, federated contributors abandon PRs and revert to local forks. |

### 3.2 Hybrid Governance RACI Matrix

**R** = Responsible (executes), **A** = Accountable (final sign-off), **C** = Consulted (provides input), **I** = Informed (notified).

| Governance Activity | Core DS Lead / PM | Core DS Designers | Core DS Engineers | Accessibility Specialist | Federated Product Squads |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Design Token Architecture & Theme Modes** | I | **R** | **A / R** | C | I |
| **System-Fit Triage & Roadmap Prioritization** | **A / R** | C | C | C | **C** (requests & reuse data) |
| **New Core Component RFC Authoring** | C | **R** (or Squad) | **R** (or Squad) | C | **R** (when federated) |
| **Gate 1: Design Critique & Figma Parity** | I | **A / R** | C | C | C |
| **Gate 2: Engineering API, Tests & Bundle** | I | C | **A / R** | I | **R** (PR author) |
| **Gate 3: Accessibility Release Sign-Off** | I | C | C | **A / R** | I |
| **SemVer Release Cut & Changelog Publish** | **A** | I | **R** | I | **I** |
| **Deprecation Notice & Codemod Delivery** | **A** | C | **R** | C | **C / I** (migration executors) |
| **Domain-Specific Recipes (Non-Core)** | I | C | C | C | **A / R** |

---

## 4. System-Fit Decision Tree & 6-Stage RFC Lifecycle

Not every reusable UI pattern belongs in the Core Design System. Over-stuffing the core library with narrow domain widgets bloats bundle size, slows major upgrades, and creates brittle abstractions.

### 4.1 The System-Fit Decision Tree (Rule of Three)

Evaluate every incoming request sequentially through four binary gates:

1. **Gate A — Does an existing Core DS component solve `>= 80%` of the need via composition or a minor additive prop?**
   - **Yes** -> Do NOT build a new component. Extend or compose the existing component via a small RFC/PR.
   - **No** -> Proceed to Gate B.
2. **Gate B — Is this a universal brand, accessibility, or legal compliance primitive (e.g., Skip Link, Cookie Consent Banner, Focus Trap)?**
   - **Yes** -> **Promote to Core DS** immediately regardless of team count.
   - **No** -> Proceed to Gate C.
3. **Gate C — Do at least `3` distinct product teams need this exact interaction pattern within the next 2 quarters (Rule of Three)?**
   - **No (`1` team)** -> Keep **Product-Local** inside the owning app repository. Document in team wiki; revisit if two more teams request it.
   - **No (`2` teams in the same business vertical)** -> Build as a **Domain Recipe** in a vertical package (e.g., `@org/billing-ui`) built strictly from Core DS tokens and primitives.
   - **Yes (`3+` distinct teams)** -> **Promote to Core DS** via the 6-Stage RFC Lifecycle.

### 4.2 The 6-Stage RFC Lifecycle

All new components, breaking API changes, and token taxonomy shifts MUST pass through the **Request for Comments (RFC)** workflow using `assets/RFC_TEMPLATE.md`:

| Stage | Target SLA | Required Entry/Exit Artifacts | Owner |
| :--- | :--- | :--- | :--- |
| **1. Draft** | Author-paced | Completed `RFC_TEMPLATE.md` PR with problem statement, 3-team reuse evidence, competitive/internal audit, and initial anatomy sketch. | Proposer (Core or Federated) |
| **2. Triage** | `<= 2` business days | System-Fit Decision Tree verdict (`Core DS`, `Domain Recipe`, or `Product-Local`); assigned Core DS Design & Engineering shepherds. | Core DS Lead / PM |
| **3. Design Critique** | `<= 5` business days | Figma exploration branch demonstrating all 10 states, Light/Dark/High-Contrast modes, responsive behavior, and microcopy constraints. | Core DS Designer + Proposer |
| **4. Engineering Architecture** | `<= 5` business days | Finalized TypeScript prop interface, W3C DTCG token bindings, composition/slot contract, SSR compatibility, and bundle budget estimate. | Core DS Engineer + Proposer |
| **5. Accessibility Review** | `<= 3` business days | WAI-ARIA APG pattern mapping, complete keyboard interaction table, focus management plan, and screen-reader announcement spec. | Accessibility Specialist |
| **6. Ratify or Reject** | `<= 2` business days | Recorded decision in RFC header (`Accepted`, `Accepted with Modifications`, or `Rejected` with rationale) merged into `docs/rfcs/`; implementation ticket opened. | Core DS Lead (final merge) |

---

## 5. The 3-Gate Contribution Review Pipeline

Once an RFC is ratified and implementation begins, every pull request targeting a `stable` component or token package MUST pass three sequential, non-bypassable quality gates:

### Gate 1: Design Critique & Visual Parity
- [ ] **Figma Variable & Component Parity**: Component variants, spacing, radii, and typography match the published Figma library using identical Tier 2/Tier 3 token names.
- [ ] **Visual Regression Baseline**: Chromatic / Playwright visual snapshots pass across Light, Dark, High-Contrast (`forced-colors`), RTL, and mobile/desktop viewports with zero unintended diffs.
- [ ] **Do's/Don'ts & Microcopy**: Usage guidelines, character budgets, and error/empty-state copy are reviewed and embedded in Section 3, 4, and 9 of the component docs.

### Gate 2: Engineering Review & Performance Budget
- [ ] **API Ergonomics & Strict Types**: Zero `any` types, explicit `forwardRef` typing, native HTML attribute forwarding, and clean composition slots adhering to the ratified RFC.
- [ ] **Zero Hardcoded Styles**: Stylelint confirms `0` raw hex colors, raw pixel spacing, or unmapped z-index values—every visual property binds to W3C DTCG CSS custom properties.
- [ ] **Test Pyramid**: Unit tests (state transitions, edge props), integration tests (controlled/uncontrolled forms, keyboard events), and SSR render smoke tests achieve `>= 90%` branch coverage on component logic.
- [ ] **Bundle & Runtime Budget**: Tree-shakeable ESM build (`"sideEffects": false`), gzipped component delta within RFC budget (default `< 4 KB` gzipped for primitives, `< 12 KB` for complex overlays/pickers), and zero layout-thrashing forced reflows.

### Gate 3: Accessibility Release Gate (Zero-Defect Bar)
- [ ] **Automated Zero Violations**: `axe-core` (WCAG 2.2 AA ruleset) reports `0` critical and `0` serious violations across every Storybook state and theme mode.
- [ ] **Manual Keyboard Verification**: Full operation tested using keyboard only (`Tab`, `Shift+Tab`, `Enter`, `Space`, `Escape`, Arrow keys) with visible `>= 2px` focus indicators and zero keyboard traps.
- [ ] **Assistive Technology Sign-Off**: Manual pass verified in at least one desktop screen reader (NVDA + Firefox/Chrome or VoiceOver + Safari) confirming exact role, name, state, and live-region announcements, plus `prefers-reduced-motion: reduce` and `200%` text zoom verification.

---

## 6. Deprecation Policy & Automated Migration Engineering

Breaking consumers silently destroys organizational trust faster than missing features. Every retirement of a component, prop, or token MUST follow a predictable four-phase sunset lifecycle.

### 6.1 Mandatory Sunset Policy

1. **Minimum Sunset Window**: Every deprecated API or token MUST remain fully functional for at least **1 to 2 major releases OR 6 calendar months** (whichever is longer), unless an active security vulnerability requires an expedited emergency patch.
2. **Multi-Channel Deprecation Signals**:
   - **TypeScript / IDE**: Annotate with `@deprecated Use \`variant="danger"\` instead. Scheduled for removal in v5.0.0. See https://ds.internal/migrations/button-v5`.
   - **W3C DTCG Tokens**: Set `"$deprecated": "Use {color.feedback.danger.bg} instead. Removed in v5.0.0."` on the deprecated token object.
   - **Non-Spammy Dev-Mode Console Warning**: Emit a single deduplicated `console.warn` per component/prop per session in `process.env.NODE_ENV !== 'production'` linking directly to the migration guide URL. Never log deprecation warnings in production builds.
   - **Documentation & Figma**: Add a top `deprecated` banner on the portal page and prefix the Figma component name with `[DEPRECATED] ` while hiding it from new library searches (preserving existing instances).
3. **Safe Removal Threshold**: Before deleting a deprecated symbol in a MAJOR release, run the codebase adoption telemetry scanner (see `references/adoption-and-coverage-metrics.md`). Hard removal is permitted ONLY when remaining production usage across tracked consumer repositories is **`< 1%`** of total instances (or when the Core DS team opens automated codemod PRs for the remaining tail).

### 6.2 Automated AST Codemod Engineering (`jscodeshift` / `ts-morph`)

Whenever a breaking change is structurally deterministic (renaming components, renaming props, remapping enum values, updating import paths, migrating token names), the Core DS team MUST ship an idempotent, unit-tested **AST Codemod** via a single CLI command (e.g., `npx @org/ds-codemod button-v5-danger-variant ./src`).

#### Concrete `jscodeshift` Codemod Example (TypeScript / TSX)

The following production-ready `jscodeshift` transform safely migrates `<Button intent="error" isDisabled>` to `<Button variant="danger" disabled>` only when `Button` is imported from `@org/ds-react` (preventing false edits on local `Button` components):

```typescript
import type { API, FileInfo, JSXAttribute } from 'jscodeshift';

export const parser = 'tsx';

export default function transform(file: FileInfo, api: API): string | undefined {
  const j = api.jscodeshift;
  const root = j(file.source);

  // 1. Identify local identifier imported as `Button` from `@org/ds-react`
  const localButtonNames = new Set<string>();
  root
    .find(j.ImportDeclaration, { source: { value: '@org/ds-react' } })
    .forEach((importPath) => {
      importPath.node.specifiers?.forEach((spec) => {
        if (
          spec.type === 'ImportSpecifier' &&
          spec.imported.name === 'Button' &&
          spec.local?.name
        ) {
          localButtonNames.add(spec.local.name);
        }
      });
    });

  if (localButtonNames.size === 0) {
    return undefined; // No-op: file does not import DS Button
  }

  let modified = false;

  // 2. Transform JSX opening elements matching the imported DS Button
  root.find(j.JSXOpeningElement).forEach((elPath) => {
    const elName = elPath.node.name;
    if (elName.type !== 'JSXIdentifier' || !localButtonNames.has(elName.name)) {
      return;
    }

    elPath.node.attributes?.forEach((attr) => {
      if (attr.type !== 'JSXAttribute' || attr.name.type !== 'JSXIdentifier') {
        return;
      }

      // Rename `isDisabled` -> `disabled`
      if (attr.name.name === 'isDisabled') {
        attr.name.name = 'disabled';
        modified = true;
      }

      // Rename `intent="error"` -> `variant="danger"`
      if (attr.name.name === 'intent') {
        attr.name.name = 'variant';
        if (
          attr.value?.type === 'StringLiteral' &&
          attr.value.value === 'error'
        ) {
          attr.value.value = 'danger';
        }
        modified = true;
      }
    });
  });

  return modified ? root.toSource({ quote: 'single' }) : undefined;
}
```

Every codemod MUST ship with fixture-based unit tests (`input.tsx` -> `expected.tsx`), an idempotency test (running the codemod twice yields identical output), and a `--dry` preview mode documented in `assets/DEPRECATION_GUIDE_TEMPLATE.md`.

---

## 7. Anti-Patterns & Failure Modes

| Failure Mode | Symptom | Root Cause | Remediation |
| :--- | :--- | :--- | :--- |
| **Stealth Breaking Visuals** | Consumer layouts break after a `PATCH` or `MINOR` upgrade despite green TypeScript builds. | Team treats SemVer as TypeScript-only and ignores bounding-box, padding, or z-index shifts. | Enforce the 3-Dimensional SemVer Matrix (Section 1.1) and require Chromatic/Playwright visual diff review on every PR before classifying the changeset. |
| **RFC Theatre** | Engineers bypass governance because simple additive props sit in RFC review for 4 weeks. | Every tiny bug fix or prop addition is forced through the full 6-stage RFC ceremony. | Reserve full RFCs for new components, breaking APIs, and token taxonomy changes; fast-track additive non-breaking props and bug fixes directly to the 3-Gate PR pipeline. |
| **Perpetual Deprecation Debt** | Library carries 4 generations of legacy props (`isDisabled`, `disabled`, `state="disabled"`), doubling bundle size and test matrix. | Deprecations lack a hard sunset date, telemetry tracking, or automated codemods. | Assign an explicit removal version and date at deprecation time, ship a codemod, and automate migration PRs to push consumer usage below `< 1%` before the next major cut. |
| **Premature Core Abstraction** | Core DS is cluttered with rigid single-team widgets (`InvoiceTaxSummaryModal`) that no other squad can reuse. | No System-Fit Decision Tree; first squad to build a feature pushes it straight into Core DS. | Enforce the Rule of Three (Section 4.1): keep single-team code product-local and vertical patterns in domain recipe packages until 3+ teams validate shared requirements. |
| **Rubber-Stamp Accessibility Gate** | Components pass CI with `axe-core` green, yet keyboard users cannot escape dialogs or screen readers announce unlabeled buttons. | Team relies exclusively on automated `axe-core` checks (which catch only ~30–50% of WCAG issues). | Enforce Gate 3 as a dual gate: automated `axe-core` zero violations PLUS mandatory manual keyboard and NVDA/VoiceOver sign-off. |
| **Console Warning Flood** | Developers mute or filter all console warnings, missing genuine runtime errors. | Deprecation warnings fire on every render cycle inside list items instead of once per session. | Memoize warned keys in a module-level `Set<string>` and gate warnings behind `process.env.NODE_ENV !== 'production'`. |
