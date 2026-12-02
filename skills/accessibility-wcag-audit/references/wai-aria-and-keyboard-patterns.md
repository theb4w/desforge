# WAI-ARIA 1.2, Focus Management & Keyboard Engineering Manual

This manual defines the normative engineering standards for **WAI-ARIA 1.2**, **W3C ACCNAME (Accessible Name and Description Computation)**, **Focus Management**, **Live Regions**, **all 16 WAI-ARIA APG Widget Keyboard Interaction Patterns**, and **Cross-Platform Screen Reader Verification** (NVDA, VoiceOver, JAWS, TalkBack).

---

## 1. The 5 Rules of ARIA (W3C Using ARIA)

ARIA modifies ONLY the browser's Accessibility Tree — it NEVER adds keyboard listeners, focusability, or visual styling automatically. Every engineer MUST obey all five rules strictly:

### Rule 1: If you can use a native HTML element or attribute with the semantics and behavior you require already built in, do so instead of repurposing an element and adding an ARIA role, state, or property.
- **Violation**: `<div role="button" tabindex="0" onclick="submit()" onkeydown="handleKey(event)">Save</div>`
- **Native Replacement**: `<button type="button" onclick="submit()">Save</button>` (free `Tab` focus, `Enter` + `Space` activation, `disabled` handling, form participation, Forced Colors styling).

### Rule 2: Do not change native semantics unless you really have to.
- **Violation**: `<h2 role="tab">Billing</h2>` (destroys heading semantics inside the accessibility tree, breaking heading navigation).
- **Correct Pattern**: `<div role="tab" tabindex="0" aria-selected="true"><h2>Billing</h2></div>` or `<button role="tab" aria-selected="true">Billing</button>` (preserve heading semantics inside or around the widget).

### Rule 3: All interactive ARIA controls must be usable with the keyboard.
- **Violation**: `<span role="checkbox" aria-checked="false" onclick="toggle()">Accept</span>` (unreachable via `Tab`, cannot toggle with `Space`).
- **Correct Pattern**: Native `<input type="checkbox">` or a custom widget with `tabindex="0"` and explicit `Space` key toggle handler.

### Rule 4: Do not use `role="presentation"` or `aria-hidden="true"` on a focusable element.
- **Violation**: `<button aria-hidden="true">Close</button>` or `<a href="/home" role="presentation">Home</a>` (creates a "ghost" focus stop: keyboard users tab onto an element that screen readers refuse to announce).
- **Correct Pattern**: Remove from tab order AND hide from AT simultaneously using the HTML `inert` attribute on containers, `hidden` / `display: none`, or `tabindex="-1"` + `aria-hidden="true"` on strictly decorative non-interactive elements.

### Rule 5: All interactive elements must have an accessible name.
- **Violation**: `<button><svg><path d="..."/></svg></button>` (screen reader announces only `"button"` with zero purpose).
- **Correct Pattern**: `<button type="button" aria-label="Delete project"><svg aria-hidden="true">...</svg></button>` or visually hidden `<span class="sr-only">Delete project</span>`.

---

## 2. WAI-ARIA 1.2 Roles, States, Properties & ACCNAME Precedence

### 2.1 Complete ARIA Roles Taxonomy

