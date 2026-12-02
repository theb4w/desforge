# States, Variants & Ergonomic TypeScript API Design

This reference defines the complete **10-State Interaction Matrix**, semantic variant and size/density architecture, component composition models (Compound Components, Polymorphic `as` vs. `asChild`/`Slot`, and Headless UI Primitives), and ergonomic TypeScript Props API engineering standards for `desforge` **Layer 6: UI Components & Engineering**.

---

## 1. Complete 10-State Interaction Matrix

Every interactive UI component MUST account for all **10 canonical interaction states** (implementing every state applicable to its control category). Visual state transitions MUST never rely on color alone, MUST never introduce Cumulative Layout Shift (CLS), and MUST remain legible across Light Mode, Dark Mode, High Contrast (`prefers-contrast: more`), and Windows Forced Colors Mode (`forced-colors: active`).

### Summary Reference Matrix

| # | State | Primary HTML / ARIA Contract | Trigger Mechanism | Key Accessibility Gate |
| :-: | :--- | :--- | :--- | :--- |
| 1 | `default` | Resting attributes (`aria-disabled` absent, `aria-invalid` absent) | Initial / idle | `>= 4.5:1` text contrast, `>= 3:1` UI border/fill contrast |
| 2 | `hover` | CSS `:hover` gated in `@media (hover: hover)` | Fine pointer enter | Zero sticky hover on touch; pointer cursor on links/buttons |
| 3 | `focus-visible` | CSS `:focus-visible` / `:has(:focus-visible)` | Keyboard `Tab` / programmatic focus | WCAG 2.2 SC 2.4.11 & 2.4.13: `>= 2px` ring, `>= 3:1` contrast, offset |
| 4 | `active` / `pressed` | CSS `:active` (transient) or `aria-pressed="true"` (toggle) | Pointer down / `Space` / `Enter` | Distinguish transient depression from persistent toggle state |
| 5 | `selected` | `aria-selected="true"`, `aria-current="page"`, or `aria-checked="true"` | Click / `Space` / `Enter` / arrows | Non-color indicator (check, dot, indicator bar) + ARIA state |
| 6 | `disabled` | Native `disabled` OR focusable `aria-disabled="true"` | Prop / permission / form state | Prefer `aria-disabled="true"` when user needs tooltip explanation |
| 7 | `read-only` | Native `readonly` / `aria-readonly="true"` | Prop / locked record | Remains focusable, text-selectable, copyable, and form-submittable |
| 8 | `loading` / `busy` | `aria-busy="true"` + `role="status"` live region | Async mutation | Width-preserving overlay (zero CLS) + duplicate-submit guard |
| 9 | `error` / `invalid` | `aria-invalid="true"` + `aria-describedby={errorId}` | Validation failure | Icon + border + explicit remediation text (never color alone) |
| 10 | `success` / `valid` | Positive feedback icon + optional `aria-describedby` | Verified async/format check | Subtle confirmation without visual overload or layout shift |

### Exhaustive Specification of All 10 States

#### 1. `default` (Resting)
- **Visual Token Delta**: Baseline resting tokens (`--button-primary-bg-default`, `--input-bg-default`, `--input-border-default`, `--text-primary`). Filled controls without a visible border MUST still declare `border: 1px solid transparent` so their geometry does not shift when a border appears in Forced Colors Mode.
- **ARIA / HTML Attribute**: Clean baseline semantics (`type="button"`, `aria-invalid` omitted or `"false"`, `aria-busy` omitted or `"false"`).
- **Pointer & Keyboard Trigger**: Component idle with no active pointer hover, keyboard focus, or pending mutation.
- **Screen-Reader Announcement**: Announces accessible name, native role, and current value (for example, `"Save changes, button"` or `"Work email, edit text"`).
- **High-Contrast & Forced Colors Behavior**: Under `forced-colors: active`, system colors (`ButtonFace`, `ButtonText`, `Field`, `FieldText`, `CanvasText`) take over cleanly; `1px solid transparent` becomes a crisp `1px solid ButtonBorder` / `CanvasText` boundary.

