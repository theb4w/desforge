# Component Specification: `<ComponentName>`

> **Status:** Draft | Review | Approved | Deprecated
> **Layer:** Layer 5 (UI Kit) & Layer 7 (Code Engineering)
> **Owner:** Design Systems Engineering
> **Version:** `1.0.0` (SemVer)
> **WAI-ARIA APG Pattern:** `<Link to exact WAI-ARIA Authoring Practices Guide pattern>`

---

## 1. Overview & Use-Cases

### Purpose
State in two sentences what user intent this component resolves and its primary visual role in the interface hierarchy.

### When to Use
- Triggering an immediate, stateful action on the current view (form submission, modal confirmation, record creation).
- Representing a clear primary, secondary, subtle, or destructive call to action.

### When NOT to Use
- Navigating to another URL or route without a state mutation (use an `<a>` or `Link` component so native browser behaviors such as middle-click, copy-link, and screen-reader link lists remain intact).
- Toggling a persistent binary setting on or off (use `Switch` or `ToggleButton` with `aria-pressed`).

---

## 2. Anatomy & Slot Diagram

```text
+-------------------------------------------------------------------+
|  [ Root Container: <button> ]                                     |
|  +---------------+  +----------------------+  +----------------+  |
|  | Leading Icon  |  | Label Slot (text)    |  | Trailing Icon  |  |
|  | (optional,    |  | (required accessible |  | (optional,     |  |
|  | aria-hidden)  |  |  name; single line)  |  | aria-hidden)   |  |
|  +---------------+  +----------------------+  +----------------+  |
|  [ Loading Overlay: centered spinner + sr-only role="status" ]    |
|  [ Hit-Area Pseudo-Element ::after (>= 44px on coarse pointers) ] |
+-------------------------------------------------------------------+
```

| Slot | Element / Role | Required | Constraints |
| :--- | :--- | :---: | :--- |
| **Root** | Native `<button>` | Yes | Defaults to `type="button"` to prevent accidental `<form>` submission. |
| **Leading Icon** | `<span aria-hidden="true">` | No | `16px` (`sm`/`md`) or `20px` (`lg`), inherits `currentColor`, `flex-shrink: 0`. |
| **Label** | `<span>` | Yes | Must provide a clear accessible name; icon-only buttons require explicit `aria-label`. |
| **Trailing Icon** | `<span aria-hidden="true">` | No | Used for directional affordances (external indicator, dropdown chevron); mirrors in RTL when directional. |
| **Loading Indicator** | `<span aria-hidden="true">` + `<span role="status" aria-live="polite">` | Conditional | Overlaid without altering intrinsic button width; announces `loadingText` to assistive tech. |

---

## 3. Design Token Contract Table (Tier 2 & Tier 3)

Every visual property MUST bind to a Tier 3 component token that aliases a Tier 2 semantic token. Hardcoded brand hex values are prohibited.

| Visual Property | Tier 3 Component Token | Tier 2 Semantic Alias | Light Mode Contrast / Value | Dark Mode Contrast / Value |
| :--- | :--- | :--- | :--- | :--- |
| Primary Background (Default) | `--ds-button-primary-bg-default` | `--ds-action-primary-bg` | Brand 600 (`>= 4.5:1` vs fg) | Brand 400 (`>= 4.5:1` vs fg) |
| Primary Background (Hover) | `--ds-button-primary-bg-hover` | `--ds-action-primary-bg-hover` | Brand 700 | Brand 500 |
| Primary Background (Active) | `--ds-button-primary-bg-active` | `--ds-action-primary-bg-active` | Brand 800 | Brand 600 |
| Primary Foreground | `--ds-button-primary-fg-default` | `--ds-action-primary-fg` | Neutral 0 | Neutral 950 |
| Secondary Background | `--ds-button-secondary-bg-default` | `--ds-action-secondary-bg` | Neutral 0 | Neutral 800 |
| Secondary Border | `--ds-button-secondary-border-default` | `--ds-action-secondary-border` | Neutral 300 (`>= 3:1` UI) | Neutral 700 (`>= 3:1` UI) |
| Destructive Background | `--ds-button-danger-bg-default` | `--ds-action-danger-bg` | Danger 600 (`>= 4.5:1` vs fg) | Danger 500 (`>= 4.5:1` vs fg) |
| Disabled Background | `--ds-button-disabled-bg` | `--ds-action-disabled-bg` | Neutral 100 | Neutral 800 |
| Disabled Foreground | `--ds-button-disabled-fg` | `--ds-action-disabled-fg` | Neutral 400 | Neutral 500 |
| Corner Radius | `--ds-button-radius` | `--ds-shape-control` | `8px` (`0.5rem`) | `8px` (`0.5rem`) |
| Horizontal Padding | `--ds-button-padding-x` | `--ds-layout-inset-md` | `16px` (`1rem`) | `16px` (`1rem`) |
| Vertical Padding | `--ds-button-padding-y` | `--ds-layout-inset-sm` | `8px` (`0.5rem`) | `8px` (`0.5rem`) |
| Icon-to-Label Gap | `--ds-button-gap` | `--ds-layout-gap-sm` | `8px` (`0.5rem`) | `8px` (`0.5rem`) |
| Focus Ring | `--ds-button-focus-shadow` | `--ds-elevation-focus` | `3px` offset ring (`>= 3:1`) | `3px` offset ring (`>= 3:1`) |
| State Transition | `--ds-button-transition` | `--ds-interaction-fast` | `120ms` standard easing | `120ms` standard easing |

