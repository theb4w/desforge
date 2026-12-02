---
name: accessibility-wcag-audit
description: Layers 1, 5 & 7 Integral Accessibility specialist for desforge. Enforces WCAG 2.2 Level A & Level AA (all 55 normative Success Criteria including all 6 new 2.2 criteria: 2.4.11 Focus Not Obscured, 2.5.7 Dragging Movements, 2.5.8 Target Size Minimum, 3.2.6 Consistent Help, 3.3.7 Redundant Entry, 3.3.8 Accessible Authentication) as a hard release gate. Engineers WAI-ARIA 1.2 roles, states, properties, ACCNAME computation, the 5 Rules of ARIA, roving tabindex, aria-activedescendant, modal focus traps, deterministic focus restoration, live regions, all 16 APG keyboard interaction patterns, and cross-platform screen reader verification (NVDA, VoiceOver, JAWS, TalkBack). Invoke when auditing UI/UX accessibility, specifying keyboard/ARIA contracts, reviewing color contrast or focus management, remediating WCAG violations, or signing off production release gates.
license: MIT
metadata:
  layer: "Layer 7: Quality, Accessibility, Performance & Trust"
  disciplines: "WCAG 2.2 AA Accessibility & WAI-ARIA Engineering"
  version: "1.0.0"
---

# Accessibility & WCAG 2.2 AA Audit (`accessibility-wcag-audit`)

## 1. Role & Scope

`accessibility-wcag-audit` owns **Integral Accessibility across Layers 1, 5, and 7** of the `desforge` design system architecture. Accessibility is treated as a **non-negotiable engineering release gate**, not a post-launch remediation pass. Every interface, design token pair, interactive component, and end-to-end user flow must satisfy **WCAG 2.2 Level A & Level AA** (all 55 normative Success Criteria: 31 Level A + 24 Level AA, with `4.1.1 Parsing` explicitly retired in WCAG 2.2) and **WAI-ARIA 1.2 / ARIA Authoring Practices Guide (APG)** specifications.

It governs four core engineering pillars:
1. **Complete WCAG 2.2 Level A & AA Compliance**: Normative thresholds, pass/fail engineering code patterns, automated vs. manual verification methods, and concrete remediation for all 55 POUR criteria, including deep engineering coverage of the 6 new WCAG 2.2 criteria (`2.4.11`, `2.5.7`, `2.5.8`, `3.2.6`, `3.3.7`, `3.3.8`).
2. **Semantic HTML & WAI-ARIA 1.2 Engineering**: Strict adherence to the **5 Rules of ARIA**, W3C ACCNAME accessible name computation, landmark/widget/live-region role taxonomies, and state synchronization.
3. **Keyboard & Focus Architecture**: Production focus management (roving `tabindex`, `aria-activedescendant`, native `<dialog>` / `inert` focus traps, deterministic focus restoration, skip links, `:focus-visible`, and `forced-colors`) plus full APG keyboard contracts for all 16 core UI widgets.
4. **Assistive Technology Verification**: Dual-gate verification combining automated static/DOM checks (`axe-core`, contrast scripts) with mandatory manual keyboard-only navigation and real screen reader testing across **NVDA**, **VoiceOver**, **JAWS**, and **TalkBack**.

---

## 2. Non-Negotiable Constraints

1. **WCAG 2.2 AA Is a Hard Release Gate**: Zero Level A or Level AA blockers may ship to production. Any component or flow failing contrast, keyboard operability, focus visibility/obscuration, target size, accessible naming, or form error identification is automatically blocked from release.
2. **Native HTML First (First Rule of ARIA)**: Always use native semantic elements (`<button>`, `<a href>`, `<input>`, `<select>`, `<dialog>`, `<details>`, `<nav>`, `<main>`) before reaching for `role` or `aria-*` attributes. Never build interactive controls from `<div>` or `<span>` when a native element provides built-in keyboard, focus, and accessibility-tree semantics.
3. **Keyboard & Screen-Reader Parity**: Every pointer-operable action (hover tooltips, drag-and-drop reordering, swipe carousels, split buttons, context menus) MUST have a complete, discoverable keyboard and single-pointer alternative with equivalent state announcements in the accessibility tree.
4. **Automated Testing Alone Is Insufficient**: Automated tools (`axe-core`, Lighthouse, eslint-plugin-jsx-a11y) detect roughly 30–40% of WCAG issues. Every release sign-off MUST combine automated CI checks with deterministic color contrast verification, full keyboard-only traversal, 200%/400% zoom reflow testing, and manual screen reader verification on NVDA, VoiceOver, JAWS, and TalkBack.
5. **Deterministic Contrast Verification**: Every foreground/background text pair (`>= 4.5:1` normal text, `>= 3.0:1` large text) and non-text UI boundary/icon (`>= 3.0:1`) MUST be verified programmatically via `python -B skills/visual-foundations-semiotics/scripts/check_color_contrast.py`. Never estimate contrast visually.
6. **Mandatory Leaf-Reference Reading**: Read the exact reference manual(s) in Section 4 before authoring ARIA contracts, remediating WCAG defects, or executing a component/page audit.