| Role Category | Canonical Roles | Native HTML Equivalent (Prefer First) | Engineering Purpose |
| :--- | :--- | :--- | :--- |
| **Landmark** | `banner`, `navigation`, `main`, `complementary`, `contentinfo`, `search`, `region`, `form` | `<header>`, `<nav>`, `<main>`, `<aside>`, `<footer>`, `<search>`, `<section aria-label>`, `<form aria-label>` | High-level page skeleton enabling instant screen-reader landmark jumps (`D` in NVDA/JAWS, Rotor in VoiceOver). Label repeated landmarks (`<nav aria-label="Primary">`, `<nav aria-label="Breadcrumb">`). |
| **Document Structure** | `heading`, `list`, `listitem`, `table`, `row`, `columnheader`, `rowheader`, `cell`, `separator`, `img`, `figure`, `note`, `presentation` / `none` | `<h1>`–`<h6>`, `<ul>`/`<ol>`, `<li>`, `<table>`, `<tr>`, `<th>`, `<td>`, `<hr>`, `<img>`, `<figure>` | Structural semantics for non-interactive content. Use `role="none"` to strip layout-table semantics without stripping children's text. |
| **Widget** | `button`, `link`, `checkbox`, `radio`, `radiogroup`, `switch`, `tab`, `tablist`, `tabpanel`, `combobox`, `listbox`, `option`, `menu`, `menubar`, `menuitem`, `menuitemcheckbox`, `menuitemradio`, `slider`, `spinbutton`, `progressbar`, `tree`, `treeitem`, `grid`, `gridcell`, `tooltip` | `<button>`, `<a href>`, `<input type="checkbox/radio/range/number">`, `<select>`, `<progress>` | Interactive controls with strict WAI-ARIA APG keyboard and state contracts. |
| **Live Region** | `status`, `alert`, `log`, `marquee`, `timer` | `<output>` (maps to `status`) | Announces asynchronous DOM mutations to assistive technology without moving keyboard focus. |
| **Window** | `dialog`, `alertdialog` | `<dialog>` (opened via `.showModal()`) | Modal or non-modal sub-windows requiring accessible names (`aria-labelledby`), focus containment, and `Escape` dismissal. |

### 2.2 Core ARIA States & Properties Reference

| Attribute | Values | Normative Contract & Usage |
| :--- | :--- | :--- |
| `aria-label` | String | Supplies an invisible accessible name when no visible text exists (icon buttons, landmark differentiation). Overrides inner text — obey WCAG `2.5.3 Label in Name`. |
| `aria-labelledby` | Space-separated ID list | References one or more visible DOM elements whose text computes the accessible name (highest ACCNAME priority; works even if referenced element is `display: none`). |
| `aria-describedby` | Space-separated ID list | Appends supplementary description (helper text, error messages, password requirements) announced after role/state. |
| `aria-expanded` | `"true"` \| `"false"` | Placed on the **trigger button** (not the panel) of disclosures, accordions, comboboxes, and menu buttons. |
| `aria-controls` | Space-separated ID list | Links a trigger (tab, accordion button, combobox) to the ID of the panel/listbox it controls. |
| `aria-haspopup` | `"menu"` \| `"listbox"` \| `"tree"` \| `"grid"` \| `"dialog"` \| `"true"` | Announces that activating the button opens a specific popup widget type (do NOT use on simple disclosures or links). |
| `aria-current` | `"page"` \| `"step"` \| `"location"` \| `"date"` \| `"time"` \| `"true"` | Marks the active item within a navigation list, multi-step wizard, or calendar (`aria-current="page"` on active nav link). |
| `aria-selected` | `"true"` \| `"false"` | Marks selected state ONLY on `tab`, `option`, `gridcell`, `row`, or `treeitem` (NEVER on regular links or buttons). |
| `aria-checked` | `"true"` \| `"false"` \| `"mixed"` | State for `checkbox`, `radio`, `switch`, `menuitemcheckbox`, `menuitemradio`. `"mixed"` supports tri-state checkboxes. |
| `aria-pressed` | `"true"` \| `"false"` \| `"mixed"` | Turns a `<button>` into a toggle button (Mute, Bold, Pin). Do not combine `aria-pressed` with dynamic label text changes simultaneously. |
| `aria-invalid` | `"true"` \| `"false"` \| `"grammar"` \| `"spelling"` | Set to `"true"` ONLY after validation fails; pair with `aria-describedby` pointing to the visible error message. |
| `aria-busy` | `"true"` \| `"false"` | Set on a live region or container while asynchronous content is mid-mutation so AT waits until `"false"` before announcing. |
| `aria-modal` | `"true"` \| `"false"` | Informs AT that content outside a `dialog`/`alertdialog` is inert. Pair with `<dialog>.showModal()` or `inert` on background siblings. |
| `aria-activedescendant` | Element ID | Indicates the currently active child option inside a focused composite container (Combobox, Listbox, Grid) without moving DOM focus. |
| `aria-hidden` | `"true"` \| `"false"` | Removes purely decorative subtrees (icons, background illustrations) from the Accessibility Tree. NEVER place on focusable elements. |
| `inert` (HTML) | Boolean attribute | Native HTML attribute that simultaneously disables pointer events, removes all descendants from tab order, and hides them from the Accessibility Tree (ideal for background content behind custom modals/drawers). |

