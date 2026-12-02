# Component Taxonomy & Anatomical Specification

This reference defines the canonical 3-Tier Component Taxonomy for `desforge` **Layer 6: UI Components & Engineering**. It reconciles Brad Frost's Atomic Design with production software engineering boundaries and specifies the exact anatomy, base semantic HTML/ARIA contract, Layer 2/Layer 3 design token bindings, keyboard/accessibility behavior, and primary failure mode for all **35 canonical UI components** (13 Primitives, 13 Composites, and 9 Complex Components).

---

## 1. Brad Frost Atomic Design Reconciliation & 3-Tier Engineering Taxonomy

Brad Frost's **Atomic Design** (Atoms -> Molecules -> Organisms -> Templates -> Pages) provided an enduring mental model for modular visual thinking, but mapping its biological metaphors directly onto production TypeScript packages creates recurring architectural friction:

1. **Ambiguous Molecule vs. Organism Boundaries**: Teams routinely waste review cycles debating whether a `SearchBar`, `Tabs`, or `Card` is a "molecule" or an "organism." Biological metaphors do not encode dependency direction, focus management, or bundle boundaries.
2. **State & Focus Ownership Is Invisible in Biology**: A `Tooltip` looks visually small ("atom-sized") yet requires a portal, collision-aware positioning, hover/focus timers, `Escape` dismissal, and `aria-describedby` wiring. Classifying it by visual size hides its engineering complexity.
3. **Templates and Pages Belong to Application Layers, Not UI Kits**: Reusable design system packages ship stateless or locally stateful UI building blocks, not domain-coupled pages.

### The Production 3-Tier Dependency DAG

`desforge` reconciles Atomic Design into a strict **3-Tier Engineering Taxonomy** governed by dependency direction, ARIA/focus orchestration, and token coupling:

| Tier | Atomic Design Equivalent | Dependency Rule (Strict DAG) | State & Focus Ownership | Token Binding Rule |
| :--- | :--- | :--- | :--- | :--- |
| **Tier 1: Primitives (13)** | Atoms | **Zero** internal UI component dependencies (may consume design tokens, icons, and headless utility hooks only). | Single DOM control or non-interactive semantic primitive; native browser focus or single-attribute state (`checked`, `disabled`, `aria-pressed`). | May define narrow **Tier 3 Component Tokens** (`button.*`, `input.*`) aliasing Tier 2 semantic tokens, or consume Tier 2 directly. |
| **Tier 2: Composites (13)** | Molecules + Small Organisms | Composes **2 or more Tier 1 Primitives** (plus optional headless positioning/disclosure primitives). Never imports Tier 3 Complex components. | Coordinates local multi-element relationships (`id`/`htmlFor`, `aria-describedby`, roving `tabindex`, `aria-activedescendant`, popover positioning, live-region announcements). | Consumes **Tier 2 Semantic Tokens** plus the composed Primitives' existing contracts; avoids duplicating Tier 3 tokens. |
| **Tier 3: Complex Components (9)** | Large Organisms + Application Shells | Composes **Tier 1 Primitives and Tier 2 Composites** into multi-region interactive surfaces or layout landmarks. | Owns heavy runtime orchestration: focus traps, inert backdrops, focus restoration, virtualized scroll windows, 2D keyboard grids, modal portals, or SVG data-visualization accessibility trees. | Consumes **Tier 2 Semantic Tokens** and narrow Tier 3 contracts strictly for structural shells (`card.*`, `dialog.*`). |

**Architectural Invariant**: Dependencies MUST flow strictly downward (`Tier 3 -> Tier 2 -> Tier 1 -> Design Tokens`). Any upward import (`Primitive` importing a `Composite`) or lateral circular import between sibling components breaks tree-shaking and fails architecture review.

---

## 2. Tier 1 — Primitives (13 Components)

Every Tier 1 Primitive is an indivisible UI building block with zero dependencies on other UI kit components.

### 1. `Button`
- **Anatomy / Slots**: `root` (`<button>`), `leadingIcon` (optional decorative SVG, `aria-hidden="true"`), `label` (text span), `trailingIcon` (optional decorative SVG, `aria-hidden="true"`), `loadingOverlay` (centered `Spinner` + visually hidden `role="status"` live region).
- **Base Semantic HTML / ARIA Role**: Native `<button type="button">` (defaulting safely to `type="button"` to prevent accidental form submission; explicit `type="submit"` or `type="reset"` when needed). Optional `aria-pressed` for toggle buttons, `aria-busy="true"` when loading, `aria-disabled="true"` for focusable soft-disabled mode.
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 3 `button.primary.*`, `button.secondary.*`, `button.danger.*`, `button.disabled.*`, `button.radius`, `button.padding-x`, `button.padding-y`, `button.gap`, `button.typography`, `button.focus-shadow`, `button.transition`; Tier 2 `border.focus`, `text.brand` (for ghost/link variants).
- **Key Keyboard & Accessibility Contract**: Focusable via `Tab`; activates on `Enter` (keydown) and `Space` (keyup); blocks duplicate activation when `aria-busy="true"` or `aria-disabled="true"`; preserves `>= 24x24px` fine-pointer and `>= 44x44px` coarse-pointer hit area; preserves `1px solid transparent` border for Windows Forced Colors Mode.
- **Primary Failure Mode**: Rendering `<div onClick={...}>` instead of `<button>` (breaking keyboard activation and screen-reader role), omitting `type="button"` inside `<form>` (causing unintended submits), or replacing label text with a spinner without preserving intrinsic width (causing Cumulative Layout Shift).

### 2. `IconButton`
- **Anatomy / Slots**: `root` (`<button>`), `icon` (single centered SVG with `aria-hidden="true"`), `loadingOverlay` (optional centered `Spinner`).
- **Base Semantic HTML / ARIA Role**: Native `<button type="button">` with **compile-time required** `aria-label` or `aria-labelledby` (enforced via TypeScript discriminated union). Optional `aria-pressed` or `aria-expanded` when acting as a toggle or disclosure trigger.
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 3 `button.*` surface/foreground/focus/transition tokens; Tier 2 `shape.control`, `layout.inset-sm`, `elevation.focus`, `interaction.fast`.
- **Key Keyboard & Accessibility Contract**: Identical activation to `Button` (`Tab`, `Enter`, `Space`). Must provide an accessible name describing the action ("Close dialog", "Filter results"), never the icon metaphor ("X", "Funnel"). Pair with a `Tooltip` on hover/focus without relying solely on `title` attributes.
- **Primary Failure Mode**: Shipping an unlabelled icon-only button that screen readers announce as "button", or shrinking the clickable hit box to `16x16px` / `20x20px` instead of expanding the interactive hit area to `>= 24x24px` (`>= 44x44px` on touch).

### 3. `Input`
- **Anatomy / Slots**: `wrapper` (optional visual frame), `leadingAdornment` (icon or static prefix), `control` (`<input>`), `trailingAdornment` (clear button, visibility toggle, or unit suffix).
- **Base Semantic HTML / ARIA Role**: Native `<input>` with explicit `type` (`text`, `email`, `password`, `number`, `tel`, `url`, `search`), `inputMode`, and `autoComplete` attributes. Supports `aria-invalid="true"`, `aria-describedby` (hint and error IDs), `aria-required="true"` / `required`, `readOnly`, and `disabled`.
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 3 `input.bg-default`, `input.bg-disabled`, `input.fg-default`, `input.fg-placeholder`, `input.border-default`, `input.border-focus`, `input.border-invalid`, `input.radius`, `input.padding-x`, `input.padding-y`, `input.typography`, `input.focus-shadow`; Tier 2 `border.success`, `surface.subtle` (for `readOnly`).
- **Key Keyboard & Accessibility Contract**: Focusable via `Tab`; standard OS text-editing shortcuts work unimpeded; placeholder text MUST meet `>= 4.5:1` contrast if conveying instructions and NEVER substitutes for a persistent `<label>`. Trailing interactive adornments (such as password reveal) must be native `<button type="button">` elements reachable via `Tab`.
- **Primary Failure Mode**: Using `placeholder` as the only label (disappearing on input and failing WCAG 2.2 SC 3.3.2), using `type="number"` for non-arithmetic identifiers like postal codes or credit cards (causing accidental scroll-wheel mutation and leading-zero stripping), or applying `user-select: none` on `readOnly` inputs.

