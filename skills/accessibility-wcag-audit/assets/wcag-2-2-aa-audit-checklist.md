# WCAG 2.2 Level A & Level AA Scorable Audit Checklist

Use this executable release-gate scorecard to audit any **UI Component** (Gate A) or **Full Page / User Flow** (Gate B) against all **55 normative WCAG 2.2 Level A & AA Success Criteria**, WAI-ARIA 1.2 / APG keyboard contracts, and all 4 major screen readers.

---

## Audit Metadata & Scoring Rules

- **Target Surface**: `<Component Name / Route URL / User Flow>`
- **Audit Scope**: `[ ] Component-Level Gate` | `[ ] Page/Flow-Level Gate`
- **Themes / Viewports Audited**: `Light` / `Dark` / `Forced Colors` | `320px` / `768px` / `1440px`
- **Status Legend**:
  - `PASS`: Verified compliant via automated + manual check.
  - `FAIL`: Non-compliant — **blocks release** for all Level A & Level AA criteria.
  - `N/A`: Element/modality genuinely absent from target surface (must state rationale).
- **Severity Classification (for `FAIL` entries)**:
  - **Blocker (P0)**: Complete task stoppage (keyboard trap, missing label on primary CTA, inaccessible auth, focus obscured on submit).
  - **Critical (P1)**: Major WCAG A/AA failure degrading comprehension or operability (contrast `< 4.5:1`, missing live region, missing error text).
  - **Major (P2)**: Partial degradation with workaround (minor target-size spacing defect, redundant entry in optional step).

**Release Gate Formula**: `Release Approved = (Total Level A FAIL == 0) AND (Total Level AA FAIL == 0) AND (All Applicable AT Sign-Offs == PASS)`.

---

## Gate A: Component-Level Audit Gate (UI Primitives & Composite Widgets)

Run Gate A in Storybook or isolated component harnesses before publishing any UI Kit component.

| Check ID | Gate Check | WCAG / APG Mapping | Method | Status (`PASS`/`FAIL`/`N/A`) | Notes / Defect ID |
| :--- | :--- | :--- | :--- | :---: | :--- |
| **COMP-01** | Native HTML element used first (Rule 1 of ARIA); zero clickable `<div>`/`<span>` | `4.1.2`, ARIA Rule 1 | Code Review | `[ ]` | |
| **COMP-02** | Computed Accessible Name (ACCNAME) present, accurate, and matches visible text | `1.1.1`, `2.5.3`, `4.1.2`, ARIA Rule 5 | DevTools A11y Tree | `[ ]` | |
| **COMP-03** | All states (`expanded`, `selected`, `checked`, `pressed`, `invalid`, `disabled`) synchronized in DOM | `4.1.2` | DevTools + AT | `[ ]` | |
| **COMP-04** | Text contrast `>= 4.5:1` (normal) / `>= 3.0:1` (large) across Light & Dark themes | `1.4.3` | `check_color_contrast.py` | `[ ]` | |
| **COMP-05** | Non-text UI borders, icons, states & focus ring contrast `>= 3.0:1` | `1.4.11`, `2.4.7` | `check_color_contrast.py` | `[ ]` | |
| **COMP-06** | Color is never the sole indicator of state, error, or selection | `1.4.1` | Grayscale Sim | `[ ]` | |
| **COMP-07** | Interactive target `>= 24x24 CSS px` (`>= 44x44px` coarse touch) or compliant spacing | `2.5.8` (2.2) | DevTools Box | `[ ]` | |
| **COMP-08** | Exact WAI-ARIA APG keyboard bindings (`Tab`, `Enter`, `Space`, `Escape`, Arrows, `Home`/`End`, Typeahead) | `2.1.1`, `2.1.2`, APG | Keyboard-Only | `[ ]` | |
| **COMP-09** | Focus trap (modals), roving `tabindex` / `aria-activedescendant`, and deterministic focus restoration | `2.4.3`, `2.1.2` | Keyboard-Only | `[ ]` | |
| **COMP-10** | Hover/focus popups (tooltips/menus) are dismissible (`Escape`), hoverable, and persistent | `1.4.13` | Mouse + Keyboard | `[ ]` | |
| **COMP-11** | Dragging/multipoint gestures provide single-pointer click alternatives | `2.5.1`, `2.5.7` (2.2) | Single Click | `[ ]` | |
| **COMP-12** | Pointer actions fire on up-event (`click`) and can be aborted before release | `2.5.2` | Pointer Test | `[ ]` | |
| **COMP-13** | Async status/validation messages use pre-mounted live regions (`role="status"` / `role="alert"`) | `3.3.1`, `4.1.3` | Screen Reader | `[ ]` | |
| **COMP-14** | Resizes cleanly at `200%` text zoom, `1.4.12` text spacing, `prefers-reduced-motion`, and `forced-colors` | `1.4.4`, `1.4.12`, `2.2.2` | Browser Emulation | `[ ]` | |
| **COMP-15** | Zero `axe-core` (`wcag2a`, `wcag2aa`, `wcag22aa`) violations in every variant/state | Automated Gate | CI / Storybook | `[ ]` | |