### 2.3 W3C ACCNAME (Accessible Name Computation) Precedence Order

Browsers compute an element's Accessible Name strictly in this descending priority order (first match wins):
1. **`aria-labelledby`** (overrides everything below, including `aria-label` and `<label>`).
2. **`aria-label`** (overrides native `<label>`, inner text, and `alt`).
3. **Native Host Language Labeling**: `<label for="id">` / wrapping `<label>`, `alt` on `<img>`, `<legend>` inside `<fieldset>`, `<caption>` inside `<table>`, `<title>` inside `<svg>`.
4. **Element Text Content** (inner visible text of `<button>`, `<a>`, `<h1-h6>`, `role="tab"`, including `::before`/`::after` CSS content).
5. **Fallback Attributes**: `placeholder` (inputs only — unreliable, never rely on as primary label) and `title` (last-resort fallback; usually maps to Accessible Description if a name already exists).

---

## 3. Focus Management Architecture (5 Production Blueprints)

### Pattern 1: Roving Tabindex (Composite Widgets: Tabs, Toolbars, Radio Groups, Menus)
Only **one** child holds `tabindex="0"` (the active/last-focused item); all sibling items hold `tabindex="-1"`. `Tab` enters and exits the entire widget in a single stop; arrow keys move DOM focus between siblings.

```ts
export function moveRovingFocus(items: HTMLElement[], nextIndex: number): void {
  const bounded = (nextIndex + items.length) % items.length;
  items.forEach((el, idx) => {
    el.setAttribute("tabindex", idx === bounded ? "0" : "-1");
  });
  items[bounded]?.focus();
}
```

### Pattern 2: `aria-activedescendant` Virtual Focus (Combobox, Autocomplete, Large Grids)
DOM focus stays on the `<input role="combobox">` (allowing uninterrupted typing) while `ArrowDown`/`ArrowUp` updates `aria-activedescendant="option-id"` on the input and scrolls the active option into view (`scrollIntoView({ block: "nearest" })`).

```tsx
<input
  role="combobox"
  aria-expanded={isOpen}
  aria-controls="country-listbox"
  aria-activedescendant={activeOptionId ?? undefined}
  aria-autocomplete="list"
  onKeyDown={handleComboboxKeyDown}
/>
<ul id="country-listbox" role="listbox" hidden={!isOpen}>
  {options.map((opt) => (
    <li
      key={opt.id}
      id={opt.id}
      role="option"
      aria-selected={opt.id === activeOptionId}
    >
      {opt.label}
    </li>
  ))}
</ul>
```

### Pattern 3: Modal Focus Trap (`<dialog>.showModal()` + `inert` Fallback)
Always prefer native `<dialog>` opened with `.showModal()` — browsers automatically promote it to the top layer, apply `inert` to background content, trap `Tab`/`Shift+Tab`, and handle `Escape`. For custom React portals, set `inert` on the root app container (`#root`) and trap `Tab`/`Shift+Tab` between the first and last focusable descendants:

```ts
const FOCUSABLE =
  'a[href], button:not([disabled]), input:not([disabled]), select:not([disabled]), textarea:not([disabled]), [tabindex]:not([tabindex="-1"])';

export function trapFocusKeyDown(e: KeyboardEvent, container: HTMLElement): void {
  if (e.key !== "Tab") return;
  const nodes = Array.from(container.querySelectorAll<HTMLElement>(FOCUSABLE)).filter(
    (el) => el.offsetParent !== null
  );
  if (nodes.length === 0) {
    e.preventDefault();
    container.focus();
    return;
  }
  const first = nodes[0];
  const last = nodes[nodes.length - 1];
  if (e.shiftKey && document.activeElement === first) {
    e.preventDefault();
    last.focus();
  } else if (!e.shiftKey && document.activeElement === last) {
    e.preventDefault();
    first.focus();
  }
}
```