### 4. `Textarea`
- **Anatomy / Slots**: `root` (`<textarea>`), optional `resizeHandle` (native vertical resize), optional `characterCounter` (paired via `aria-describedby`).
- **Base Semantic HTML / ARIA Role**: Native `<textarea>` with `rows`, `aria-invalid`, `aria-describedby`, `readOnly`, `disabled`, and optional `maxLength`.
- **Required Token Bindings (Tier 2 / Tier 3)**: Shares Tier 3 `input.*` color, border, radius, padding, typography, and focus-shadow tokens; Tier 2 `text.muted` for character counter and `text.danger` when exceeding soft limits.
- **Key Keyboard & Accessibility Contract**: `Tab` moves focus into and out of the control; `Enter` inserts a newline (never submits the form unless explicitly paired with `Ctrl+Enter` / `Cmd+Enter` documented to users); character counters update a polite live region only at threshold boundaries (for example, 20 characters remaining) to avoid per-keystroke screen-reader spam.
- **Primary Failure Mode**: Disabling vertical resize (`resize: none`) on fixed-height boxes without auto-growing, trapping `Tab` inside the textarea to insert indentation without an accessible escape hatch, or hard-truncating pasted text silently via `maxLength` instead of using soft validation with explicit feedback.

### 5. `Checkbox`
- **Anatomy / Slots**: `root` (label container), `input` (visually hidden or native styled `<input type="checkbox">`), `controlBox` (visual indicator square), `indicatorIcon` (checkmark or indeterminate dash SVG, `aria-hidden="true"`), `labelText` (`<span>`), optional `description`.
- **Base Semantic HTML / ARIA Role**: Native `<input type="checkbox">` paired with `<label>` (wrapped or explicit `htmlFor`/`id`). Supports tri-state via DOM property `input.indeterminate = true` and `aria-checked="mixed"` when representing partial parent selection.
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 2 `surface.canvas`, `border.default`, `border.strong`, `border.focus`, `border.danger`, `action.primary.bg`, `action.primary.fg`, `action.disabled.bg`, `action.disabled.fg`, `shape.control`, `elevation.focus`, `interaction.fast`.
- **Key Keyboard & Accessibility Contract**: Focusable via `Tab`; toggles state on `Space` (NOT `Enter`, which submits the enclosing form per native HTML behavior); clicking either the box or the label toggles state; indicator contrast against container meets `>= 3:1` (WCAG 2.2 SC 1.4.11 Non-text Contrast).
- **Primary Failure Mode**: Hiding the native `<input>` with `display: none` or `visibility: hidden` (removing it from the keyboard tab order and accessibility tree), or forgetting to sync the visual mixed dash with `input.indeterminate = true` so screen readers announce "unchecked" instead of "partially checked".

### 6. `Radio`
- **Anatomy / Slots**: `group` (`<fieldset>` + `<legend>` or `role="radiogroup"`), `item` (`<label>`), `input` (`<input type="radio">`), `controlCircle` (outer ring), `indicatorDot` (inner selected dot), `labelText`, optional `description`.
- **Base Semantic HTML / ARIA Role**: Native `<input type="radio" name="...">` grouped inside `<fieldset>` with `<legend>` (or `role="radiogroup"` + `aria-labelledby`).
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 2 `surface.canvas`, `border.default`, `border.focus`, `border.danger`, `action.primary.bg`, `action.primary.fg`, `action.disabled.bg`, `action.disabled.border`, `elevation.focus`, `interaction.fast`.
- **Key Keyboard & Accessibility Contract**: Entire radio group occupies a **single tab stop** (focus lands on the checked radio, or the first radio if none is checked). `ArrowDown`/`ArrowRight` moves focus and selects the next option (wrapping); `ArrowUp`/`ArrowLeft` moves focus and selects the previous option; `Space` selects an unchecked focused radio.
- **Primary Failure Mode**: Omitting a shared `name` attribute (breaking arrow-key navigation and mutual exclusivity), rendering standalone radios without a group `<legend>`, or using a Radio for a single binary toggle where the user cannot uncheck their choice.

### 7. `Toggle` / `Switch`
- **Anatomy / Slots**: `root` (flex container), `track` (`<button role="switch">` or `<input type="checkbox" role="switch">`), `thumb` (sliding circular knob), optional `stateIcon` (check/cross inside track for non-color redundancy), `label`.
- **Base Semantic HTML / ARIA Role**: Native `<button type="button" role="switch" aria-checked="true|false">` (preferred for immediate-effect settings) or `<input type="checkbox" role="switch">`. Must have an accessible label via `aria-labelledby` or `<label>`.
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 2 `surface.sunken` (off track), `action.primary.bg` (on track), `surface.canvas` (thumb), `border.default` (off track contrast `>= 3:1`), `border.focus`, `action.disabled.bg`, `elevation.focus`, `interaction.fast`.
- **Key Keyboard & Accessibility Contract**: Focusable via `Tab`; toggles `aria-checked` on `Space` and `Enter` (when `<button role="switch">`). Changes take effect **immediately** without requiring a separate "Save" button (use `Checkbox` inside forms that require explicit submission). Thumb translation disables smoothly under `prefers-reduced-motion: reduce`.
- **Primary Failure Mode**: Changing the label text dynamically alongside the toggle state (for example, toggling label between "On" and "Off", creating ambiguity about whether the text shows current state or click action), or using a Toggle inside a form that requires clicking "Save" to persist.

### 8. `Badge`
- **Anatomy / Slots**: `root` (`<span>`), optional `statusDot` or `leadingIcon` (`aria-hidden="true"`), `label` (concise status or count text).
- **Base Semantic HTML / ARIA Role**: Non-interactive `<span>` (never `<button>` — interactive removable items belong to `Tag`/`Chip`). When displaying dynamic unread counts that update asynchronously, wrap in a polite live region or attach explicit `aria-label` on the parent trigger (for example, `aria-label="Notifications, 4 unread"`).
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 2 `surface.subtle`, `text.primary`, `text.secondary`, `text.success`, `text.warning`, `text.danger`, `border.subtle`, `border.success`, `border.warning`, `border.danger`, `typography.label-sm`, `layout.inset-xs`.
- **Key Keyboard & Accessibility Contract**: Non-focusable (status indicator only). Must NEVER convey status through color alone — pair semantic fill/border with explicit text ("Active", "Pending", "Failed") or an unmistakable icon + `VisuallyHidden` status text. Text contrast must meet `>= 4.5:1` across light and dark themes.
- **Primary Failure Mode**: Using a colored dot with no text or screen-reader alternative, making a `Badge` clickable instead of using a `Button` or `Tag`, or failing WCAG AA text contrast on pastel warning/success fills.

