---
title: "<ComponentName>"
package: "@org/ds-react"
version: "<X.Y.Z>"
status: "stable" # alpha | beta | stable | deprecated
category: "<Actions | Inputs | Navigation | Feedback | Data Display | Overlays | Layout>"
aliases: ["<synonym-1>", "<synonym-2>"]
figma_url: "https://figma.com/file/<file-key>?node-id=<node-id>"
storybook_url: "https://storybook.ds.internal/?path=/docs/components-<component-name>"
source_url: "https://github.com/<org>/design-system/tree/main/packages/react/src/<ComponentName>"
wcag_level: "WCAG 2.2 AA"
---

# <ComponentName>

## 1. Overview, Stability & Install

> **Stability:** `stable` | **Package:** `@org/ds-react@<X.Y.Z>` | **WCAG:** `2.2 AA Verified`

`<One-sentence functional summary describing the user-facing job this component performs and when it belongs in an interface.>`

```bash
pnpm add @org/ds-react @org/ds-tokens
```

```tsx
import { ComponentName } from '@org/ds-react';
import '@org/ds-tokens/css/tokens.css';
```

- **Figma Library**: `<ComponentName> — Main Component`
- **Storybook**: `Components / <ComponentName>`
- **Source & Tests**: `packages/react/src/<ComponentName>/`

---

## 2. Visual Anatomy & Named Slot Contract

`<Embed versioned numbered anatomy SVG diagram generated from component specs>`

| Part # | Named Slot / Element | HTML Element / ARIA Role | Required | Allowed Content & Overflow Rules |
| :-: | :--- | :--- | :---: | :--- |
| 1 | `Root Container` | `<button / div>` | Yes | Enforces min-height and horizontal padding tokens; never clips focus ring. |
| 2 | `Leading Icon` | `<span aria-hidden="true">` | No | Single `16px` or `20px` DS icon; automatically mirrored in RTL when directional. |
| 3 | `Label` | `<span>` | Yes | Plain text string; single-line truncation with tooltip or max 2-line wrap. |
| 4 | `Trailing Slot` | `<span>` | No | Optional badge, counter, or chevron icon; `flex-shrink: 0`. |
| 5 | `Focus Indicator` | CSS `:focus-visible` outline | Yes | `2px solid var(--ds-color-border-focus)` with `2px` offset; preserved in Forced Colors Mode. |

---

## 3. Usage Guidelines (When to Use / When NOT to Use)

| When to Use | When NOT to Use (Use Sibling Alternative) |
| :--- | :--- |
| `<Primary user task 1 where this component is the canonical pattern.>` | `<Anti-case 1 — direct user to sibling component, e.g., Link, IconButton, or Menu.>` |
| `<Primary user task 2 with clear interaction semantics.>` | `<Anti-case 2 — explain cognitive or accessibility risk and link alternative.>` |
| `<Primary user task 3 covering composition context.>` | `<Anti-case 3 — specify domain pattern or layout alternative.>` |

---

## 4. Visual Do's & Don'ts

> Render live workspace component stories inside paired comparison cards. Never use static PNG screenshots.

| Do (`CheckCircle` + Green Border) | Don't (`XCircle` + Red Border) |
| :--- | :--- |
| **Live Example:** `<ComponentName variant="primary">Save changes</ComponentName>`<br>**Rule:** Use one primary emphasis action per viewport region to preserve clear visual hierarchy. | **Live Example:** `<Two side-by-side primary actions>`<br>**Rule:** Never place competing primary actions side by side; demote secondary actions to `variant="secondary"` or `variant="ghost"`. |
| **Live Example:** `<ComponentName variant="danger">Delete project</ComponentName>`<br>**Rule:** Pair destructive actions with specific `Verb + Object` labels so users understand the exact impact. | **Live Example:** `<ComponentName variant="danger">Confirm</ComponentName>`<br>**Rule:** Never use ambiguous single-word labels (`OK`, `Yes`, `Confirm`) on irreversible destructive actions. |

---

## 5. Interactive States & Variants Matrix

> **Live Embed:** Storybook CSF3 Matrix Story (`<Story of={ComponentNameStories.AllStatesMatrix} />`) with inline **Light / Dark / High-Contrast (`forced-colors`)** mode toggle.

| Variant / State | `default` | `hover` | `focus-visible` | `active` | `disabled` | `loading` | `selected` | `invalid` | `read-only` | `skeleton` |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `primary` | Verified | Verified | Verified | Verified | Verified | Verified | N/A | N/A | N/A | Verified |
| `secondary` | Verified | Verified | Verified | Verified | Verified | Verified | Verified | N/A | N/A | Verified |
| `danger` | Verified | Verified | Verified | Verified | Verified | Verified | N/A | Verified | N/A | Verified |

---

## 6. Accessibility & Keyboard Interaction

### 6.1 WCAG 2.2 AA Verification Summary
- **Contrast**: Text `>= 4.5:1` (WCAG 1.4.3); non-text boundaries and focus ring `>= 3.0:1` (WCAG 1.4.11) across Light and Dark modes.
- **Target Size**: Minimum `24x24px` pointer target (`44x44px` on coarse touch pointers) satisfying WCAG 2.5.8.
- **Motion**: Transitions respect `@media (prefers-reduced-motion: reduce)` with instant state swaps.