---

## Gate B: Page & Flow-Level Audit Gate (All 55 Normative WCAG 2.2 A & AA Criteria)

### Principle 1 — Perceivable (20 Criteria)

| SC | Criterion Name | Level | Key Verification Check | Status | Notes / Evidence |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `1.1.1` | Non-text Content | A | Informative images/icons have accurate `alt`/name; decorative assets hidden (`alt=""`, `aria-hidden="true"`). | `[ ]` | |
| `1.2.1` | Audio-only and Video-only (Prerecorded) | A | Full transcript for prerecorded audio-only; transcript or audio track for silent video-only. | `[ ]` | |
| `1.2.2` | Captions (Prerecorded) | A | Accurate synchronized WebVTT captions with speaker IDs and non-speech cues. | `[ ]` | |
| `1.2.3` | Audio Description or Media Alternative (Prerecorded) | A | Audio description track or full descriptive transcript for prerecorded video. | `[ ]` | |
| `1.2.4` | Captions (Live) | AA | Real-time captions available for all live synchronized media broadcasts. | `[ ]` | |
| `1.2.5` | Audio Description (Prerecorded) | AA | Dedicated audio description track for prerecorded video with unspoken visual info. | `[ ]` | |
| `1.3.1` | Info and Relationships | A | Semantic headings, lists, `<label>`, `<fieldset>/<legend>`, and `<th scope>` match visual structure. | `[ ]` | |
| `1.3.2` | Meaningful Sequence | A | DOM source order matches logical reading order (no visual-only CSS reordering). | `[ ]` | |
| `1.3.3` | Sensory Characteristics | A | Instructions never rely solely on shape, color, size, location, or sound. | `[ ]` | |
| `1.3.4` | Orientation | AA | Full functionality in both portrait and landscape orientations. | `[ ]` | |
| `1.3.5` | Identify Input Purpose | AA | Personal-data inputs declare valid HTML `autocomplete` tokens (`email`, `postal-code`, `current-password`). | `[ ]` | |
| `1.4.1` | Use of Color | A | Errors, states, charts, and inline links use non-color cues alongside color. | `[ ]` | |
| `1.4.2` | Audio Control | A | No auto-playing audio > 3s without an immediate pause/stop or independent volume control. | `[ ]` | |
| `1.4.3` | Contrast (Minimum) | AA | Text contrast `>= 4.5:1` (`>= 3.0:1` large text) verified programmatically. | `[ ]` | |
| `1.4.4` | Resize Text | AA | Text scales to `200%` without clipping, overlap, or lost functionality. | `[ ]` | |
| `1.4.5` | Images of Text | AA | Real CSS-styled HTML text used instead of rasterized text graphics (excluding logotypes). | `[ ]` | |
| `1.4.10` | Reflow | AA | Zero 2D horizontal scroll at `320 CSS px` width (`1280px` at `400%` zoom). | `[ ]` | |
| `1.4.11` | Non-text Contrast | AA | UI borders, states, focus rings, and meaningful icons/charts `>= 3.0:1`. | `[ ]` | |
| `1.4.12` | Text Spacing | AA | No clipping/loss under `1.5` line-height, `2em` paragraph, `0.12em` letter, `0.16em` word spacing. | `[ ]` | |
| `1.4.13` | Content on Hover or Focus | AA | Tooltips/hovercards are dismissible (`Escape`), hoverable, and persistent. | `[ ]` | |