### 9. `Avatar`
- **Anatomy / Slots**: `root` (clipped circular or rounded-square container), `image` (`<img>`), `fallback` (user initials or generic silhouette icon), optional `statusIndicator` (online/busy presence badge).
- **Base Semantic HTML / ARIA Role**: `<img>` with `alt=""` when adjacent to the user's visible full name (preventing redundant screen-reader announcements), or `alt="Jane Doe"` when displayed standalone without adjacent text. Fallback initials container uses `aria-hidden="true"` when decorative or `role="img" aria-label="Jane Doe"` when standalone.
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 2 `surface.subtle`, `text.primary`, `border.subtle`, `typography.label-md`, `text.success`/`text.warning`/`text.danger` (for presence indicator rings).
- **Key Keyboard & Accessibility Contract**: Non-focusable unless wrapped inside an explicit interactive `<button>` or `<a href>` (for example, profile menu trigger). Must handle `onError` gracefully to render deterministic initials fallback without broken-image icons or layout shift (`width`/`height` attributes explicitly set).
- **Primary Failure Mode**: Repeating the user's name in `alt` directly next to visible name text ("Jane Doe, Jane Doe"), omitting `aspect-ratio: 1 / 1` and `object-fit: cover` (distorting portrait/landscape photos), or making the `Avatar` itself clickable via `onClick` on a `<div>`.

### 10. `Divider`
- **Anatomy / Slots**: `root` (`<hr>` or `<div role="separator">`), optional `label` (centered inline text such as "or continue with").
- **Base Semantic HTML / ARIA Role**: Native `<hr>` for thematic horizontal section breaks (implicit `role="separator"`). For vertical dividers inside flex toolbars or labeled dividers, use `<div role="separator" aria-orientation="vertical">` (or `aria-hidden="true"` when purely decorative between visually adjacent items).
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 2 `border.subtle` (standard divider), `border.default` (emphasized section break), `text.muted` and `typography.label-sm` (for labeled divider), `layout.gap-md`.
- **Key Keyboard & Accessibility Contract**: Non-focusable. Decorative dividers should carry `aria-hidden="true"` so screen-reader users traversing landmarks are not interrupted by redundant "separator" announcements.
- **Primary Failure Mode**: Using `<hr>` inside flex rows without overriding default `width`/`height` (collapsing to `0px`), or failing to set `aria-orientation="vertical"` on semantic vertical separators.

### 11. `Spinner` / `Progress`
- **Anatomy / Slots**:
  - `Spinner` (indeterminate): `root` (`role="status"`), `svgRing` (animated stroke arc, `aria-hidden="true"`), `srLabel` (`VisuallyHidden` text such as "Loading results").
  - `Progress` (determinate linear or circular): `root` (`<progress>` or `role="progressbar"`), `track`, `fillBar`, optional `label` and `valueText`.
- **Base Semantic HTML / ARIA Role**: Indeterminate `Spinner` uses `role="status"` + `aria-live="polite"`; determinate `Progress` uses native `<progress value={n} max={100}>` or `role="progressbar"` with `aria-valuenow`, `aria-valuemin="0"`, `aria-valuemax="100"`, and `aria-label`/`aria-labelledby` (omit `aria-valuenow` when indeterminate).
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 2 `action.primary.bg` (active arc/bar), `surface.sunken` (track), `border.subtle` (track outline `>= 3:1` contrast), `typography.label-sm`, `interaction.standard`.
- **Key Keyboard & Accessibility Contract**: Non-focusable. Under `@media (prefers-reduced-motion: reduce)`, slow the rotation cycle dramatically or transition to a gentle opacity pulse rather than frantic spinning. Never inject a live region that mounts already populated without ensuring the container exists or triggers announcement cleanly.
- **Primary Failure Mode**: Rendering an unlabelled spinning SVG with zero screen-reader notification, omitting `prefers-reduced-motion` handling (triggering vestibular discomfort), or using an indeterminate spinner for long-running uploads (> 10s) where determinate percentage progress is known.

### 12. `Link`
- **Anatomy / Slots**: `root` (`<a href>`), `label` (inline text), optional `leadingIcon`, optional `externalIcon` (`aria-hidden="true"` paired with `VisuallyHidden` "(opens in a new tab)").
- **Base Semantic HTML / ARIA Role**: Native `<a href="...">` exclusively for **navigation** (URL changes, anchor jumps, downloads). External links opening in a new tab (`target="_blank"`) MUST include `rel="noopener noreferrer"` and announce the new-context behavior to screen readers.
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 2 `text.brand`, `action.primary.bg-hover`, `border.focus`, `elevation.focus`, `typography.body-md`.
- **Key Keyboard & Accessibility Contract**: Focusable via `Tab`; activates on `Enter` (NOT `Space`, which scrolls the page per browser convention). Inline body links MUST remain distinguishable without relying on color alone — maintain `text-decoration: underline` (or `>= 3:1` luminance contrast against surrounding body text plus underline on hover/focus per WCAG 2.2 SC 1.4.1).
- **Primary Failure Mode**: Using `<a href="#">` or `<a>` without `href` to trigger in-page mutations instead of `<button>` (breaking keyboard focus and right-click "Open in new tab"), removing underlines on inline links without non-color affordance, or using non-descriptive "Click here" / "Read more" link text.

### 13. `VisuallyHidden`
- **Anatomy / Slots**: `root` (`<span>` or polymorphic inline wrapper via `asChild`).
- **Base Semantic HTML / ARIA Role**: Transparent semantic wrapper that preserves full accessibility-tree exposure while visually clipping content to a `1x1px` box (`position: absolute; width: 1px; height: 1px; padding: 0; margin: -1px; overflow: hidden; clip-path: inset(50%); white-space: nowrap; border: 0;`). Optional `focusable` mode restores visibility on `:focus` / `:focus-within` for Skip-to-Content links.
- **Required Token Bindings (Tier 2 / Tier 3)**: None at rest; when `focusable` becomes visible (skip links), binds to Tier 2 `surface.elevated`, `text.primary`, `border.focus`, `elevation.focus`, `layout.inset-md`, `shape.control`.
- **Key Keyboard & Accessibility Contract**: Readable by all screen readers (NVDA, JAWS, VoiceOver, TalkBack). Never use `display: none`, `visibility: hidden`, `opacity: 0`, or `font-size: 0` as substitutes because those either strip accessibility-tree semantics or cause layout/selection bugs.
- **Primary Failure Mode**: Applying `left: -9999px` (which triggers horizontal scrollbars in RTL layouts and erratic screen-reader focus scroll jumps on iOS VoiceOver) instead of the `1x1px` `clip-path: inset(50%)` pattern.

---

## 3. Tier 2 — Composites (13 Components)

Every Tier 2 Composite combines two or more Tier 1 Primitives with coordinated ARIA relationships, local state management, or floating-layer positioning.

### 14. `FormField`
- **Anatomy / Slots**: `root` (vertical stack), `labelRow` (`<label>` + optional `requiredIndicator` or "(Optional)" tag), `controlSlot` (injects `id`, `aria-describedby`, `aria-invalid`, `aria-required` into child `Input`/`Textarea`/`Select`), `helperText` (`<p id="...-hint">`), `errorMessage` (`<p id="...-error" role="alert">` or polite live region with error icon).
- **Base Semantic HTML / ARIA Role**: `<label htmlFor={id}>` explicitly bound to the child control's `id`. Concatenates `aria-describedby={`${errorId} ${hintId}`}` so screen readers announce the error message immediately after the label and value.
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 2 `text.primary` (label), `text.secondary` (helper), `text.danger` (error + required indicator), `typography.label-md`, `typography.body-sm`, `layout.gap-xs`, `layout.gap-sm`.
- **Key Keyboard & Accessibility Contract**: Clicking the `<label>` focuses the associated control; error messages never rely on red borders alone (include an explicit icon + plain-language remediation message); validate on `blur` or `submit` (eagerly clear errors on `change` once invalid) to avoid premature error nagging.
- **Primary Failure Mode**: Breaking `htmlFor`/`id` association when wrapping custom controls, hiding helper text when an error appears (forcing the user to remember formatting rules), or placing required asterisks without explaining them or marking `aria-hidden="true"` alongside `required`.