#### 2. `hover` (Pointer-Fine Only)
- **Visual Token Delta**: Shifts surface or border luminance by one perceptual step (`--button-primary-bg-hover`, `--action-secondary-bg-hover`, `--border-strong`) with `--interaction-fast` transition.
- **ARIA / HTML Attribute**: Purely visual pointer affordance; no ARIA attribute changes (never announce hover-only changes to screen readers).
- **Pointer & Keyboard Trigger**: Fine pointing device (`mouse`, `trackpad`, `stylus`) enters hit area. **MUST be gated inside `@media (hover: hover) and (pointer: fine)`** so touch taps on iOS/Android do not leave controls stuck in a simulated hover state.
- **Screen-Reader Announcement**: None (hover is non-semantic).
- **High-Contrast & Forced Colors Behavior**: Under `forced-colors: active`, apply `border-color: Highlight` or `outline-color: Highlight` inside `@media (hover: hover)` so pointer feedback remains perceivable when background fills are stripped.

#### 3. `focus-visible` (Keyboard & Programmatic Focus)
- **Visual Token Delta**: High-contrast outer focus ring (`outline: 2px solid var(--border-focus); outline-offset: 2px;`) or dual-ring shadow (`--elevation-focus`) ensuring `>= 3:1` contrast against both the control surface and the outer page canvas (**WCAG 2.2 SC 2.4.13 Focus Appearance**). Must never be clipped by `overflow: hidden` ancestors or obscured by sticky headers/footers (**WCAG 2.2 SC 2.4.11 Focus Not Obscured**).
- **ARIA / HTML Attribute**: Native browser `:focus-visible` pseudo-class (shows ring on keyboard `Tab`/arrow navigation and programmatic focus, suppresses noisy ring on mouse click for buttons while keeping it on text inputs).
- **Pointer & Keyboard Trigger**: Keyboard `Tab`, `Shift+Tab`, arrow keys (roving tabindex), or `.focus()` restoration after closing a dialog/popover.
- **Screen-Reader Announcement**: Announces accessible name, role, state, and any `aria-describedby` hint/error immediately on focus arrival.
- **High-Contrast & Forced Colors Behavior**: Never use `outline: none` without a `forced-colors`-safe replacement (`box-shadow` is stripped in Windows Forced Colors Mode!). Always keep a real CSS `outline: 2px solid var(--border-focus)` (or `2px solid transparent` fallback alongside box-shadow) so `Highlight` outlines remain unmistakably visible.

#### 4. `active` / `pressed` (Transient vs. Persistent Toggle)
- **Visual Token Delta**:
  - *Transient (`:active`)*: Deepened background fill (`--button-primary-bg-active`) and subtle micro-compression (`transform: scale(0.98)` disabled under `prefers-reduced-motion: reduce`).
  - *Persistent Toggle (`[aria-pressed="true"]`)*: High-contrast filled or inverted surface (`--action-primary-bg` + `--action-primary-fg`) paired with a border or icon state change.
- **ARIA / HTML Attribute**: Transient click uses CSS `:active` (plus `data-active="true"` when simulating active visual feedback during keyboard `Space`/`Enter` hold). Persistent toggle buttons MUST declare `aria-pressed="true"` or `aria-pressed="false"` (or `"mixed"`).
- **Pointer & Keyboard Trigger**: Pointer button down (`:active`), or keyboard `Space` / `Enter` activation.
- **Screen-Reader Announcement**: Transient activation announces resulting action/navigation; toggle buttons announce `"Bold, toggle button, pressed"` / `"not pressed"`.
- **High-Contrast & Forced Colors Behavior**: Persistent `[aria-pressed="true"]` MUST swap to `background-color: Highlight; color: HighlightText; forced-color-adjust: none;` (or explicit `SelectedItem` / `SelectedItemText` system colors) so active toggles remain distinguishable from resting buttons.

