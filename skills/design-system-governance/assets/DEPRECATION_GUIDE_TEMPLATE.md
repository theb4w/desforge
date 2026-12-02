# Deprecation & Migration Guide: <Deprecated Symbol / Token / Component>

> **Status:** `Deprecated` | **Sunset Policy:** Minimum 1–2 Major Releases / 6 Calendar Months
> **Support Channel:** `#design-system-help` | **Tracking Issue:** `<https://github.com/org/ds/issues/NNNN>`

---

## 1. Deprecation Metadata & Sunset Timeline

| Field | Value |
| :--- | :--- |
| **Deprecated Artifact** | `<Package & Symbol, e.g., @org/ds-react: Button props intent & isDisabled>` |
| **Official Replacement** | `<Package & Symbol, e.g., @org/ds-react: Button props variant & disabled>` |
| **Deprecation Announced In** | `v<4.2.0>` (`<YYYY-MM-DD>`) |
| **Dev-Mode Warning Active Since** | `v<4.2.0>` (`process.env.NODE_ENV !== 'production'`, deduplicated once per session) |
| **Scheduled Hard Removal** | `v<5.0.0>` (`<YYYY-MM-DD>`, `>= 6` months after announcement) |
| **Safe Removal Gate** | Remaining production consumer usage `< 1%` across tracked repositories |
| **Automated Codemod** | `npx @org/ds-codemod <transform-name> ./src` |

---

## 2. Rationale for Deprecation

Explain concisely why this API, component, or token is being retired so consumer teams understand the engineering, accessibility, or consistency benefit:

1. **API Consistency**: `<e.g., Aligns boolean disabled prop with native HTMLButtonElement attributes, eliminating duplicate prop forwarding bugs.>`
2. **Accessibility / Contrast**: `<e.g., Consolidates legacy color roles onto WCAG 2.2 AA verified Tier 2 semantic tokens.>`
3. **Maintenance & Bundle Reduction**: `<e.g., Removes 3.8 KB of redundant legacy style branches from @org/ds-react.>`

---

## 3. Code & Design Token Migration Diffs

### 3.1 React / TypeScript Component Diff

**Before (Deprecated — Removed in `v<5.0.0>`):**

```tsx
import { Button } from '@org/ds-react';

export function DeleteWorkspaceAction({ busy, onDelete }: Props) {
  return (
    <Button intent="error" isDisabled={busy} onClick={onDelete}>
      Delete workspace
    </Button>
  );
}
```

**After (Canonical Replacement):**

```tsx
import { Button } from '@org/ds-react';

export function DeleteWorkspaceAction({ busy, onDelete }: Props) {
  return (
    <Button variant="danger" disabled={busy} onClick={onDelete}>
      Delete workspace
    </Button>
  );
}
```

### 3.2 W3C DTCG Token & CSS Custom Property Diff

| Deprecated Token / CSS Variable | Replacement Token / CSS Variable | Semantic Change? |
| :--- | :--- | :--- |
| `{color.brand.error}` / `var(--ds-color-brand-error)` | `{color.feedback.danger.bg}` / `var(--ds-color-feedback-danger-bg)` | Pure rename; identical resolved Light/Dark contrast. |
| `{spacing.gutter}` / `var(--ds-spacing-gutter)` | `{layout.spacing.md}` / `var(--ds-layout-spacing-md)` | Pure rename (`1rem` / `16px`). |

### 3.3 Figma Library Migration
1. Open the Figma **Swap Library / Component Updates** modal.
2. Replace instances prefixed with `[DEPRECATED] <ComponentName>` using the canonical `<ReplacementComponent>` from the published DS library.
3. Re-bind any detached variable overrides to `{color.feedback.danger.bg}`.

---

## 4. Automated AST Codemod Execution

Run the official idempotent `jscodeshift` / `ts-morph` codemod to migrate code automatically without manual find-and-replace errors.

### Step 1: Dry-Run Preview (No Files Modified)

```bash
npx @org/ds-codemod <transform-name> ./src --dry --print
```

### Step 2: Apply Transform

```bash
npx @org/ds-codemod <transform-name> ./src
```

### Step 3: Manual Edge Cases Not Covered by Codemod
- **Dynamic Prop Spreading**: Components receiving `{...legacyButtonProps}` from external helper objects must be inspected manually by searching for `intent` and `isDisabled` in TypeScript interfaces.
- **Custom CSS Overrides**: Search stylesheets for `var(--ds-color-brand-error)` and replace with `var(--ds-color-feedback-danger-bg)` (Stylelint flags remaining occurrences automatically).

---

## 5. Post-Migration Verification Checklist

Confirm all five checks pass before merging the migration PR:

- [ ] **Zero Deprecated References**: `rg "(isDisabled|intent=\"error\"|--ds-color-brand-error)" src/` returns `0` matches.
- [ ] **TypeScript Compilation**: `pnpm typecheck` exits `0` with zero new diagnostics.
- [ ] **Stylelint Token Compliance**: `pnpm lint:styles` exits `0` with zero deprecated token warnings.
- [ ] **Zero Dev-Mode Console Warnings**: Running the local app and unit test suite emits zero `[ds-deprecation]` console warnings.
- [ ] **Visual & Accessibility Regression Pass**: Existing Playwright/Chromatic snapshots and `axe-core` WCAG 2.2 AA tests pass in both Light and Dark modes.