### 15. `SearchBar`
- **Anatomy / Slots**: `form` (`<form role="search">`), `leadingIcon` (magnifying glass, `aria-hidden="true"`), `input` (`<input type="search">`), `clearButton` (`IconButton` shown when value is non-empty), optional `shortcutHint` (`<kbd>/</kbd>`), optional `submitButton` (`Button`), optional `liveResultsCount` (`VisuallyHidden` `role="status"`).
- **Base Semantic HTML / ARIA Role**: `<search>` (HTML5 landmark) or `<form role="search">` wrapping a labeled `<input type="search">`. Clear button is a native `<button type="button" aria-label="Clear search">`.
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 3 `input.*` and `button.*` tokens; Tier 2 `surface.subtle`, `border.default`, `border.focus`, `text.muted`, `layout.gap-sm`.
- **Key Keyboard & Accessibility Contract**: `Enter` submits search; `Escape` clears query (or closes suggestions first if paired with autocomplete) and keeps focus in the input; activating the `clearButton` empties the value and **restores focus to the `<input>`**; live region announces debounced result counts ("12 results found" / "No results found").
- **Primary Failure Mode**: Letting the clear button unmount while focused (dropping keyboard focus to `<body>`), omitting an accessible `<label>` because a magnifying-glass icon is visible, or firing unthrottled live-region announcements on every keystroke.

### 16. `Select` / `Combobox`
- **Anatomy / Slots**:
  - `Select` (closed option list): `trigger` (`<button role="combobox" aria-haspopup="listbox">` or native `<select>`), `valueDisplay`, `chevronIcon`, `popover` (portal), `listbox` (`role="listbox"`), `optionGroup` (`role="group"`), `option` (`role="option"` + check indicator).
  - `Combobox` (filterable/autocomplete): `input` (`<input role="combobox" aria-autocomplete="list|both" aria-controls={listboxId} aria-activedescendant={activeOptionId}>`), `toggleButton`, `listbox`, `option`, `emptyState`.
- **Base Semantic HTML / ARIA Role**: Prefer native `<select>` when rich option rendering is unnecessary (zero bundle cost, native mobile wheel/sheet). For custom `Select`/`Combobox`, follow WAI-ARIA APG Combobox pattern strictly (`role="combobox"`, `aria-expanded`, `aria-controls`, `role="listbox"`, `role="option"`, `aria-selected`).
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 3 `input.*` (trigger/input); Tier 2 `surface.elevated`, `surface.subtle` (option hover/active), `action.primary.bg` (selected indicator), `border.default`, `border.subtle`, `elevation.modal` (floating menu), `shape.container`.
- **Key Keyboard & Accessibility Contract**: `ArrowDown`/`ArrowUp` opens list and moves active option (via `aria-activedescendant` for Combobox so input stays focused, or roving focus for Select); `Home`/`End` jump to first/last option; `Enter` selects active option and closes; `Escape` closes and restores focus to trigger/input; printable characters trigger type-ahead search in `Select`.
- **Primary Failure Mode**: Using `role="menu"` instead of `role="listbox"` for form value selection, losing keyboard focus when the listbox portals to `document.body`, or trapping scroll inside a clipped `overflow: hidden` ancestor instead of using collision-aware floating positioning.

### 17. `DropdownMenu`
- **Anatomy / Slots**: `trigger` (`Button` or `IconButton` with `aria-haspopup="menu"` and `aria-expanded`), `portal`, `menu` (`role="menu"`), `group` (`role="group"` + `aria-labelledby`), `menuItem` (`role="menuitem"`, `role="menuitemcheckbox"`, or `role="menuitemradio"`), `shortcutSlot`, `separator` (`role="separator"`), optional `subTrigger` + `subMenu`.
- **Base Semantic HTML / ARIA Role**: WAI-ARIA APG Menu Button pattern (`role="menu"` exclusively for **actions/commands**, never for site navigation or form value pickers).
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 2 `surface.elevated`, `surface.subtle` (highlighted item), `text.primary`, `text.danger` (destructive menu item), `text.muted` (shortcut hint), `border.subtle`, `elevation.modal`, `shape.container`, `layout.inset-xs`.
- **Key Keyboard & Accessibility Contract**: `Enter`/`Space`/`ArrowDown` on trigger opens menu and focuses first item (`ArrowUp` opens and focuses last item); `ArrowDown`/`ArrowUp` cycle items with roving `tabindex` (skipping disabled items unless `aria-disabled` discoverability is enabled); `Home`/`End` jump to ends; `ArrowRight`/`ArrowLeft` open/close submenus; `Enter`/`Space` activates item and closes menu; `Escape` closes menu and **restores focus to trigger**; `Tab` closes menu and advances page focus naturally.
- **Primary Failure Mode**: Using `DropdownMenu` (`role="menu"`) for primary site navigation links (which breaks screen-reader link lists and violates WAI-ARIA APG — use `Popover` disclosure with `<a>` links instead), or failing to restore focus to the trigger on `Escape`.

### 18. `Popover`
- **Anatomy / Slots**: `trigger` (`<button aria-expanded aria-controls>`), `portal`, `content` (floating non-modal surface with collision flip/shift), optional `arrow`, optional `closeButton` (`IconButton`).
- **Base Semantic HTML / ARIA Role**: Non-modal disclosure (`role="dialog"` with `aria-label`/`aria-labelledby` when containing interactive controls like filter forms; plain region when containing structured rich content). Can leverage native HTML Popover API (`popover="auto"`) with progressive enhancement.
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 2 `surface.elevated`, `border.subtle`, `text.primary`, `elevation.modal`, `shape.container`, `layout.inset-md`, `interaction.fast`.
- **Key Keyboard & Accessibility Contract**: `Enter`/`Space` on trigger toggles visibility; when open, focus moves into the popover (first focusable control or close button) without inerting the rest of the page; `Escape` or outside pointer click dismisses and restores focus to trigger; `Tab` past the last focusable item closes or continues naturally in DOM order.
- **Primary Failure Mode**: Confusing `Popover` with `Tooltip` (putting interactive links or buttons inside a hover-only tooltip where keyboard and touch users cannot reach them) or rendering popovers without viewport collision flipping (clipping content off-screen).

### 19. `Tooltip`
- **Anatomy / Slots**: `trigger` (existing interactive element — NEVER a non-focusable `<span>` or `<div>`), `portal`, `bubble` (`role="tooltip"`), optional `arrow`.
- **Base Semantic HTML / ARIA Role**: Floating `<div role="tooltip" id={tipId}>` bound to the trigger via `aria-describedby={tipId}` (or `aria-labelledby` ONLY when providing the primary name of an `IconButton`). Strictly non-interactive plain text or shortcut hint.
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 2 `surface.inverse`, `text.inverse`, `typography.label-sm`, `shape.control`, `layout.inset-xs`, `elevation.card`, `interaction.fast`.
- **Key Keyboard & Accessibility Contract**: Must satisfy **WCAG 2.2 SC 1.4.13 (Content on Hover or Focus)**: (1) **Dismissible**: `Escape` dismisses the tooltip without moving pointer or focus; (2) **Hoverable**: moving the pointer from trigger onto the tooltip bubble keeps it open; (3) **Persistent**: stays visible until hover/focus leaves or `Escape` is pressed. Open delay ~300ms (0ms warm-up for adjacent tooltips in a toolbar); appears on keyboard `:focus-visible` as well as pointer hover.
- **Primary Failure Mode**: Placing interactive buttons/links inside a tooltip (use `Popover`), attaching tooltips to disabled `<button disabled>` elements that cannot receive focus or pointer events (use `aria-disabled="true"`), or hiding critical form instructions inside a tooltip that touch users cannot hover.