---

## 4. Complete 10-State Behavior Matrix

| # | State | Visual Change | Cursor / Pointer | Keyboard & ARIA Behavior |
| :-: | :--- | :--- | :--- | :--- |
| 1 | **Default (Rest)** | Resting variant fill, foreground, and border tokens | `pointer` | Focusable in natural DOM tab order; `aria-disabled` omitted |
| 2 | **Hover** | Elevated hover fill token (gated inside `@media (hover: hover)`) | `pointer` | No sticky hover on touch devices |
| 3 | **Focus-Visible** | High-contrast outer focus ring (`outline` + `--ds-button-focus-shadow`) with `2px` offset | `pointer` | Triggered on keyboard navigation (`:focus-visible`), never suppressed |
| 4 | **Active / Pressed** | Deepened active fill token and subtle `translateY(1px)` press feedback (disabled under reduced motion) | `pointer` | Activated on `mousedown` or `Space`/`Enter` keydown |
| 5 | **Selected / Pressed Toggle** | High-contrast pressed surface when used as toggle variant | `pointer` | Exposes `aria-pressed="true"` (only for toggle button variants) |
| 6 | **Loading** | Label hidden visually (`visibility: hidden`) to preserve width; centered spinner displayed | `progress` | Remains focusable; sets `aria-busy="true"` and `aria-disabled="true"`; blocks click/Enter/Space; announces `loadingText` via `role="status"` |
| 7 | **Disabled (Hard)** | Muted `--ds-button-disabled-*` tokens | `not-allowed` | Native `disabled` attribute; removed from tab order; blocks all pointer/keyboard events |
| 8 | **Soft-Disabled** | Muted `--ds-button-disabled-*` tokens | `not-allowed` | Remains keyboard focusable for tooltip/explanation discoverability; sets `aria-disabled="true"`; blocks click/Enter/Space |
| 9 | **Error / Invalid** | Applies when button triggers a failed form submission or destructive warning state | `pointer` | Pairs with `aria-describedby` pointing to inline error summary (`role="alert"`) |
| 10 | **Read-Only** | Not applicable to stateless action buttons (form inputs only); if action is unavailable in read-only view, omit button or apply Soft-Disabled with explanation | `not-allowed` | Documented reason attached via `aria-describedby` |

---

## 5. Variants & Size Ergonomics

### Semantic Variants
- **`primary`**: Single highest-priority action per screen region (maximum one per card/modal footer).
- **`secondary`**: Standard supporting actions paired alongside a primary button (bordered neutral surface).
- **`ghost`**: Low-emphasis inline or toolbar actions with transparent resting background.
- **`destructive`**: Irreversible or high-impact actions (delete, revoke, terminate); always paired with confirmation dialog or undo window.

### Size Scale & Touch Target Math

| Size | Visual Height | Horizontal Padding | Font Size / Weight | Icon Size | Coarse Pointer Hit Area (`@media (pointer: coarse)`) |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **`sm`** | `32px` (`2rem`) | `12px` | `13px` / `600` | `16px` | Expands to `>= 44px × 44px` via `::after` pseudo-element |
| **`md`** (default) | `40px` (`2.5rem`) | `16px` | `14px` / `600` | `16px` | Expands to `>= 44px × 44px` via `::after` pseudo-element |
| **`lg`** | `48px` (`3rem`) | `20px` | `16px` / `600` | `20px` | Meets WCAG 2.2 AA (`24px`), Apple HIG (`44pt`), and Material 3 (`48dp`) natively |

---

## 6. WAI-ARIA & Keyboard Interaction Table