#### 5. `selected` (Active Choice / Current Route / Checked Item)
- **Visual Token Delta**: Distinct selected fill (`--surface-subtle` or `--action-primary-bg`), indicator bar/checkmark (`--action-primary-bg` / `--text-brand`), and bolded label weight where layout width permits (avoid bolding inline horizontal tabs if it shifts sibling tab widths — reserve bold width or use `text-shadow`/indicator bars).
- **ARIA / HTML Attribute**: Context-specific semantic attribute:
  - `aria-selected="true"` for `role="tab"`, `role="option"`, `role="gridcell"`, `role="treeitem"`.
  - `aria-current="page"` (or `"step"`, `"location"`, `"date"`) for navigation links, breadcrumbs, pagination, and calendar today.
  - `checked` / `aria-checked="true|mixed"` for `Checkbox`, `Radio`, `Switch`, `menuitemcheckbox`, `menuitemradio`.
- **Pointer & Keyboard Trigger**: Click, `Space`, `Enter`, or arrow-key selection in single-select widgets (`Radio`, automatic `Tabs`).
- **Screen-Reader Announcement**: Explicitly appends `"selected"`, `"current page"`, or `"checked"` to the item announcement.
- **High-Contrast & Forced Colors Behavior**: Pair `SelectedItem`/`SelectedItemText` (or `Highlight`/`HighlightText`) with a non-color geometric cue (checkmark SVG, `2px` underline bar, or solid border) so selection survives custom user stylesheets.

#### 6. `disabled` (Native `disabled` vs. Focusable `aria-disabled="true"`)
- **Visual Token Delta**: Muted surface and foreground (`--action-disabled-bg`, `--action-disabled-fg`, `--action-disabled-border`), `cursor: not-allowed` on pointer-fine, zero hover/active transitions. Do NOT rely on `opacity: 0.3` across an entire subtree if it pushes text or borders into unreadable ghosting.
- **ARIA / HTML Attribute**: Two distinct engineering modes — choose intentionally:
  1. **Hard Disabled (native `disabled`)**: Removes the element from the `Tab` order, blocks all pointer/keyboard events, and excludes form controls from form submission. Appropriate ONLY when the reason is self-evident and no explanation is needed (for example, `Previous` button on page 1 when focus management is unaffected).
  2. **Soft Disabled (`aria-disabled="true"` — Recommended Default for Buttons & Gated Actions)**: Keeps the control **keyboard-focusable** so screen-reader and keyboard users can discover that the action exists, read an attached `Tooltip` or `aria-describedby` explanation ("Complete billing address to continue"), and understand how to unlock it. Component event handlers MUST intercept `onClick`, `onKeyDown` (`Enter`/`Space`), and `onSubmit` to prevent execution while `aria-disabled="true"`.
- **Pointer & Keyboard Trigger**: Non-executable; soft-disabled remains reachable via `Tab` and triggers associated explanatory tooltips.
- **Screen-Reader Announcement**: Announces `"Submit order, button, dimmed"` (VoiceOver) or `"Submit order, button, unavailable"` (NVDA/JAWS) followed by any `aria-describedby` unlock instruction.
- **High-Contrast & Forced Colors Behavior**: Maps to `GrayText` system color in `forced-colors: active` with `border-color: GrayText` so disabled controls remain structurally distinguishable from enabled controls.

#### 7. `read-only` (Locked Yet Accessible & Submittable)
- **Visual Token Delta**: Subtle recessed background (`--surface-subtle`) with dashed or muted hairline border (`--border-subtle`) and primary readable ink (`--text-primary` at full `>= 7:1` contrast — NEVER dimmed like `disabled`). Optional lock icon adornment.
- **ARIA / HTML Attribute**: Native `readonly` attribute on `<input>`/`<textarea>` (or `aria-readonly="true"` on custom composite controls such as `Select`/`DatePicker`).
- **Pointer & Keyboard Trigger**: Fully focusable via `Tab`; text is selectable and copyable (`Ctrl+C` / `Cmd+C`); value **IS included** in native `<form>` submission (unlike `disabled` inputs, which are omitted from `FormData`). Typing/mutating keys are ignored.
- **Screen-Reader Announcement**: Announces `"API Key, read-only, edit text, sk_live_..."`.
- **High-Contrast & Forced Colors Behavior**: Preserves `FieldText` full-contrast ink so locked reference data (account IDs, confirmed invoice totals, API keys) remains effortlessly readable.