### 20. `Tag` / `Chip`
- **Anatomy / Slots**: `root` (pill container), optional `leadingIcon`/`Avatar`, `label`, optional `removeButton` (`<button type="button" aria-label="Remove {label}">`).
- **Base Semantic HTML / ARIA Role**: Static categorization tag uses `<span>`; selectable filter chip uses `<button type="button" aria-pressed="true|false">`; removable tag uses a container `<span>` with a separate native `<button type="button">` for the remove action (NEVER nested buttons).
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 2 `surface.subtle`, `action.primary.bg` (selected filter state), `text.primary`, `border.default`, `border.focus`, `shape.control`, `typography.label-sm`, `layout.gap-xs`.
- **Key Keyboard & Accessibility Contract**: Selectable chip toggles on `Enter`/`Space`. Removable tag allows `Delete`/`Backspace` when focused on the remove control (or list item) and **deterministically shifts focus** to the next tag, previous tag, or parent input after removal so focus is never lost.
- **Primary Failure Mode**: Nesting a remove `<button>` inside a clickable chip `<button>` (invalid HTML that breaks screen readers and keyboard activation), or removing a tag from the DOM without relocating focus.

### 21. `Breadcrumb`
- **Anatomy / Slots**: `nav` (`<nav aria-label="Breadcrumb">`), `list` (`<ol>`), `item` (`<li>`), `link` (`<a href>`), `separator` (`<span aria-hidden="true">/</span>` or chevron SVG), `currentItem` (`<span aria-current="page">`), optional `collapsedOverflow` (`DropdownMenu` trigger for deep hierarchies on mobile).
- **Base Semantic HTML / ARIA Role**: `<nav aria-label="Breadcrumb">` containing an ordered list `<ol>` of `<li>` items; the terminal item carries `aria-current="page"`. Separators are `aria-hidden="true"` (or CSS-generated) so screen readers do not announce "slash" between every level.
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 2 `text.secondary` (ancestor links), `text.primary` (current page), `text.muted` (separators), `text.brand` (hover), `typography.body-sm`, `layout.gap-xs`, `border.focus`.
- **Key Keyboard & Accessibility Contract**: Standard `Tab` navigation across ancestor `<a>` links; current page is non-interactive text (`aria-current="page"`) unless explicitly linking to reload/reset sub-views. On narrow mobile viewports, truncate middle ancestors behind an accessible overflow button while keeping the immediate parent and current page visible.
- **Primary Failure Mode**: Rendering breadcrumb links as flat `<a>` elements separated by `/` text nodes without `<nav>`/`<ol>` (causing screen readers to read "Home slash Products slash Billing"), or omitting `aria-current="page"` on the active item.

### 22. `Toast` / `Snackbar`
- **Anatomy / Slots**: `viewport` (fixed corner region, `aria-label="Notifications"`), `root` (`role="status"` or `role="alert"`), `statusIcon` (`aria-hidden="true"`), `content` (`title` + optional `description`), optional `actionButton` (for example, "Undo"), `closeButton` (`IconButton`).
- **Base Semantic HTML / ARIA Role**: Informational/success toasts use `role="status"` (`aria-live="polite"`); urgent error toasts use `role="alert"` (`aria-live="assertive"`). The live-region container MUST remain mounted in the DOM before toast content is injected.
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 2 `surface.elevated` or `surface.inverse`, `text.primary`/`text.inverse`, `border.subtle`, `border.success`/`border.warning`/`border.danger`, `elevation.modal`, `shape.container`, `layout.inset-md`, `interaction.standard`.
- **Key Keyboard & Accessibility Contract**: MUST NOT steal keyboard focus when appearing. Provide a dedicated hotkey (such as `F8` or `Alt+T`) to jump to the toast viewport when actionable toasts ("Undo") are present. Auto-dismiss timers MUST pause on pointer hover and keyboard focus (`WCAG 2.2 SC 2.2.1 Timing Adjustable`), and toasts containing an action or critical error MUST NOT auto-dismiss in under 6–10 seconds (or remain persistent until dismissed).
- **Primary Failure Mode**: Auto-dismissing an "Undo delete" or error toast in 3 seconds before a keyboard or screen-reader user can reach it, or dynamically mounting the `aria-live` container simultaneously with the message (causing screen readers to miss the announcement).

### 23. `Alert` / `Banner`
- **Anatomy / Slots**: `root` (inline or top-of-page container), `statusIcon` (`aria-hidden="true"`), `body` (`title` + `description`), optional `actionSlot` (`Button` or `Link`), optional `dismissButton` (`IconButton`).
- **Base Semantic HTML / ARIA Role**: Static informational/warning banners present on initial render use `<section role="region" aria-labelledby={titleId}>` (avoiding unsolicited `role="alert"` noise on page load). Dynamically injected validation summaries or critical failures use `role="alert"` (or `role="status"` for non-urgent updates).
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 2 `surface.subtle`, `text.primary`, `text.success`/`text.warning`/`text.danger`, `border.subtle`, `border.success`/`border.warning`/`border.danger`, `shape.container`, `layout.inset-md`, `layout.gap-sm`.
- **Key Keyboard & Accessibility Contract**: Inline banners remain persistent in the document flow; if dismissible, activating `dismissButton` moves focus to a logical nearby landmark or heading. Severity MUST be conveyed by both semantic icon and text prefix (for example, "Warning:", "Error:"), never by background tint alone.
- **Primary Failure Mode**: Attaching `role="alert"` to static marketing or informational banners that exist on initial page load (interrupting screen-reader page announcements), or using low-contrast pastel text on pastel backgrounds.

### 24. `Accordion`
- **Anatomy / Slots**: `root`, `item` (per section), `header` (`<h3>` or configurable heading level `h2`–`h6`), `trigger` (`<button aria-expanded aria-controls>`), `chevronIcon` (`aria-hidden="true"`), `panel` (`<div role="region" aria-labelledby>`).
- **Base Semantic HTML / ARIA Role**: Each accordion trigger MUST be a native `<button type="button">` **inside** an appropriate heading element (`<h2>`–`<h6>`) matching the surrounding document outline (or native `<details>`/`<summary>` when single-level non-animated disclosure suffices). Apply `role="region"` to panels only when there are `<= 6` panels to avoid landmark proliferation.
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 2 `surface.canvas`, `surface.subtle` (header hover), `text.primary`, `text.secondary`, `border.subtle`, `border.focus`, `layout.inset-md`, `interaction.standard`.
- **Key Keyboard & Accessibility Contract**: `Tab`/`Shift+Tab` moves between triggers and interactive content inside open panels; `Enter`/`Space` toggles the focused trigger's panel; optional `ArrowDown`/`ArrowUp`/`Home`/`End` move focus between accordion headers. Collapsed panel content MUST use `hidden` (or `inert`) so keyboard users do not tab through invisible controls.
- **Primary Failure Mode**: Placing a `<div>` with `onClick` as the header instead of `<hN><button>`, animating `max-height: 0; overflow: hidden` without `hidden`/`inert` (allowing `Tab` into invisible links), or hardcoding `<h2>` regardless of page heading hierarchy.

