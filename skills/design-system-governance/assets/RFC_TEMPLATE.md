# RFC-<NNNN>: <Proposal Title>

> **Document Type:** Design System Request for Comments (RFC)
> **Lifecycle Stage:** `Draft` | `Triage` | `Design Critique` | `Engineering Architecture` | `Accessibility Review` | `Accepted` | `Rejected`

| Field | Value |
| :--- | :--- |
| **RFC ID** | `RFC-<NNNN>` |
| **Author(s)** | `<Name (@handle)>` — `<Product Squad / Core DS>` |
| **Core DS Shepherds** | Design: `<@handle>` / Engineering: `<@handle>` / A11y: `<@handle>` |
| **Target Package(s)** | `@org/ds-tokens`, `@org/ds-react` |
| **Proposed SemVer Impact** | `MAJOR` / `MINOR` / `PATCH` (evaluated across API, Tokens, and Visual/Layout) |
| **System-Fit Verdict** | `Core DS` / `Domain Recipe` / `Product-Local` |
| **Created / Last Updated** | `<YYYY-MM-DD>` / `<YYYY-MM-DD>` |

---

## 1. Problem Statement & User Context

Describe the concrete user and developer problem being solved. State why existing Core DS primitives cannot solve this requirement cleanly through composition.

- **Current Pain Point**: `<Quantify duplication, Figma detach rate, accessibility gaps, or engineering friction>`
- **Target User Journey**: `<Specific workflow or interaction context>`
- **Non-Goals (Explicitly Out of Scope)**:
  1. `<Boundary 1>`
  2. `<Boundary 2>`

---

## 2. System-Fit & Multi-Team Reuse Evidence (Rule of Three)

Demonstrate that this proposal meets the Core DS inclusion bar (either universal accessibility/brand/legal primitive OR validated demand across `>= 3` distinct product teams).

| # | Consuming Product Team / Domain | Concrete Use Case & Link to Figma / Prod Screen | Target Adoption Quarter |
| :-: | :--- | :--- | :---: |
| 1 | `<Team Alpha>` | `<Use case description + URL>` | `<Q1 YYYY>` |
| 2 | `<Team Beta>` | `<Use case description + URL>` | `<Q1 YYYY>` |
| 3 | `<Team Gamma>` | `<Use case description + URL>` | `<Q2 YYYY>` |

- **Universal Primitive Justification (if `< 3` teams)**: `<Applicable WCAG, legal/LGPD, or brand foundation rationale, or write "Not applicable — meets Rule of Three">`

---

## 3. Visual Anatomy, States & Content Contract

### 3.1 Structural Anatomy & Named Slots
Link to Figma exploration branch: `<https://figma.com/file/...>`

| Part # | Slot / Element Name | HTML Element / ARIA Role | Required | Overflow & Responsive Behavior |
| :-: | :--- | :--- | :---: | :--- |
| 1 | `root` | `<button / div / dialog>` | Yes | `<Width/height, wrapping, mobile breakpoint behavior>` |
| 2 | `leadingIcon` | `<span aria-hidden="true">` | No | `<Fixed 16px/20px optical alignment>` |
| 3 | `label` | `<span>` | Yes | `<Single-line ellipsis or multi-line wrap with max 2 lines>` |

### 3.2 Canonical State & Mode Coverage
Confirm visual specifications exist for every applicable state across **Light**, **Dark**, and **High-Contrast (`forced-colors: active`)** modes:

- [ ] `default` / `hover` / `focus-visible` / `active`
- [ ] `disabled` / `loading` / `selected` / `invalid` / `read-only` / `skeleton`
- [ ] RTL mirroring and `+35%` localization text-expansion verified

---

## 4. Design Token Impact (W3C DTCG)

List all Tier 2 semantic tokens consumed and any new Tier 3 component tokens proposed. Confirm zero raw hex or magic pixel literals.

| Proposed Token Path | Tier | `$type` | Alias Target (`{tier2.path}`) | Breaking Change? |
| :--- | :---: | :--- | :--- | :---: |
| `component.<name>.bg.default` | Tier 3 | `color` | `{color.action.primary.default}` | No (Additive) |
| `component.<name>.border.focus` | Tier 3 | `color` | `{color.border.focus}` | No (Additive) |