### Principle 2 — Operable (20 Criteria)

| SC | Criterion Name | Level | Key Verification Check | Status | Notes / Evidence |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `2.1.1` | Keyboard | A | 100% of functionality operable via keyboard alone without timing constraints. | `[ ]` | |
| `2.1.2` | No Keyboard Trap | A | Focus can always exit every component/modal/iframe via `Tab`, `Shift+Tab`, or `Escape`. | `[ ]` | |
| `2.1.4` | Character Key Shortcuts | A | Single-character shortcuts can be disabled, remapped with modifiers, or are focus-scoped. | `[ ]` | |
| `2.2.1` | Timing Adjustable | A | Session/task timers can be turned off, adjusted (`10x`), or extended (`>= 20s` warning, `10` extensions). | `[ ]` | |
| `2.2.2` | Pause, Stop, Hide | A | Moving/auto-updating content lasting `> 5s` provides a pause/stop/hide control. | `[ ]` | |
| `2.3.1` | Three Flashes or Below Threshold | A | Zero elements flash `> 3` times per second above threshold. | `[ ]` | |
| `2.4.1` | Bypass Blocks | A | Working skip link (`Skip to main content`) + semantic HTML5 landmarks present. | `[ ]` | |
| `2.4.2` | Page Titled | A | Unique, descriptive `<title>` per page and SPA route transition. | `[ ]` | |
| `2.4.3` | Focus Order | A | Sequential `Tab` order follows logical visual flow; zero positive `tabindex > 0`. | `[ ]` | |
| `2.4.4` | Link Purpose (In Context) | A | Every link's destination is clear from its text or programmatic context. | `[ ]` | |
| `2.4.5` | Multiple Ways | AA | At least two navigation methods exist (e.g., main nav + search or sitemap). | `[ ]` | |
| `2.4.6` | Headings and Labels | AA | Headings and labels clearly describe their topic or input purpose. | `[ ]` | |
| `2.4.7` | Focus Visible | AA | High-contrast `:focus-visible` indicator visible on every interactive element. | `[ ]` | |
| `2.4.11` | **Focus Not Obscured (Minimum)** *(2.2)* | AA | Focused element is never completely hidden behind sticky headers, footers, or banners (`scroll-padding`). | `[ ]` | |
| `2.5.1` | Pointer Gestures | A | Multipoint and swipe gestures have single-pointer tap/click alternatives. | `[ ]` | |
| `2.5.2` | Pointer Cancellation | A | Single-pointer actions fire on up-event (`click`) and allow abort/undo. | `[ ]` | |
| `2.5.3` | Label in Name | A | Programmatic Accessible Name contains the visible text label verbatim. | `[ ]` | |
| `2.5.4` | Motion Actuation | A | Shake/tilt actions have UI button equivalents and a settings opt-out toggle. | `[ ]` | |
| `2.5.7` | **Dragging Movements** *(2.2)* | AA | Every drag-and-drop/reorder/slider action has a single-pointer click alternative. | `[ ]` | |
| `2.5.8` | **Target Size (Minimum)** *(2.2)* | AA | Interactive targets `>= 24x24 CSS px` or meet `24px` circle spacing exception. | `[ ]` | |

### Principle 3 — Understandable (13 Criteria)