### 25. `Tabs`
- **Anatomy / Slots**: `root`, `tabList` (`role="tablist"` with `aria-orientation="horizontal|vertical"`), `tab` (`<button role="tab" aria-selected aria-controls>`), `activeIndicator` (underline or pill highlight), `tabPanel` (`<div role="tabpanel" aria-labelledby tabindex="0">`).
- **Base Semantic HTML / ARIA Role**: WAI-ARIA APG Tabs pattern strictly for switching in-page content panels (NEVER for multi-page URL navigation — use `<nav>` with `<a>` links and `aria-current="page"` for route tabs).
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 2 `surface.canvas`, `surface.subtle`, `text.primary` (active tab), `text.secondary` (inactive tab), `text.brand` / `action.primary.bg` (active indicator), `border.subtle`, `border.focus`, `layout.inset-sm`, `interaction.fast`.
- **Key Keyboard & Accessibility Contract**: Entire `tablist` occupies a **single tab stop** (roving `tabindex="0"` on active tab, `-1` on inactive tabs). `ArrowLeft`/`ArrowRight` (horizontal) or `ArrowUp`/`ArrowDown` (vertical) move focus between tabs (wrapping); `Home`/`End` jump to first/last tab. Support automatic activation (panel updates on arrow focus for cheap local content) and manual activation (`Enter`/`Space` required when panel triggers network fetches). Pressing `Tab` from the active tab moves directly into the active `tabpanel`.
- **Primary Failure Mode**: Allowing `Tab` to stop on every individual tab button instead of implementing roving `tabindex`, using `role="tab"` for route navigation links, or hiding overflow tabs on mobile without scrollable affordance and keyboard reachability.