### 6.2 WAI-ARIA Roles, States & Properties

| Attribute | Applied To | Value / Trigger Condition | Managed By |
| :--- | :--- | :--- | :---: |
| `role` | Root | Native semantic HTML (`<button>`, `<input>`); explicit ARIA role only when required by APG. | Component |
| `aria-busy` | Root | `"true"` while `loading={true}`; prevents double submission while keeping focus intact. | Component |
| `aria-label` | Root | Required string when rendering icon-only variant with no visible label text. | Consumer |

### 6.3 Keyboard Interaction Map

| Key | Behavior |
| :--- | :--- |
| `Tab` | Moves focus to the component (skipped when native `disabled`; focusable when `loading`). |
| `Shift + Tab` | Moves focus to the previous focusable element in DOM order. |
| `Enter` / `Space` | Activates the primary action or toggles selection state. |
| `Escape` | Closes associated popover/overlay and returns focus to trigger (when applicable). |

### 6.4 Screen-Reader Announcement Specification
- **Resting Focus (VoiceOver / NVDA)**: `"Save changes, button"`
- **Loading State**: `"Save changes, busy, button"` + polite live-region announcement `"Saving changes"`
- **Disabled State**: `"Save changes, dimmed, button"` (VoiceOver) / `"Save changes, button, unavailable"` (NVDA)

---

## 7. Design Tokens Binding Table (Auto-Generated from W3C DTCG)

> **Source:** Generated at build time from `component.tokens.json` -> `semantic.tokens.json` -> `primitives.tokens.json`. Do not edit manually.

| Tier 3 Component Token | Tier 2 Semantic Alias | Light Resolved Value | Dark Resolved Value | CSS Property |
| :--- | :--- | :--- | :--- | :--- |
| `--ds-<name>-bg-default` | `{color.action.primary.default}` | `oklch(0.55 0.22 260)` | `oklch(0.68 0.19 260)` | `background-color` |
| `--ds-<name>-text-default` | `{color.text.on-accent}` | `oklch(0.98 0.01 260)` | `oklch(0.14 0.02 260)` | `color` |
| `--ds-<name>-radius` | `{shape.radius.md}` | `0.5rem` (`8px`) | `0.5rem` (`8px`) | `border-radius` |
| `--ds-<name>-border-focus` | `{color.border.focus}` | `oklch(0.50 0.24 260)` | `oklch(0.75 0.20 260)` | `outline-color` |

---

## 8. Live Interactive Playground & TypeScript Props API

> **Live Embed:** Interactive JSX playground with theme/density switcher and StackBlitz export.
> **API Table Source:** Auto-extracted via `react-docgen-typescript`. Forwards `ref` to `<HTMLButtonElement>` and inherits `React.ComponentPropsWithoutRef<'button'>`.

| Prop | Type | Required | Default | Description |
| :--- | :--- | :---: | :--- | :--- |
| `variant` | `'primary' \| 'secondary' \| 'ghost' \| 'danger'` | No | `'primary'` | Visual emphasis tier mapped to semantic action tokens. |
| `size` | `'sm' \| 'md' \| 'lg'` | No | `'md'` | Component height, padding, and typography scale. |
| `loading` | `boolean` | No | `false` | Renders layout-stable spinner, blocks click handlers, and sets `aria-busy="true"`. |
| `disabled` | `boolean` | No | `false` | Disables user interaction and applies disabled token contrast rules. |
| `leadingIcon` | `ReactNode` | No | `undefined` | Decorative leading icon (`aria-hidden="true"` applied automatically). |

---

## 9. Content & UX Writing Microcopy Guidelines

- **Grammatical Pattern**: Start labels with a strong imperative verb (`Verb + Noun`: `"Export report"`, `"Create workspace"`).
- **Capitalization & Punctuation**: Sentence case only; omit trailing periods.
- **Character Budget**: Target `1–3` words (`<= 20` characters) for labels; maximum `120` characters for associated helper or error messages.
- **Internationalization (i18n)**: Container MUST tolerate `+35%` horizontal text expansion (German, French, Portuguese) without overlapping icons or breaking grid alignment.

---

## 10. Related Components, Migration Notes & Component Changelog

### Related Components
- **`Link`**: Use for route navigation and external URLs instead of `<ComponentName>`.
- **`IconButton`**: Use for compact toolbar actions where an icon with tooltip and `aria-label` is required.

### Migration Notes
- Upgrading from `v3.x` to `v4.0.0`: Run `npx @org/ds-codemod <component-name>-v4 ./src` to rename deprecated props automatically.

### Component-Scoped Changelog (Auto-Filtered)
- **`v4.0.0` (`<YYYY-MM-DD>`) — `MAJOR`**: Removed deprecated `intent` prop in favor of `variant`.
- **`v3.4.0` (`<YYYY-MM-DD>`) — `MINOR`**: Added `loading` prop with layout-stable spinner and `aria-busy` handling.
- **`v3.3.2` (`<YYYY-MM-DD>`) — `PATCH` / `Accessibility`**: Fixed focus ring visibility in Windows Forced Colors Mode (`forced-colors: active`).