### Pattern 4: Deterministic Focus Restoration (Close, Delete & Route Transitions)
- **Modal / Drawer / Popover Close**: Store `const triggerRef = document.activeElement as HTMLElement | null` before opening; call `triggerRef?.focus()` synchronously upon closing.
- **Item Deletion from List/Table**: Never let focus drop to `document.body`. Move focus deterministically to: (1) the next sibling item's primary control, or (2) the previous sibling if the deleted item was last, or (3) the empty-state heading (`tabindex="-1"`) or "Add item" button when the list becomes empty.
- **SPA Route Change**: Update `document.title`, announce the new route via a polite live region, and move focus to the page's `<h1>` or `<main tabindex="-1">`.

### Pattern 5: Skip Links, `:focus-visible` & Windows Forced Colors
```css
.skip-link {
  position: absolute;
  inset-inline-start: 16px;
  inset-block-start: -999px;
  z-index: 10000;
  padding: 12px 16px;
  background: var(--color-surface-inverse);
  color: var(--color-text-inverse);
  font-weight: 600;
}
.skip-link:focus-visible {
  inset-block-start: 16px;
}

:focus-visible {
  outline: 2px solid var(--color-focus-ring);
  outline-offset: 2px;
}

@media (forced-colors: active) {
  :focus-visible {
    outline: 2px solid Highlight;
    outline-offset: 2px;
  }
  button, input, select {
    border: 1px solid ButtonText;
  }
}
```

---

## 4. ARIA Live Regions Architecture

Live regions announce asynchronous DOM changes without stealing focus (`4.1.3 Status Messages`).

| Attribute / Role | Politeness | Behavior & Approved Use Cases |
| :--- | :--- | :--- |
| `role="status"` (implicit `aria-live="polite"`, `aria-atomic="true"`) | Polite | Waits for the screen reader to finish its current utterance before speaking. Use for search result counts, filter updates, "Draft saved", cart additions, and progress updates. |
| `role="alert"` (implicit `aria-live="assertive"`, `aria-atomic="true"`) | Assertive | Interrupts current speech immediately. Reserve strictly for urgent, time-sensitive warnings: session expiry, network offline, critical form submission failure. |
| `role="log"` (implicit `aria-live="polite"`, `aria-relevant="additions"`) | Polite | Announces newly appended entries in sequential order. Use for chat threads, build consoles, and activity feeds. |
| `aria-atomic="true"` vs `"false"` | Modifier | `"true"` re-reads the entire region on change (best for short status banners); `"false"` reads only the mutated child node (best for logs). |
| `aria-relevant` | Modifier | Defaults to `"additions text"`. Avoid `"removals"` unless removal itself is critical. |

**Critical Pre-Mounting Engineering Rule**: Screen readers register live regions only when the container ALREADY exists in the DOM before text is injected. NEVER conditionally mount `<div role="status">{message}</div>` at the exact same render tick as `message` appears. Instead, mount an empty `<div role="status" aria-live="polite" aria-atomic="true" className="sr-only">{statusText}</div>` at app bootstrap, clear and inject text on updates (debouncing rapid filter/typeahead updates by `300–500ms` to prevent toast/announcement spam).

---

## 5. Complete WAI-ARIA APG Keyboard Interaction Matrix (All 16 Widgets)