### 26. `Pagination`
- **Anatomy / Slots**: `nav` (`<nav aria-label="Pagination">`), `list` (`<ul>`), `prevButton` / `nextButton`, `pageItem` (`<a href>` or `<button>`), `ellipsis` (`<span aria-hidden="true">...</span>`), optional `pageSizeSelect` and `rangeSummary` ("Showing 21–40 of 240 results").
- **Base Semantic HTML / ARIA Role**: `<nav aria-label="Pagination">` containing `<ul>`/`<li>` items. Use `<a href="?page=2">` when pages are URL-addressable and `<button type="button">` for client-side table pagination. Active page carries `aria-current="page"`.
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 3 `button.*` tokens; Tier 2 `action.primary.bg` / `action.primary.fg` (current page), `surface.subtle`, `border.default`, `border.focus`, `text.primary`, `text.muted`, `layout.gap-xs`.
- **Key Keyboard & Accessibility Contract**: Every page control meets `>= 24x24px` (`>= 44x44px` on touch); Previous/Next buttons use `aria-disabled="true"` at boundary pages (`1` and `last`) rather than disappearing (preserving spatial stability); screen-reader labels announce full context (`aria-label="Page 2"` instead of bare `"2"`).
- **Primary Failure Mode**: Removing the Previous/Next buttons at boundaries (shifting button positions under the user's cursor), announcing bare numbers ("1", "2", "3") without context, or failing to move focus/scroll to the top of the updated result set after page change.

---

## 4. Tier 3 — Complex Components (9 Components)

Every Tier 3 Complex Component composes Primitives and Composites to orchestrate multi-region layouts, focus traps, portals, virtualization, or accessible data visualization.

### 27. `Header` / `Navbar`
- **Anatomy / Slots**: `root` (`<header>`), `skipLink` (`VisuallyHidden` focusable skip-to-main link), `brandSlot` (`<a href="/">` logo + brand name), `primaryNav` (`<nav aria-label="Primary">`), `utilitySlot` (`SearchBar`, notifications, theme switcher, `Avatar` account menu), `mobileMenuTrigger` (`IconButton` toggling a `Drawer`).
- **Base Semantic HTML / ARIA Role**: Native `<header>` banner landmark containing `<nav aria-label="Primary">` with `<ul>`/`<li>`/`<a href>` items and `aria-current="page"` on the active route. Dropdown mega-menus use `<button aria-expanded aria-controls>` disclosures, NOT `role="menu"`.
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 2 `surface.canvas` or `surface.elevated`, `border.subtle` (bottom hairline), `text.primary`, `text.secondary`, `text.brand`, `elevation.card` (when sticky scrolled), `layout.inset-md`, `layout.gap-md`.
- **Key Keyboard & Accessibility Contract**: First focusable element on the page is the Skip-to-Main-Content link (`href="#main-content"`). Sticky headers MUST set `scroll-margin-top` on anchor targets so keyboard focus is never obscured behind the fixed header (**WCAG 2.2 SC 2.4.11 Focus Not Obscured**). Mobile drawer trigger manages `aria-expanded` and restores focus on close.
- **Primary Failure Mode**: Sticky navbar obscuring focused elements during `Shift+Tab` reverse navigation (violating WCAG 2.2 SC 2.4.11), wrapping the logo in `<h1>` on interior pages (breaking heading hierarchy), or relying on hover-only dropdowns without keyboard disclosure triggers.

### 28. `Sidebar`
- **Anatomy / Slots**: `root` (`<aside>` or `<nav>`), `headerSlot` (workspace switcher + collapse toggle `IconButton`), `navSections` (grouped `<ul>` navigation lists with section labels and active `aria-current="page"` indicators), `footerSlot` (settings, account, status), `mobileDrawerWrapper` (converts to modal `Drawer` below `md`/`lg` breakpoint).
- **Base Semantic HTML / ARIA Role**: `<nav aria-label="Workspace navigation">` (or `<aside aria-label="Sidebar">` wrapping a `<nav>`). Collapsible icon-rail mode uses `<button aria-expanded="true|false" aria-controls={sidebarId}>` and pairs icon-only items with `Tooltip` + accessible names.
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 2 `surface.subtle`, `surface.elevated` (active nav item), `text.primary`, `text.secondary`, `border.subtle`, `border.focus`, `layout.inset-sm`, `layout.gap-xs`, `interaction.standard`.
- **Key Keyboard & Accessibility Contract**: Keyboard users can bypass the sidebar via skip link or landmark navigation. Collapsible sub-navigation groups use `<button aria-expanded>` disclosures (never clickable `<div>` rows). In collapsed rail mode, every icon link retains a real accessible name (`VisuallyHidden` or `aria-label`) and tooltip on hover/focus.
- **Primary Failure Mode**: Hiding sidebar labels with `display: none` in collapsed rail mode without preserving accessible names, rendering dual desktop + mobile DOM trees without `hidden`/`inert` on the inactive tree (creating duplicate tab stops and duplicate landmark IDs), or causing horizontal page overflow on narrow viewports.

### 29. `DataTable`
- **Anatomy / Slots**: `toolbar` (`SearchBar`, filter `Popover`/`Tag` chips, column visibility menu, bulk-action bar), `scrollContainer` (`tabindex="0"` when horizontally scrollable with `aria-label`), `table` (`<table>` or `role="grid"`), `headerRow` (`<thead>`, sortable `<th aria-sort="ascending|descending|none">` containing `<button>`), `body` (`<tbody>`, virtualized row window for > 100 rows), `selectionColumn` (`Checkbox` select-all + per-row), `stickyColumns` (pinned leading ID / trailing actions), `emptyOrLoadingOverlay`, `footer` (`Pagination` + row-count summary).
- **Base Semantic HTML / ARIA Role**: Prefer semantic `<table>`, `<caption>` (or `aria-labelledby`), `<thead>`, `<tbody>`, `<th scope="col|row">`, `<td>` for read-heavy tables with sorting, filtering, and row selection. Upgrade to `role="grid"` ONLY when cells themselves are inline-editable (spreadsheet interaction). Virtualized tables MUST declare `aria-rowcount={totalRows}` on the table and `aria-rowindex={1-basedIndex}` on each rendered `<tr>` so screen readers know the true dataset size.
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 2 `surface.canvas`, `surface.subtle` (header / zebra / hover row), `surface.elevated` (sticky column shadow), `text.primary`, `text.secondary`, `border.subtle`, `border.default`, `border.focus`, `action.primary.bg` (selected row highlight), `typography.label-sm` (headers), `typography.body-sm` (`font-variant-numeric: tabular-nums` for numeric columns).
- **Key Keyboard & Accessibility Contract**: Sortable column headers wrap the label in a `<button>` and update `aria-sort` plus a polite `role="status"` live announcement ("Sorted by Amount, descending"). Sticky columns maintain opaque surfaces and subtle edge shadows so scrolling text never bleeds through. In `role="grid"` mode, support 2D roving arrow navigation (`ArrowUp`/`Down`/`Left`/`Right`, `Home`/`End`, `Ctrl+Home`/`Ctrl+End`, `PageUp`/`PageDown`).
- **Primary Failure Mode**: Building tables out of nested `<div>` flexboxes (destroying screen-reader column/row header announcements), forgetting `aria-rowcount`/`aria-rowindex` under virtualization, making entire `<tr>` rows clickable via `onClick` alongside row checkboxes/action buttons (nested interactive trap), or omitting `tabular-nums` on numerical columns.

### 30. `Modal` / `Dialog`
- **Anatomy / Slots**: `portal`, `backdrop` (scrim overlay), `panel` (`<dialog>` or `<div role="dialog" aria-modal="true">`), `header` (`title` referenced by `aria-labelledby` + `closeButton` `IconButton`), `body` (scrollable content region + optional `description` referenced by `aria-describedby`), `footer` (right-aligned action bar: secondary Cancel + primary/destructive Confirm `Button`).
- **Base Semantic HTML / ARIA Role**: Native `<dialog>` opened via `.showModal()` (which provides browser-native top-layer rendering, `::backdrop`, `Escape` dismissal, and background inerting) OR WAI-ARIA `role="dialog" aria-modal="true"` (`role="alertdialog"` for urgent destructive confirmations requiring explicit decision). Always pair with `aria-labelledby` and optional `aria-describedby`.
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 3 `dialog.bg-surface`, `dialog.bg-backdrop`, `dialog.border-default`, `dialog.radius`, `dialog.padding`, `dialog.gap`, `dialog.shadow`, `dialog.title-typography`, `dialog.body-typography`, `dialog.transition`; Tier 2 `border.focus`.
- **Key Keyboard & Accessibility Contract**: On open: (1) lock background scroll cleanly without layout shift; (2) mark background siblings `inert` (or native `.showModal()` top layer); (3) trap `Tab`/`Shift+Tab` cyclically inside the dialog; (4) move initial focus to the first interactive input, or to the safe Cancel button on destructive `alertdialog`, or to the dialog container (`tabindex="-1"`). On `Escape` (disabled only when explicit unsaved-changes guard intercepts) or close: unmount and **restore focus to the exact trigger element** that opened the dialog.
- **Primary Failure Mode**: Opening `<dialog open>` declaratively instead of `.showModal()` (skipping top-layer modal inerting and backdrop), failing to trap keyboard focus (letting `Tab` escape into obscured background controls), or forgetting to restore focus to the trigger when the dialog closes.

### 31. `Drawer` / `Sheet`
- **Anatomy / Slots**: `portal`, `backdrop` (scrim), `panel` (edge-anchored sliding container: `left`, `right`, `bottom`, or `top`), optional `dragHandle` (bottom sheet on mobile), `header` (`title` + `closeButton`), `scrollBody`, optional `stickyFooter`.
- **Base Semantic HTML / ARIA Role**: Identical modal semantics to `Modal`/`Dialog` (`<dialog>` `.showModal()` or `role="dialog" aria-modal="true" aria-labelledby={titleId}`) when blocking background interaction; non-modal persistent side inspector uses `<aside role="complementary" aria-labelledby={titleId}>`.
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 3 `dialog.bg-surface`, `dialog.bg-backdrop`, `dialog.border-default`, `dialog.shadow`, `dialog.padding`, `dialog.transition`; Tier 2 `shape.modal` (edge-specific radii), `border.subtle`, `border.focus`.
- **Key Keyboard & Accessibility Contract**: Modal drawers enforce full focus trap, background `inert`, `Escape` dismissal, and focus restoration to trigger. Bottom sheets supporting swipe-down gestures MUST ALSO provide an explicit visible `closeButton` and `Escape` shortcut (**WCAG 2.2 SC 2.5.1 Pointer Gestures** & **SC 2.5.7 Dragging Movements**). Under `prefers-reduced-motion: reduce`, replace edge slide animation with instant or short opacity fade.
- **Primary Failure Mode**: Offering swipe-to-dismiss on mobile bottom sheets without a single-tap close button, failing to trap focus inside mobile navigation drawers, or omitting safe-area insets (`env(safe-area-inset-bottom)`) on mobile sheets.

### 32. `Card`
- **Anatomy / Slots**: `root` (`<article>`, `<section>`, or `<div>`), optional `mediaSlot` (aspect-ratio locked image/video), `header` (eyebrow, heading `h2`–`h4`, optional badge/action menu), `body` (summary content), optional `footer` (metadata or primary/secondary CTA buttons).
- **Base Semantic HTML / ARIA Role**: `<article>` for self-contained syndicatable items (product, post, project) or `<section>` for grouped dashboard widgets. For **clickable cards**, NEVER wrap the entire card in an `<a href>` (which turns paragraphs, badges, and buttons into one giant screen-reader announcement and breaks nested interactive controls). Instead, implement the **Stretched-Link Pattern**: place `position: relative` on `Card.root`, put the primary `<a href>` on the card heading, and apply `::after { content: ""; position: absolute; inset: 0; }` on that link while elevating secondary interactive buttons inside the card to `position: relative; z-index: 1`.
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 3 `card.bg-default`, `card.bg-subtle`, `card.border-default`, `card.radius`, `card.padding`, `card.gap`, `card.shadow`; Tier 2 `border.strong` (hover elevation), `border.focus`, `interaction.fast`.
- **Key Keyboard & Accessibility Contract**: Stretched-link cards keep a concise, scannable accessible link name (only the card title), allow users to select card body text or right-click the title link, and keep secondary action buttons (`Bookmark`, `More options`) independently reachable via `Tab` without triggering the card link. Focus ring highlights the whole card outline via `:has(a:focus-visible)` or explicit ring on the stretched link.
- **Primary Failure Mode**: Nesting `<button>` inside `<a href>` or attaching `onClick` to `<div class="card">` (breaking keyboard navigation, context menus, and screen-reader semantics), or inconsistent media aspect ratios causing masonry/grid layout jitter.

### 33. `DatePicker` / `Calendar`
- **Anatomy / Slots**: `field` (`FormField` + masked/parsed `<input type="text">` accepting direct typed input in locale format), `calendarTrigger` (`IconButton` with `aria-label="Choose date"`), `popover` (or `Dialog` on narrow mobile), `calendarHeader` (`prevMonth`, `monthYearHeading` in polite live region, `nextMonth`, optional month/year `Select`), `calendarGrid` (`<table role="grid">` with weekday column headers `<th abbr="Monday">Mo</th>` and day `<button>` cells), optional `footer` ("Today" / "Clear" actions).
- **Base Semantic HTML / ARIA Role**: Combines a standard labeled text `<input>` (direct typed entry fallback) with a WAI-ARIA APG Date Picker Dialog (`role="dialog"` containing a `role="grid"` calendar). Selected date carries `aria-selected="true"` (or `aria-pressed="true"`), today carries `aria-current="date"`, and unavailable dates use `aria-disabled="true"`.
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 3 `input.*`, `button.*`, `dialog.*`; Tier 2 `surface.elevated`, `action.primary.bg` / `action.primary.fg` (selected day), `surface.subtle` (in-range band), `border.focus`, `text.muted` (outside-month days), `typography.label-sm`.
- **Key Keyboard & Accessibility Contract**: Always allow **direct keyboard typing** into the text input (critical for birthdates and far-past/future dates so users never have to click "Previous month" 300 times). Inside the calendar grid: `ArrowLeft`/`Right` (+/- 1 day), `ArrowUp`/`Down` (+/- 1 week), `Home`/`End` (start/end of week), `PageUp`/`PageDown` (+/- 1 month), `Shift+PageUp`/`Shift+PageDown` (+/- 1 year), `Enter`/`Space` selects date and closes popover restoring focus to input/trigger, `Escape` cancels and restores focus.
- **Primary Failure Mode**: Making the input `readOnly` so users cannot type a date directly, failing to announce month/year changes in a polite live region, or breaking locale date-format clarity (MM/DD/YYYY vs. DD/MM/YYYY) without an explicit format hint in `helperText`.

### 34. `CommandPalette`
- **Anatomy / Slots**: `modalShell` (centered top-third `Dialog` with backdrop scrim), `searchHeader` (magnifying glass icon + `<input role="combobox" aria-autocomplete="list" aria-expanded="true" aria-controls={listId} aria-activedescendant={activeId}>` + `Escape` hint), `resultsList` (`role="listbox"` with grouped `role="group"` headings), `commandItem` (`role="option"` with icon, label, optional category/badge, and `<kbd>` shortcut), `emptyState` (actionable fallback when zero matches), `footerBar` (keyboard legend: `↑↓ Navigate`, `↵ Select`, `Esc Close`).
- **Base Semantic HTML / ARIA Role**: Modal Combobox combining `role="dialog" aria-modal="true" aria-label="Command palette"` with a WAI-ARIA Combobox (`role="combobox"` + `role="listbox"` + `role="option"`). Filtered result counts announce via a debounced `VisuallyHidden` `role="status"` live region.
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 3 `dialog.*` and `input.*`; Tier 2 `surface.elevated`, `surface.subtle` (active option row), `text.primary`, `text.secondary`, `text.muted` (group headers and `<kbd>` hints), `border.subtle`, `border.focus`, `elevation.modal`.
- **Key Keyboard & Accessibility Contract**: Opens globally via `Cmd+K` (macOS) / `Ctrl+K` (Windows/Linux) AND via a visible clickable search/command trigger button in the `Header` (never shortcut-only, respecting **WCAG 2.2 SC 2.1.4 Character Key Shortcuts** and discoverability). Focus immediately lands in the combobox `<input>`; `ArrowDown`/`ArrowUp` move `aria-activedescendant` across filtered options while keeping cursor in the input; `Enter` executes the active command, closes the palette, and moves focus to the command's target; `Escape` closes and restores prior focus.
- **Primary Failure Mode**: Hijacking `Cmd+K` without checking if a conflicting modal is already open, providing no visible button trigger for mouse/touch users, or moving DOM focus out of the search input onto list items (preventing continuous typing while navigating results).

### 35. `Charts` / `DataViz`
- **Anatomy / Slots**: `figure` (`<figure>`), `header` (`<figcaption>` title + subtitle + time-range/unit metadata), `viewToggle` (optional switch between Chart view and Accessible Data Table view), `svgCanvas` (`<svg role="img" aria-labelledby={titleId} aria-describedby={descId}>` or interactive `role="graphics-document"`), `axesAndGridlines` (`aria-hidden="true"`), `dataMarks` (bars, points, slices with keyboard-focusable hit targets and `aria-label` encoding series + category + exact value), `legend` (interactive series toggles with pattern/shape + color), `hoverFocusTooltip` (live readout), `dataTableFallback` (accessible `<table>` — visible toggle or `VisuallyHidden` fallback).
- **Base Semantic HTML / ARIA Role**: Wrap in `<figure>` + `<figcaption>`. Static charts use `<svg role="img" aria-labelledby="..." aria-describedby="...">` plus a structured HTML `<table>` fallback. Interactive charts make data series or marks keyboard-focusable (`tabindex="0"` with roving arrow navigation between data points) and announce hovered/focused values via a polite `role="status"` region.
- **Required Token Bindings (Tier 2 / Tier 3)**: Tier 2 `surface.canvas`, `surface.elevated` (tooltip), `text.primary`, `text.secondary`, `border.subtle` (gridlines), `border.focus` (focused data mark outline); categorical/sequential palette tokens verified for `>= 3:1` non-text contrast against adjacent marks and canvas plus color-vision-deficiency (CVD) safety.
- **Key Keyboard & Accessibility Contract**: Never encode data solely through hue — combine color with distinct shapes, line dash patterns, direct data labels, or SVG hatch patterns. Keyboard users traverse series with `ArrowUp`/`ArrowDown` and data points with `ArrowLeft`/`ArrowRight`, surfacing the exact same tooltip readout that mouse users see on hover. Always provide an accessible HTML `<table>` (or CSV export + toggleable table) for screen-reader and low-vision users.
- **Primary Failure Mode**: Rendering an opaque `<canvas>` or unlabelled `<svg>` with zero screen-reader summary or data table fallback, relying on red/green hue differences alone (failing deuteranopia/protanopia CVD users), or locking value readouts strictly to mouse hover.

---

## 5. Cross-Cutting Anatomical Failure Modes & Anti-Patterns

| Failure Mode | Symptom in Production | Mandatory Remediation |
| :--- | :--- | :--- |
| **Nested Interactive Elements** | `<button>` inside `<a href>`, `<input type="checkbox">` inside clickable `<tr>`, or remove `<button>` inside clickable `Chip`. | Use the **Stretched-Link Pattern** for clickable cards, separate sibling buttons inside `Tag`/`Chip`, and keep table row actions independent of row click handlers. |
| **Div-Soup Clickables** | `<div onClick={...}>` or `<span onClick={...}>` replacing `<button>` or `<a href>`. | Always use native `<button type="button">` for actions and `<a href>` for navigation. Zero non-semantic click handlers without explicit APG widget justification. |
| **Unbounded Portal Z-Index Wars** | `z-index: 999999` hacks causing `Tooltip` to render behind `Modal` or `Select` behind `Drawer`. | Use native top-layer `<dialog>.showModal()` and Popover API where supported, backed by a bounded semantic elevation/z-index scale (`dropdown < sticky < drawer < modal < toast < tooltip`). |
| **Broken Focus Lifecycle** | Closing a `Modal`, `Drawer`, `DropdownMenu`, `CommandPalette`, or removing a `Tag` drops focus to `document.body`. | Every overlay and removable collection item MUST track its invoking trigger or adjacent sibling and deterministically restore focus on unmount. |
| **Hidden-But-Focusable DOM** | Collapsed `Accordion` panels, off-screen `Sidebar` drawers, or background content behind `Modal` remain in the `Tab` order. | Apply native `hidden` or `inert` attributes to all collapsed, off-screen, or backdrop-obscured subtrees. |
| **Upward Tier Coupling** | A Tier 1 `Button` imports a Tier 2 `Tooltip`, or a Tier 2 `FormField` imports a Tier 3 `Modal`. | Enforce strict downward DAG imports (`Tier 3 -> Tier 2 -> Tier 1 -> Tokens`) via ESLint `import/no-restricted-paths` rules. |