#### 8. `loading` / `busy` (Async Mutation State)
- **Visual Token Delta**: **Zero-CLS Width-Preserving Overlay**: Keep the original label rendered with `visibility: hidden` (preserving exact intrinsic width and height) while overlaying a centered `Spinner` (`position: absolute; inset: 0;`). Optionally render `loadingText` when explicit status wording ("Saving...") is preferred and layout width is stable.
- **ARIA / HTML Attribute**: `aria-busy="true"` on the control (or container), `data-loading="true"` styling hook, and an internal `<span role="status" aria-live="polite">` (`VisuallyHidden`) announcing `"Saving changes..."` on transition into loading. Keep the button **focusable** (never toggle native `disabled` mid-click, which ejects keyboard focus to `document.body`!).
- **Pointer & Keyboard Trigger**: Programmatic async state (`loading={true}`). Event handlers MUST short-circuit clicks and `Enter`/`Space` keydowns to guarantee **duplicate-submit protection** (idempotency guard).
- **Screen-Reader Announcement**: Announces `"Saving changes"` politely via `role="status"` without stealing focus, and reports `"busy"` if re-focused while pending.
- **High-Contrast & Forced Colors Behavior**: Spinner stroke uses `currentColor` so it automatically adapts to `ButtonText` / `CanvasText` in Forced Colors Mode; animation slows or pulses gently under `prefers-reduced-motion: reduce`.

#### 9. `error` / `invalid` (Validation Failure)
- **Visual Token Delta**: Explicit danger border (`--input-border-invalid` / `--border-danger`, `>= 3:1` non-text contrast), optional subtle danger tint, mandatory inline error icon (`aria-hidden="true"`), and plain-language remediation copy (`--text-danger`). **Never communicate errors by border color alone** (WCAG 2.2 SC 1.4.1 Use of Color).
- **ARIA / HTML Attribute**: `aria-invalid="true"` on the control, bound via `aria-describedby={errorId}` to the visible error message element (`<p id={errorId} role="alert">` on form submit or polite live update on blur).
- **Pointer & Keyboard Trigger**: Triggered on `blur` (after user interaction) or form `submit`; cleared eagerly on `change` once the constraint is satisfied.
- **Screen-Reader Announcement**: Announces `"Work email, invalid entry, edit text, Enter an email address with an @ symbol."`.
- **High-Contrast & Forced Colors Behavior**: Because Forced Colors strips red hues, the **error icon** and **explicit text prefix** ("Error: ...") guarantee 100% perceivability without color.

#### 10. `success` / `valid` (Positive Confirmation)
- **Visual Token Delta**: Subtle positive border (`--border-success`) and trailing checkmark icon (`--text-success`, `aria-hidden="true"`) with optional concise confirmation text ("Username available"). Apply selectively for high-uncertainty async checks (username availability, coupon code validation, password strength threshold) — avoid painting every valid field green, which creates visual noise and obscures real errors.
- **ARIA / HTML Attribute**: `aria-invalid="false"` (or omitted), optional `aria-describedby={statusId}` pointing to a polite `role="status"` confirmation message for async validation.
- **Pointer & Keyboard Trigger**: Triggered after successful async verification or passing a complex constraint format.
- **Screen-Reader Announcement**: Announces `"Username available"` politely only when async verification resolves.
- **High-Contrast & Forced Colors Behavior**: Checkmark icon + confirmation text remain fully legible via `CanvasText` even when green border hues are overridden by the OS theme.

---

## 2. Semantic Variants, Density & Size Scales