| # | APG Widget | Required Roles / Semantics | Exact Keyboard Interaction Contract |
| :-: | :--- | :--- | :--- |
| 1 | **Button** | `<button>` (or `role="button"`, `aria-pressed` for toggle) | `Tab` / `Shift+Tab`: focus; `Enter` & `Space`: activate action or toggle pressed state. |
| 2 | **Link** | `<a href="...">` (or `role="link"`) | `Tab` / `Shift+Tab`: focus; `Enter`: follow navigation target (`Space` scrolls page, does NOT activate links). |
| 3 | **Checkbox** | `<input type="checkbox">` (or `role="checkbox"`, `aria-checked="true\|false\|mixed"`) | `Tab` / `Shift+Tab`: focus; `Space`: toggle checked state (`Enter` submits enclosing form, does not toggle). |
| 4 | **Radio Group** | `<fieldset>` + `<input type="radio">` (or `role="radiogroup"` + `role="radio"`, `aria-checked`) | `Tab`: enters group on checked radio (or first if none checked), next `Tab` leaves group; `ArrowDown`/`ArrowRight`: move & select next (wraps); `ArrowUp`/`ArrowLeft`: move & select previous (wraps); `Space`: select focused unchecked radio. |
| 5 | **Switch** | `<button role="switch" aria-checked="true\|false">` | `Tab` / `Shift+Tab`: focus; `Space` & `Enter`: toggle on/off state immediately. |
| 6 | **Tabs** (Automatic & Manual Activation) | `role="tablist"`, `role="tab"` (`aria-selected`, `aria-controls`), `role="tabpanel"` (`aria-labelledby`) | `Tab`: enters active tab, next `Tab` moves into active tabpanel; `ArrowLeft`/`ArrowRight` (horizontal) or `ArrowUp`/`ArrowDown` (vertical): move focus between tabs (wraps); `Home`/`End`: first/last tab. **Automatic**: arrow keys activate panel immediately (use for instant local panels). **Manual**: arrow keys move focus only; `Enter`/`Space` activates panel (required when panel triggers async fetches). |
| 7 | **Accordion** | Heading (`<h2>`–`<h6>`) wrapping `<button aria-expanded aria-controls>` + panel `role="region"` | `Tab` / `Shift+Tab`: move between accordion headers and panel controls; `Enter` & `Space`: toggle panel expansion; Optional: `ArrowDown`/`ArrowUp` move between headers, `Home`/`End` jump to first/last header. |
| 8 | **Dialog (Modal)** | `<dialog>` via `.showModal()` (or `role="dialog" aria-modal="true" aria-labelledby`) | On open: focus moves to first focusable element (or dialog container `tabindex="-1"`). `Tab` / `Shift+Tab`: cycles strictly inside dialog; `Escape`: closes dialog and restores focus to trigger. |
| 9 | **AlertDialog** | `role="alertdialog" aria-modal="true" aria-labelledby aria-describedby` | Same focus trap as Dialog; initial focus lands on the **least destructive** action (e.g., `Cancel`) unless confirmation is benign; `Escape`: cancels/dismisses (if cancelable) and restores focus. |
| 10 | **Menu & MenuButton** | `<button aria-haspopup="menu" aria-expanded aria-controls>` + `role="menu"` + `role="menuitem"` / `menuitemcheckbox` / `menuitemradio` | On button: `Enter`/`Space`/`ArrowDown` opens menu & focuses first item; `ArrowUp` opens & focuses last item. Inside menu: `ArrowDown`/`ArrowUp` move (wrap); `ArrowRight` opens submenu; `ArrowLeft` closes submenu; `Home`/`End` first/last item; **Typeahead** (printable char jumps to matching item); `Enter`/`Space` activates item & closes menu; `Escape` closes menu & restores focus to trigger; `Tab` closes menu and moves to next page control. |
| 11 | **Combobox / Listbox** | `<input role="combobox" aria-expanded aria-controls aria-activedescendant>` + `role="listbox"` + `role="option"` (`aria-selected`) | `ArrowDown`: opens listbox / moves virtual focus to next option; `ArrowUp`: moves to previous option; `Home`/`End`: first/last option (or text cursor in editable combobox); `Enter`: selects active option & closes; `Escape`: closes listbox (second `Escape` clears input if applicable); **Typeahead** filters or jumps to matching option. |
| 12 | **Tree View** | `role="tree"`, `role="treeitem"` (`aria-expanded` on parents, `aria-selected`), `role="group"` | `ArrowDown`/`ArrowUp`: next/previous visible node; `ArrowRight`: on closed parent opens it, on open parent moves to first child; `ArrowLeft`: on open parent closes it, on child/closed node moves to parent; `Home`/`End`: first/last visible node; `Enter`/`Space`: activate/select node; `*` (asterisk): expand all sibling nodes at current level; **Typeahead**: jump to matching visible node. |
| 13 | **Data Grid / Interactive Table** | `role="grid"` (`aria-rowcount`, `aria-colcount`), `role="row"`, `role="columnheader"`, `role="gridcell"` | `Tab`: enters grid at single roving cell, next `Tab` exits grid; `ArrowRight`/`ArrowLeft`/`ArrowDown`/`ArrowUp`: move 1 cell in direction; `Home`/`End`: first/last cell in row; `Ctrl+Home`/`Ctrl+End`: first/last cell in grid; `PageDown`/`PageUp`: jump by visible page of rows; `Enter`/`F2`: enter cell edit mode; `Escape`: exit edit mode back to navigation mode. |
| 14 | **Slider** | `<input type="range">` (or `role="slider"`, `aria-valuemin`, `aria-valuemax`, `aria-valuenow`, `aria-valuetext`) | `ArrowRight`/`ArrowUp`: increment by 1 step; `ArrowLeft`/`ArrowDown`: decrement by 1 step; `PageUp`/`PageDown`: increment/decrement by large step (e.g., 10%); `Home`/`End`: jump to min/max value. |
| 15 | **Tooltip** | Trigger has `aria-describedby="tip-id"`, popup has `role="tooltip" id="tip-id"` | Triggered automatically on keyboard `focus` and pointer `hover` (never place interactive links/buttons inside a tooltip — use a Disclosure/Popover instead); `Escape`: dismisses tooltip without moving focus. |
| 16 | **Disclosure (Show/Hide)** | `<details><summary>` (or `<button aria-expanded aria-controls>` + target container) | `Tab` / `Shift+Tab`: focus trigger; `Enter` & `Space`: toggle expanded/collapsed state of controlled content. |