---

## 5. Engineering API & Bundle Impact

### 5.1 Proposed TypeScript Interface

```typescript
import type { ComponentPropsWithoutRef, ReactNode } from 'react';

export interface ComponentNameProps extends ComponentPropsWithoutRef<'button'> {
  /** Visual hierarchy variant mapped to Tier 3 tokens. */
  variant?: 'primary' | 'secondary' | 'ghost' | 'danger';
  /** Ergonomic size scale preserving >= 24px (44px touch) target floor. */
  size?: 'sm' | 'md' | 'lg';
  /** Displays layout-stable busy indicator and sets aria-busy="true". */
  loading?: boolean;
  /** Optional leading decorative icon slot. */
  leadingIcon?: ReactNode;
}
```

### 5.2 Technical & Performance Constraints
- **SSR & Hydration Safety**: `<Confirm zero window/document access during initial render>`
- **Estimated Gzipped Bundle Delta**: `<e.g., +2.4 KB gzipped (within 4 KB primitive budget)>`
- **External Dependencies Added**: `<None — zero new runtime dependencies, or justify vetted primitive>`
- **3D SemVer Classification Justification**: `<Explain API, Token, and Visual/Layout impact>`

---

## 6. Accessibility & Keyboard Specification (WCAG 2.2 AA)

- **WAI-ARIA APG Pattern**: `<Link to exact W3C APG pattern>`
- **Keyboard Interaction Map**:
  - `Tab` / `Shift+Tab`: `<Focus entry and exit behavior>`
  - `Enter` / `Space`: `<Activation or selection behavior>`
  - `Escape`: `<Dismissal and focus restoration target, if overlay>`
  - `Arrow Keys`: `<Roving tabindex or roving active-descendant rules, if composite>`
- **Screen-Reader Announcement Spec**:
  - Resting focus: `"<Expected VoiceOver / NVDA output>"`
  - Error / Loading state: `"<Expected live-region or state announcement>"`
- **Reduced Motion & Target Size**: `<Confirm prefers-reduced-motion fallback and >= 24x24px (44x44px touch) hit target>`

---

## 7. Alternatives Considered

Document at least two viable alternatives and explain why they were rejected.

| Alternative | Summary | Reason Not Selected |
| :--- | :--- | :--- |
| **Option A: Compose existing primitives** | `<Describe composition approach>` | `<Explain exact ergonomic or a11y limitation>` |
| **Option B: Alternative API shape** | `<Describe alternate prop/slot contract>` | `<Explain maintainability or bundle trade-off>` |

---

## 8. Migration & Rollout Plan

- **Breaking Changes**: `<None, or list exact breaking diffs>`
- **Deprecation Window**: `<Not applicable, or specify >= 1–2 major releases / 6-month sunset date>`
- **Automated Codemod**: `<Not applicable, or specify jscodeshift/ts-morph transform name>`
- **Pilot Rollout**: `<Name the first pilot squad validating beta release before stable promotion>`

---

## 9. Three-Gate Ratification Sign-Off

| Review Gate | Reviewer (`@handle`) | Status (`Pending` / `Approved` / `Changes Requested`) | Date |
| :--- | :--- | :---: | :---: |
| **Stage 2: Triage & System-Fit** | `<@ds-lead>` | `Pending` | `<YYYY-MM-DD>` |
| **Gate 1 / Stage 3: Design Critique** | `<@ds-designer>` | `Pending` | `<YYYY-MM-DD>` |
| **Gate 2 / Stage 4: Engineering Architecture** | `<@ds-engineer>` | `Pending` | `<YYYY-MM-DD>` |
| **Gate 3 / Stage 5: Accessibility Review** | `<@a11y-specialist>` | `Pending` | `<YYYY-MM-DD>` |
| **Stage 6: Final Ratification** | `<@ds-lead>` | `Pending` | `<YYYY-MM-DD>` |