| SC | Criterion Name | Level | Key Verification Check | Status | Notes / Evidence |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `3.1.1` | Language of Page | A | Valid BCP 47 `lang` attribute present on `<html>`. | `[ ]` | |
| `3.1.2` | Language of Parts | AA | Foreign-language phrases and locale links declare accurate `lang` attributes. | `[ ]` | |
| `3.2.1` | On Focus | A | Focusing any element never triggers unexpected navigation, modal open, or submission. | `[ ]` | |
| `3.2.2` | On Input | A | Changing a form control never shifts context unless explicitly warned beforehand. | `[ ]` | |
| `3.2.3` | Consistent Navigation | AA | Repeated navigation blocks keep identical relative item order across pages. | `[ ]` | |
| `3.2.4` | Consistent Identification | AA | Identical functions use consistent labels, icons, and accessible names site-wide. | `[ ]` | |
| `3.2.6` | **Consistent Help** *(2.2)* | A | Repeated help/support/chat mechanisms appear in the same relative order across pages. | `[ ]` | |
| `3.3.1` | Error Identification | A | Detected input errors are described in text and bound via `aria-invalid` + `aria-describedby`. | `[ ]` | |
| `3.3.2` | Labels or Instructions | A | Persistent visible labels and upfront format/required instructions exist for all inputs. | `[ ]` | |
| `3.3.3` | Error Suggestion | AA | Validation errors provide specific, actionable correction syntax/suggestions. | `[ ]` | |
| `3.3.4` | Error Prevention (Legal, Financial, Data) | AA | Legal, financial, or destructive submissions are reversible, checked, or explicitly confirmed. | `[ ]` | |
| `3.3.7` | **Redundant Entry** *(2.2)* | A | Previously entered data in the same process is auto-populated or selectable (no forced re-typing). | `[ ]` | |
| `3.3.8` | **Accessible Authentication (Minimum)** *(2.2)* | AA | Passkeys/SSO or full password-manager/clipboard paste support (zero blocked paste or cognitive gates). | `[ ]` | |

### Principle 4 — Robust (2 Normative Criteria + `4.1.1` Note)

| SC | Criterion Name | Level | Key Verification Check | Status | Notes / Evidence |
| :--- | :--- | :---: | :--- | :---: | :--- |
| `4.1.1` | Parsing *(Obsolete & Removed in WCAG 2.2)* | Removed | Automatically satisfied in WCAG 2.2; verify zero duplicate IDs breaking `1.3.1` / `4.1.2`. | `N/A` | Removed in 2.2 |
| `4.1.2` | Name, Role, Value | A | Every UI control exposes accurate programmatic Name, Role, State, and Value updates. | `[ ]` | |
| `4.1.3` | Status Messages | AA | Non-focus-stealing status updates announce cleanly via pre-mounted `role="status"` / `role="alert"`. | `[ ]` | |

---

## Gate C: Cross-Platform Assistive Technology Sign-Off

| Assistive Technology | Platform / Browser Pairing | Keyboard / Gesture Flow | Landmarks, Headings & Forms | Live Regions & Modals | Sign-Off (`PASS`/`FAIL`) | Tester & Date |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| **NVDA** | Windows + Firefox / Chrome | `[ ]` | `[ ]` | `[ ]` | `[ ]` | |
| **VoiceOver** | macOS Safari + iOS Safari | `[ ]` | `[ ]` | `[ ]` | `[ ]` | |
| **JAWS** | Windows + Chrome / Edge (Browse & Forms Mode) | `[ ]` | `[ ]` | `[ ]` | `[ ]` | |
| **TalkBack** | Android + Chrome | `[ ]` | `[ ]` | `[ ]` | `[ ]` | |

---

## Final Conformance Summary

- **Automated `axe-core` Violations (`wcag2a`, `wcag2aa`, `wcag22aa`)**: `0` required — Actual: `___`
- **Level A Score**: `___ / 31` Passed | `___` Failed | `___` N/A
- **Level AA Score**: `___ / 24` Passed | `___` Failed | `___` N/A
- **WCAG 2.2 New Criteria (6/6 Verified)**: `[ ] 2.4.11` `[ ] 2.5.7` `[ ] 2.5.8` `[ ] 3.2.6` `[ ] 3.3.7` `[ ] 3.3.8`
- **Release Gate Verdict**: `[ ] APPROVED FOR PRODUCTION` | `[ ] BLOCKED — REMEDIATION REQUIRED`