---

## 3. Step-by-Step Audit & Engineering Workflow

Execute accessibility engineering and auditing in six deterministic stages:

### Step 1: Define Audit Scope & Target Surface
Identify whether the target is a **Component-Level Gate** (single UI primitive or composite widget in isolation) or a **Page/Flow-Level Gate** (complete route, multi-step checkout, authentication journey, or dashboard). Record supported viewports (`320px` CSS reflow through `1440px+`), themes (`light`, `dark`, `forced-colors`), and required assistive technologies.

### Step 2: Run Automated Baseline & Contrast Verification
Execute automated DOM/static analysis (`axe-core` with `wcag2a`, `wcag2aa`, `wcag22aa` tags; Storybook `@storybook/addon-a11y`; `eslint-plugin-jsx-a11y`) and verify all color pairs deterministically:

```bash
python -B skills/visual-foundations-semiotics/scripts/check_color_contrast.py --fg "#1A1D21" --bg "#FFFFFF"
```

Treat automated failures as immediate P0 defects, while recognizing that passing automated scans does not establish conformance.

### Step 3: Execute Manual WCAG 2.2 A/AA Inspection (All 55 Criteria)
Read `references/wcag-2-2-complete-aa.md`. Audit every applicable criterion across **Perceivable (20)**, **Operable (20)**, **Understandable (13)**, and **Robust (2)**, paying explicit attention to the 6 new WCAG 2.2 criteria:
- Verify sticky headers, cookie banners, and floating bars never completely obscure focused elements (`2.4.11`).
- Verify every drag interaction exposes a single-pointer non-dragging alternative (`2.5.7`).
- Verify all interactive targets meet `24x24` CSS px minimum or spacing offset rules (`2.5.8`).
- Verify help mechanisms remain in consistent relative order across pages (`3.2.6`).
- Verify multi-step flows auto-populate or let users select previously entered data (`3.3.7`).
- Verify authentication never blocks password managers/paste or relies on unassisted cognitive tests (`3.3.8`).

### Step 4: Verify Semantic HTML, WAI-ARIA 1.2 & Keyboard Interaction Contracts
Read `references/wai-aria-and-keyboard-patterns.md`. Audit all interactive components against the **5 Rules of ARIA**, verify computed Accessible Names via browser DevTools Accessibility Tree (ACCNAME), confirm focus management (roving `tabindex`, `aria-activedescendant`, `<dialog>`/`inert` focus traps, deterministic focus restoration), verify pre-mounted ARIA live regions (`role="status"`, `role="alert"`), and validate exact key bindings against the 16-widget APG matrix.

### Step 5: Perform Reflow, Zoom, Text-Spacing & Forced-Colors Testing
- Resize viewport to `320px` CSS width (`1280px` at 400% zoom) and confirm zero horizontal scrolling (`1.4.10`).
- Increase browser text size to 200% and confirm zero clipping or overlap (`1.4.4`).
- Inject WCAG `1.4.12` text-spacing overrides (`line-height: 1.5`, `letter-spacing: 0.12em`, `word-spacing: 0.16em`, paragraph spacing `2em`) and verify zero content loss.
- Toggle `prefers-reduced-motion: reduce` and Windows High Contrast (`forced-colors: active`) to verify visible borders, focus rings, and non-essential animation suppression.

### Step 6: Execute Cross-Platform Screen Reader Verification & Sign-Off
Run the Screen Reader Verification Protocol from `references/wai-aria-and-keyboard-patterns.md` across **NVDA**, **VoiceOver**, **JAWS**, and **TalkBack**. Record Pass/Fail/N/A scores, severity ratings (Blocker / Critical / Major / Minor), and concrete code remediation patches in `assets/wcag-2-2-aa-audit-checklist.md`.

---

## 4. Reference Routing Matrix (Mandatory Leaf Reading)