### Semantic Intent Variants

Variants encode **functional hierarchy and user intent**, never arbitrary colors (`blue`, `red`, `gray`):

| Variant | Alias | Visual Hierarchy | Token Contract | Usage Rule |
| :--- | :--- | :--- | :--- | :--- |
| `primary` | `solid` | Highest emphasis | `button.primary.bg-default`, `button.primary.fg-default` | At most **1 primary CTA** per visible section, card, or modal footer. |
| `secondary` | `outline` | Medium emphasis | `button.secondary.bg-default`, `button.secondary.border-default`, `button.secondary.fg-default` | Supporting actions ("Cancel", "Export", "Filter") paired beside a primary CTA. |
| `tertiary` | `ghost` | Low emphasis | `transparent` rest -> `action.secondary.bg-hover`, `text.primary` | Toolbar actions, dense table row actions, dismiss/close icon buttons. |
| `destructive` | `danger` | High-risk mutation | `button.danger.bg-default`, `button.danger.fg-default` | Irreversible or high-impact actions ("Delete workspace", "Revoke token"); pair with confirmation `alertdialog` when irreversible. |
| `link` | `inline` | Navigational emphasis | `transparent` bg, `text.brand`, underline on hover/focus | Inline or low-chrome actions visually styled as links while preserving `<button>` semantics. |

### Size Scales & Touch-Target Ergonomics

| Size | Visual Height | Horizontal Padding | Typography Token | Fine-Pointer Floor (WCAG 2.2 SC 2.5.8) | Coarse-Pointer Touch Floor (HIG / Material) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `sm` | `32px` (`2rem`) | `12px` (`0.75rem`) | `typography.label-sm` | `>= 24x24px` (passes natively) | `>= 44x44px` via `::after` hit-area expansion |
| `md` (default) | `40px` (`2.5rem`) | `16px` (`1rem`) | `typography.label-md` | `>= 24x24px` (passes natively) | `>= 44x44px` via `::after` hit-area expansion |
| `lg` | `48px` (`3rem`) | `20px` (`1.25rem`) | `typography.label-lg` | `>= 24x24px` (passes natively) | `>= 48x48px` (passes natively) |

#### Deterministic Hit-Area Expansion (Zero Visual Distortion)

When compact controls (`sm` buttons, `20x20px` checkboxes, `28px` icon buttons) render on touch devices (`@media (pointer: coarse)`), expand the interactive hit target to `>= 44x44px` using a transparent pseudo-element without bloating visual spacing:

```css
.control {
  position: relative;
  min-height: 2rem; /* 32px visual height for sm */
}

@media (pointer: coarse) {
  .control::after {
    content: "";
    position: absolute;
    inset: 50% auto auto 50%;
    transform: translate(-50%, -50%);
    min-width: 44px;
    min-height: 44px;
    width: 100%;
    height: 100%;
  }
}
```

Ensure adjacent compact controls maintain `>= 8px` visual spacing so expanded hit areas do not overlap unintentionally.

---

## 3. Component Composition Architectures

### 3.1 Compound Components vs. Prop-Explosion Anti-Pattern

**The Prop-Explosion Anti-Pattern**: Passing dozens of configuration props (`title`, `subtitle`, `headerIcon`, `showClose`, `footerAlign`, `primaryActionLabel`, `onPrimaryAction`, `secondaryActionLabel`, `bodyClassName`) into a monolithic `<Modal>` creates brittle APIs that cannot accommodate custom badges, forms, or conditional slots without adding ever more flags.

**The Compound Component Pattern**: Split multi-slot Tier 2/Tier 3 components into cohesive sub-components sharing implicit state (`open`, `onOpenChange`, `titleId`, `descriptionId`) via React Context:

```tsx
import { createContext, useContext, useId, type ReactNode } from "react";

interface DialogContextValue {
  open: boolean;
  onOpenChange: (nextOpen: boolean) => void;
  titleId: string;
  descriptionId: string;
}

const DialogContext = createContext<DialogContextValue | null>(null);

function useDialogContext(componentName: string): DialogContextValue {
  const ctx = useContext(DialogContext);
  if (!ctx) {
    throw new Error(`<${componentName}> must be rendered inside <Dialog.Root>.`);
  }
  return ctx;
}

export function DialogRoot({
  open,
  onOpenChange,
  children,
}: {
  open: boolean;
  onOpenChange: (nextOpen: boolean) => void;
  children: ReactNode;
}) {
  const titleId = useId();
  const descriptionId = useId();
  return (
    <DialogContext.Provider value={{ open, onOpenChange, titleId, descriptionId }}>
      {children}
    </DialogContext.Provider>
  );
}

export function DialogTitle({ children }: { children: ReactNode }) {
  const { titleId } = useDialogContext("Dialog.Title");
  return <h2 id={titleId} data-slot="dialog-title">{children}</h2>;
}

// Exported namespace: Dialog.Root, Dialog.Trigger, Dialog.Content, Dialog.Title, Dialog.Description, Dialog.Close
```

**Rule of Thumb**: Use flat props for Tier 1 Primitives (`Button`, `Input`, `Badge`); use **Compound Components** for Tier 2/Tier 3 multi-slot containers (`Dialog`, `Tabs`, `Accordion`, `Select`, `DropdownMenu`, `Card`).

### 3.2 Polymorphic `as` Prop vs. Radix-Style `asChild` / `Slot` Composition

| Dimension | Polymorphic `as` Prop (`<Button as="a" href="/docs">`) | `asChild` / `Slot` Composition (`<Button asChild><a href="/docs">Docs</a></Button>`) |
| :--- | :--- | :--- |
| **TypeScript Complexity** | High: requires generic `ElementType` constraints, `ComponentPropsWithRef<C>`, and `Omit` wrappers that degrade IDE autocomplete and slow `tsc` type-checking at scale. | Low: `<Button>` keeps a single concrete prop interface (`ButtonProps & { asChild?: boolean }`); the child element (`<a>`, Next.js `<Link>`) retains its own native type checking. |
| **Ref Forwarding** | Fragile: generic `forwardRef` loses type inference without unsafe casts. | Clean: `Slot` merges parent and child refs via a deterministic `composeRefs` helper. |
| **Prop & Event Merging** | Parent overwrites or collides with target element props (for example, `type` or `onClick`). | `Slot` explicitly merges `className`, `style`, `data-*` attributes, and chains event handlers (`parentOnClick` + `childOnClick`). |
| **Recommendation** | Acceptable only for simple typography primitives (`<Text as="p" \| "span" \| "label">`) with a closed union of tags. | **Recommended default** for interactive primitives (`Button`, `Trigger`, `MenuItem`) that must compose with router `<Link>` components. |

```tsx
import { cloneElement, isValidElement, type ReactElement, type ReactNode } from "react";

export interface SlotProps extends React.HTMLAttributes<HTMLElement> {
  children?: ReactNode;
}

export function Slot({ children, className, style, onClick, ...rest }: SlotProps) {
  if (!isValidElement<React.HTMLAttributes<HTMLElement>>(children)) {
    return null;
  }
  const child = children as ReactElement<React.HTMLAttributes<HTMLElement>>;
  return cloneElement(child, {
    ...rest,
    ...child.props,
    className: [className, child.props.className].filter(Boolean).join(" ") || undefined,
    style: { ...style, ...child.props.style },
    onClick: (event) => {
      child.props.onClick?.(event);
      if (!event.defaultPrevented) {
        onClick?.(event);
      }
    },
  });
}
```

### 3.3 Headless UI Primitives Architecture

Do **not** hand-roll complex WAI-ARIA state machines, focus traps, collision-aware popovers, roving tabindex managers, or screen-reader workarounds from scratch when battle-tested headless primitives exist. Decouple **behavior** from **visual presentation**:

| Headless Library | Core Strength | Ideal Fit |
| :--- | :--- | :--- |
| **Radix UI Primitives** | Ergonomic compound APIs (`asChild`), mature Dialog/Select/Menu/Popover accessibility, per-primitive NPM packages. | React design systems prioritizing ergonomic composition and rapid delivery. |
| **React Aria (Adobe)** | Deepest cross-platform/AT normalization (iOS VoiceOver, NVDA, pointer/touch press hooks, DatePicker/Table/Grid virtualization). | Enterprise apps needing rock-solid internationalized DatePickers, DataTables, and mobile AT parity. |
| **Base UI (MUI)** | Zero-dependency React primitives with first-class render-prop/styling hooks and native CSS integration. | Modern React 19+ libraries wanting clean unstyled primitives with minimal runtime overhead. |
| **Ark UI (Chakra / Zag.js)** | Finite state machines (Zag.js) shared across React, Vue, and Solid. | Multi-framework organizations maintaining design system parity across React and Vue/Solid apps. |

**Architecture Boundary**: Always wrap headless primitives inside your own design system package (`@acme/ui`) so consuming product teams import `@acme/ui` exclusively—never importing `@radix-ui/*` directly. This preserves the freedom to swap headless engines in a minor/major release without breaking product code.

---

## 4. Ergonomic TypeScript Props API Design

### 4.1 Making Illegal States Unrepresentable (Discriminated Unions)

Use TypeScript discriminated unions to turn runtime accessibility and logic bugs into compile-time errors:

```tsx
import type { ComponentPropsWithoutRef, ReactNode } from "react";

// 1. IconButton MUST receive an accessible name (aria-label OR aria-labelledby)
type AccessibleNameProps =
  | { "aria-label": string; "aria-labelledby"?: never }
  | { "aria-labelledby": string; "aria-label"?: never };

export type IconButtonProps = Omit<
  ComponentPropsWithoutRef<"button">,
  "children" | "aria-label" | "aria-labelledby"
> &
  AccessibleNameProps & {
    icon: ReactNode;
    variant?: "primary" | "secondary" | "ghost" | "destructive";
    size?: "sm" | "md" | "lg";
    loading?: boolean;
    softDisabled?: boolean;
  };

// 2. Mutual exclusivity between Action Button and Navigation Link
export type ActionControlProps =
  | ({ href: string } & ComponentPropsWithoutRef<"a"> & { onClick?: never; type?: never })
  | ({ href?: never } & ComponentPropsWithoutRef<"button">);
```

### 4.2 Native HTML Extension & Ref Forwarding