---

## 6. Cross-Platform Screen Reader Verification Protocol (All 4 Major ATs)

Every production release MUST be manually verified across the four primary assistive technology stacks. Do not substitute one screen reader for another — browser/AT pairings diverge significantly on ARIA live regions, `<dialog>`, and mode switching.

### 6.1 NVDA (Windows + Firefox / Chrome)
- **Essential Verification Commands**:
  - `Down Arrow` / `Up Arrow`: Browse Mode linear reading.
  - `Tab` / `Shift+Tab`: Focus Mode interactive traversal.
  - `NVDA + Space`: Manually toggle Browse Mode vs. Focus Mode.
  - `H` / `Shift+H`: Next/previous heading; `D` / `Shift+D`: Next/previous landmark; `F`: Next form control; `T`: Next table (`Ctrl+Alt+Arrows` to navigate cells).
  - `NVDA + F7`: Open Elements List (audit Links, Headings, Landmarks, Form Fields out of visual context).
  - Enable **Speech Viewer** (`NVDA Menu -> Tools -> Speech Viewer`) to capture exact verbatim announcements for audit evidence.
- **Common Divergence Bugs**: NVDA automatically switches to Focus Mode on `role="application"`, `role="grid"`, and `role="combobox"` — misapplying `role="application"` on a normal page destroys Browse Mode shortcuts (`H`, `D`, `T`).

### 6.2 VoiceOver (macOS Safari + iOS Safari)
- **macOS Essential Commands** (`VO` = `Control + Option`):
  - `VO + Right/Left Arrow`: Linear DOM reading.
  - `VO + U`: Open **Web Rotor** (verify Headings, Landmarks, Links, Form Controls, Tables).
  - `VO + Space`: Activate focused control.
  - `VO + Shift + Down Arrow` / `Up Arrow`: Enter / exit group or web area.