| Key / Input | Action | Condition |
| :--- | :--- | :--- |
| `Tab` | Moves keyboard focus to the button | Focusable in default, loading, and `softDisabled` states; skipped when hard `disabled` |
| `Shift + Tab` | Moves keyboard focus to the previous focusable element | Same as `Tab` |
| `Enter` | Activates the button immediately on `keydown` | Blocked when `loading`, `disabled`, or `softDisabled` |
| `Space` | Activates the button on `keyup` (prevents page scroll on `keydown`) | Blocked when `loading`, `disabled`, or `softDisabled` |
| `Pointer Click` | Invokes `onClick` handler | Blocked when `loading`, `disabled`, or `softDisabled` |

### Required ARIA Attributes
- Native `<button>` provides implicit `role="button"`—never add redundant `role="button"`.
- `aria-disabled="true"` when `softDisabled` or `loading` is active.
- `aria-busy="true"` when `loading` is active.
- `<span role="status" aria-live="polite" className="srOnly">` announces `loadingText` when entering the loading state.
- Decorative icons MUST carry `aria-hidden="true"` and `focusable="false"`.

---

## 7. Microcopy & i18n Constraints

- **Verb-First Structure:** Always pair an action verb with a specific noun (`"Save invoice"`, `"Delete project"`, `"Export CSV"`). Avoid vague labels (`"OK"`, `"Submit"`, `"Yes"`).
- **Character Budget:** Target `1–3 words` (`<= 24 characters` in English) to survive `+35%` text expansion in German, Finnish, and Portuguese without wrapping or clipping.
- **Casing:** Sentence case (`"Create account"`, not `"CREATE ACCOUNT"` or `"Create Account"`).
- **RTL Support:** Layout uses CSS logical properties (`padding-inline`, `margin-inline`, `inset-inline`) so leading/trailing icons and spacing mirror automatically under `dir="rtl"`.
- **Loading Copy:** Provide an explicit present-participle `loadingText` (`"Saving changes..."`) for screen readers.

---

## 8. TypeScript Props API

```ts
import type { ButtonHTMLAttributes, ReactNode } from 'react';

export type ButtonVariant = 'primary' | 'secondary' | 'ghost' | 'destructive';
export type ButtonSize = 'sm' | 'md' | 'lg';

export interface ButtonProps
  extends Omit<ButtonHTMLAttributes<HTMLButtonElement>, 'disabled'> {
  /** Semantic visual hierarchy. Defaults to 'primary'. */
  variant?: ButtonVariant;
  /** Ergonomic size scale. Defaults to 'md'. */
  size?: ButtonSize;
  /** Stretches button to 100% of its parent container width. */
  fullWidth?: boolean;
  /** Displays a layout-shift-free spinner and blocks activation. */
  loading?: boolean;
  /** Screen-reader announcement spoken via aria-live="polite" while loading. */
  loadingText?: string;
  /** Hard disables the native button (removes from keyboard tab order). */
  disabled?: boolean;
  /** Soft disables via aria-disabled="true" while keeping keyboard focusability. */
  softDisabled?: boolean;
  /** Optional decorative icon rendered before the label. */
  leadingIcon?: ReactNode;
  /** Optional decorative icon rendered after the label. */
  trailingIcon?: ReactNode;
  /** Button label content. */
  children?: ReactNode;
}
```

---

## 9. Testing & Performance Budgets

- **Bundle Budget:** `<= 2.0 KB` minified + gzipped (`@desforge/ui/button` subpath export).
- **Runtime CSS Cost:** `0 ms` JS style injection (static CSS Modules + CSS Custom Properties).
- **Layout Shift (CLS):** `0.000` shift when toggling `loading={true}` (intrinsic width preserved).
- **Unit & Integration Tests:** `100%` branch coverage on click/keyboard guards, `softDisabled`, `loading`, and `ref` forwarding.
- **Accessibility Tests:** `0` critical or serious `axe-core` violations across `light`, `dark`, and `high-contrast` themes.
- **Visual Regression:** Multi-theme (`light`, `dark`) and multi-viewport (`360px`, `1280px`) Playwright snapshots with `animations: 'disabled'`.

---

## 10. Release Sign-Off Gate

- [ ] Tier 2 and Tier 3 DTCG tokens validated via `validate_dtcg_tokens.py`.
- [ ] WCAG 2.2 AA contrast (`>= 4.5:1` text, `>= 3:1` focus ring and borders) verified via `check_color_contrast.py` in light and dark modes.
- [ ] Keyboard navigation (`Tab`, `Enter`, `Space`), `prefers-reduced-motion`, and Windows Forced Colors (`forced-colors: active`) manually verified.
- [ ] Storybook CSF3 stories, `autodocs`, and interactive `play` tests pass in CI.
- [ ] `size-limit` budget (`<= 2 KB` min+gzip) and Changeset SemVer entry approved.