- Extend `ComponentPropsWithoutRef<'button'>` (never hand-redeclare `onClick`, `id`, `aria-*`, `data-*`, or `tabIndex`). Omit only props whose types you intentionally narrow (for example, `Omit<ComponentPropsWithoutRef<'input'>, 'size'>` so `size?: 'sm' | 'md' | 'lg'` does not collide with HTML's numeric `size` attribute).
- **React 18 & 19 Compatibility**: Use `forwardRef<HTMLButtonElement, ButtonProps>` with explicit `Button.displayName = "Button"` for React 18 compatibility (React 19 accepts `ref` directly as a prop while continuing to support `forwardRef` seamlessly).

### 4.3 Controlled + Uncontrolled Pattern (`useControllableState`)

Every stateful component (`Tabs`, `Accordion`, `Dialog`, `Switch`, `Select`) MUST support both **uncontrolled** (`defaultValue` / `defaultOpen`) and **controlled** (`value` / `open` + `onValueChange` / `onOpenChange`) modes deterministically:

```tsx
import { useCallback, useRef, useState } from "react";

interface UseControllableStateParams<T> {
  value?: T;
  defaultValue: T;
  onChange?: (nextValue: T) => void;
}

export function useControllableState<T>({
  value,
  defaultValue,
  onChange,
}: UseControllableStateParams<T>): readonly [T, (next: T | ((prev: T) => T)) => void] {
  const [uncontrolledValue, setUncontrolledValue] = useState<T>(defaultValue);
  const isControlled = value !== undefined;
  const currentValue = isControlled ? value : uncontrolledValue;
  const valueRef = useRef(currentValue);
  valueRef.current = currentValue;

  const setValue = useCallback(
    (next: T | ((prev: T) => T)) => {
      const resolved =
        typeof next === "function" ? (next as (prev: T) => T)(valueRef.current) : next;
      if (!Object.is(resolved, valueRef.current)) {
        if (!isControlled) {
          setUncontrolledValue(resolved);
        }
        onChange?.(resolved);
      }
    },
    [isControlled, onChange]
  );

  return [currentValue, setValue] as const;
}
```

### 4.4 `data-*` Styling Contract & Native Naming Conventions

Expose deterministic `data-*` attributes on component DOM nodes so CSS Modules, Tailwind v4 arbitrary variants, and external theme overrides can target states without brittle internal class names:

```css
/* Token-bound CSS Modules consuming semantic data-* attributes */
.root[data-variant="primary"] {
  background-color: var(--button-primary-bg-default);
  color: var(--button-primary-fg-default);
}

.root[data-state="open"] .chevron {
  transform: rotate(180deg);
}

.root[data-disabled="true"] {
  background-color: var(--button-disabled-bg);
  color: var(--button-disabled-fg);
  cursor: not-allowed;
}
```

**Canonical Naming Conventions (Native HTML Parity)**:
- Prefer native HTML boolean names (`disabled`, `readOnly`, `required`, `checked`, `open`, `loading`, `invalid`, `fullWidth`) over inconsistent `is*` / `has*` prefixes (`isDisabled`, `isLoading`, `hasError`). Native parity eliminates cognitive friction when mixing design system components with standard JSX elements.
- Pair controlled/uncontrolled props predictably: `open` / `defaultOpen` / `onOpenChange`; `value` / `defaultValue` / `onValueChange`; `checked` / `defaultChecked` / `onCheckedChange`.
- Tag structural sub-elements with `data-slot="button-label"`, `data-slot="dialog-header"`, and state with `data-state="open" | "closed" | "checked" | "unchecked" | "indeterminate"`.

---

## 5. Anti-Patterns & Failure Modes

| Anti-Pattern | Failure Mode in Production | Deterministic Remediation |
| :--- | :--- | :--- |
| **Boolean Explosion (`primary`, `secondary`, `danger` as separate booleans)** | Callers can pass `<Button primary danger />`, creating undefined visual precedence. | Collapse mutually exclusive options into a single union prop: `variant?: "primary" \| "secondary" \| "ghost" \| "destructive"`. |
| **Un-gated `:hover` Styles** | On iOS/Android touchscreens, tapping a button leaves it permanently stuck in its `:hover` fill until the user taps elsewhere. | Wrap every `:hover` rule inside `@media (hover: hover) and (pointer: fine)`. |
| **Removing Focus Outline (`outline: none`)** | Keyboard users lose track of focus; `box-shadow`-only rings vanish completely in Windows Forced Colors Mode. | Keep a real `outline: 2px solid var(--border-focus); outline-offset: 2px;` on `:focus-visible`. |
| **Hard-Disabling Mid-Submit (`disabled={isLoading}`)** | Toggling native `disabled` while focused ejects keyboard focus to `document.body` and hides loading state from screen readers. | Keep the button focusable with `aria-busy="true"`, guard `onClick`/`onKeyDown`, and announce status via `<span role="status" aria-live="polite">`. |
| **Switching Controlled <-> Uncontrolled Mid-Lifecycle** | Passing `value={undefined}` initially and then a string later triggers React state desynchronization warnings. | Normalize initial state cleanly and document strict controlled vs. uncontrolled usage in `useControllableState`. |
| **Leaking Internal Headless Props Directly** | Exposing raw `@radix-ui/*` props ties product teams to a specific vendor version and blocks future migration. | Curate a narrow, documented public TypeScript interface in `@acme/ui` and map to headless internals privately. |