- **iOS Touch Gestures**:
  - `Swipe Right / Left`: Next / previous element; `Double Tap`: Activate; `Two-Finger Rotate`: Switch Rotor category; `Swipe Up / Down`: Navigate by selected Rotor category.
- **Common Divergence Bugs**: Safari strips list semantics (`role="list"`) when `list-style: none` is applied in CSS — restore with explicit `role="list"` on `<ul>`/`<ol>` when list count announcement is meaningful. Safari also requires macOS System Settings -> Keyboard -> "Keyboard navigation" enabled for `Tab` to visit links/buttons.

### 6.3 JAWS (Windows + Chrome / Edge)
- **Essential Verification Commands**:
  - `Down Arrow` / `Up Arrow`: Virtual PC Cursor (Browse Mode).
  - `Enter` on an input/widget: Enters **Forms Mode** (audible pop sound); `Numpad +` or `Escape`: Exits Forms Mode back to Virtual Cursor.
  - `H`: Next heading; `R`: Next region/landmark; `Insert + F6`: Headings List; `Insert + F7`: Links List; `Insert + F5`: Form Fields List.
  - `Insert + Down Arrow`: Say All (verify continuous reading order and `lang` switches).
- **Common Divergence Bugs**: JAWS enforces strict `aria-owns` / `aria-controls` handling and can miss live region updates if `aria-live` is mutated inside the same animation frame as element insertion (always pre-mount live region containers).

### 6.4 TalkBack (Android + Chrome)
- **Essential Touch Gestures**:
  - `Swipe Right / Left`: Next / previous focusable node.
  - `Double Tap`: Activate control.
  - `Swipe Down then Right` (or `Three-Finger Tap`): Open TalkBack Menu / Reading Controls (Headings, Controls, Links, Landmarks).
  - `Swipe Up / Down`: Step through selected Reading Control granularity.
  - `Two-Finger Scroll`: Scroll scrollable containers.
- **Common Divergence Bugs**: TalkBack groups sibling text nodes inside clickable containers differently than VoiceOver; ensure icon buttons have `aria-label` on the `<button>` itself (not inner `<svg>`) and verify `24x24px` / `44x44px` touch targets do not intercept swipe gestures.

---

## 7. High-Frequency ARIA & Keyboard Anti-Patterns

1. **The `role="application"` Trap**: Wrapping a standard web app or modal in `role="application"` disables screen reader virtual-cursor navigation (`H`, `D`, `F`, `T`), trapping blind users. Use `role="application"` ONLY for genuine canvas/desktop-like editors (spreadsheets, audio DAWs).
2. **Redundant / Contradictory ARIA**: Writing `<button role="button">` or `<a href="/" role="button">` (mixing link navigation with button semantics breaks `Space` expectations).
3. **`aria-label` on Non-Interactive `<div>` / `<span>`**: Generic elements (`div`, `span`, `p`) have no semantic role; `aria-label` on them is **prohibited** in ARIA 1.2 and ignored inconsistently across screen readers.
4. **Placeholder-as-Label**: Relying on `placeholder` fails `3.3.2` (disappears on input), `1.4.3` (default browser opacity fails `4.5:1`), and `1.3.1` (unstable ACCNAME fallback).
5. **Focus Outline Suppression**: Writing `*:focus { outline: none; }` violates `2.4.7` and `1.4.11`. Always use `:focus-visible` with a `>= 3.0:1` ring and `outline-offset: 2px`.
6. **Mounting Live Regions Dynamically**: Rendering `<div role="alert">{error}</div>` conditionally fails to announce on first render in JAWS/VoiceOver/NVDA. Always pre-mount the container and mutate its text content.
7. **Toast Auto-Dismiss Without Pause**: Auto-dismissing error toasts after `3 seconds` violates `2.2.1` and `2.2.2`, preventing screen reader and cognitive-disability users from reading the message.