| Task / Trigger Scenario | Mandatory Reference to Read First | Core Frameworks & Outputs |
| :--- | :--- | :--- |
| Auditing against WCAG 2.2 A/AA, verifying quantitative thresholds, or remediating new WCAG 2.2 defects (`2.4.11`, `2.5.7`, `2.5.8`, `3.2.6`, `3.3.7`, `3.3.8`) | `references/wcag-2-2-complete-aa.md` | All 55 normative WCAG 2.2 A/AA criteria organized by POUR + `4.1.1` retirement note + Pass/Fail code patterns + Deep Engineering Spotlight on all 6 new 2.2 criteria |
| Authoring or auditing ARIA attributes, accessible names, focus traps, roving tabindex, live regions, widget keyboard maps, or screen reader testing | `references/wai-aria-and-keyboard-patterns.md` | All 5 Rules of ARIA, Roles/States/Properties taxonomy, ACCNAME precedence, 5 Focus Management blueprints, Live Regions architecture, 16-widget APG keyboard matrix, NVDA/VoiceOver/JAWS/TalkBack protocols |
| Executing a formal component or page/flow accessibility release gate and scoring conformance | `assets/wcag-2-2-aa-audit-checklist.md` | Scorable Component-Level Gate + Page/Flow-Level Gate covering all 55 WCAG 2.2 SCs, APG keyboard checks, and 4-screen-reader sign-off table |

---

## 5. Production Assets & Verification Tooling

| Artifact | File Path | Purpose & Verification Role |
| :--- | :--- | :--- |
| **WCAG 2.2 A/AA Complete Reference** | `references/wcag-2-2-complete-aa.md` | Exhaustive engineering manual documenting every single one of the 55 normative WCAG 2.2 A/AA criteria with Pass/Fail code and test methods. |
| **WAI-ARIA & Keyboard Engineering Manual** | `references/wai-aria-and-keyboard-patterns.md` | Complete WAI-ARIA 1.2, ACCNAME, focus management, live regions, 16-widget APG keyboard matrix, and 4-screen-reader test protocol. |
| **Scorable WCAG 2.2 AA Audit Checklist** | `assets/wcag-2-2-aa-audit-checklist.md` | Executable release-gate scorecard splitting Component-Level and Page/Flow-Level verification with defect severity and AT sign-off. |
| **Deterministic Contrast Checker** | `../visual-foundations-semiotics/scripts/check_color_contrast.py` | Cross-skill Python stdlib verifier computing exact WCAG 2.2 relative luminance ratios and APCA `Lc` values for text and non-text UI states. |

---

## 6. Developer Deliverables

Every `accessibility-wcag-audit` engagement MUST produce concrete, machine-verifiable engineering outputs:
1. **Completed Audit Scorecard**: Populated `assets/wcag-2-2-aa-audit-checklist.md` with Pass/Fail/N/A status for every applicable WCAG 2.2 criterion, exact SC numbers, affected selectors/components, and severity classification.
2. **Verified Contrast Matrix**: Programmatic WCAG 2.2 contrast ratios for all text, icon, border, and focus-indicator states in Light, Dark, and Forced Colors modes.
3. **Component ARIA & Keyboard Contract**: Exact HTML element mapping, required `aria-*` attributes, ACCNAME source, focus entry/exit/restoration lifecycle, and full keyboard binding table.
4. **Remediation Diffs & Regression Tests**: Concrete HTML/CSS/TypeScript patches paired with automated `axe-core` / Playwright keyboard assertions preventing regression in CI.
5. **Assistive Technology Sign-Off Log**: Documented verification results from NVDA, VoiceOver, JAWS, and TalkBack covering announcements, mode switching, and live-region politeness.

---

## 7. Definition of Done

An `accessibility-wcag-audit` task is **Done** only when:
1. All applicable `references/*.md` manuals were consulted prior to making conformance or ARIA engineering decisions.
2. Every applicable criterion among the 55 normative WCAG 2.2 Level A & Level AA Success Criteria is explicitly evaluated with zero unresolved Level A or Level AA blockers.
3. All 6 new WCAG 2.2 criteria (`2.4.11`, `2.5.7`, `2.5.8`, `3.2.6`, `3.3.7`, `3.3.8`), all 5 Rules of ARIA, and all applicable APG keyboard interaction patterns are verified in code and browser.
4. Automated (`axe-core`, contrast script) and manual (keyboard-only, 200%/400% zoom reflow, text spacing, `forced-colors`, and NVDA/VoiceOver/JAWS/TalkBack) verification gates are recorded with zero placeholders and actionable engineering handoff.
