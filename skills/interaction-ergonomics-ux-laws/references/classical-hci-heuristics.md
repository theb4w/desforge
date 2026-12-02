# Classical University HCI Frameworks & Ergonomic Heuristics

> **Scope**: Exhaustive academic and engineering treatise covering the four foundational Human-Computer Interaction (HCI) frameworks: Don Norman's Interaction & Error Theory, Jakob Nielsen's 10 Usability Heuristics with 0–4 Severity Scoring, Ben Shneiderman's 8 Golden Rules of Interface Design, and J.M. Christian Bastien & Dominique L. Scapin's 8 Ergonomic Criteria (all 18 sub-criteria).

---

## 1. Don Norman — *The Design of Everyday Things* (1988 / Revised & Expanded 2013)

### 1.1 Fundamental Principles of Interaction

1. **Affordances (Gibson vs. Norman — Real vs. Perceived)**
   - **Academic Distinction**: Ecological psychologist James J. Gibson (1977) defined an *affordance* as a physical action possibility that exists objectively between an agent and an object in the environment, regardless of whether the agent perceives it. Don Norman (1988, clarified in 2013) emphasized that in digital interface design, **real affordances** (e.g., a screen accepts pointer clicks anywhere) are far less actionable than **perceived affordances**—what the user *believes* can be interacted with—which must be communicated through signifiers.
   - **Engineering Rule**: Bind native HTML semantics (`<button>`, `<a href>`, `<input>`, `<select>`) so real interaction capabilities (keyboard activation, focusability, assistive technology roles) match perceived affordances 1:1.
   - **Failure Mode**: Building clickable `<div>` elements with no `role`, `tabIndex`, or keyboard handlers, or styling static headings like underlined links.

2. **Signifiers**
   - **Definition**: Perceivable visual, auditory, or tactile indicators that communicate *where* an action should take place and *what* action is possible (e.g., a raised button border, a drag-handle grip icon `⋮⋮`, an input caret, a chevron `▾`, or `cursor: pointer`).
   - **Engineering Rule**: Every interactive element must exhibit at least one clear, non-color-dependent signifier in its resting state and a distinct state signifier on `:hover`, `:focus-visible`, and `:active`.
   - **Failure Mode**: Ultra-flat minimalist interfaces where text buttons lack borders, underlines, icons, or surface fills, forcing users to hunt across the viewport for interactive targets.

3. **Constraints (All 4 Canonical Classes)**
   - **Physical Constraints**: Structural limits that make invalid actions impossible (e.g., disabling past dates in a future-flight date picker, enforcing `min`/`max` bounds on numeric sliders, or restricting file inputs via `accept=".csv,.json"`).
   - **Cultural Constraints**: Learned social and platform conventions (e.g., red signifying danger/stop in Western interfaces, top-right close icons, `Escape` closing dialogs, left-to-right reading progression in LTR locales).
   - **Semantic Constraints**: Meaning-based restrictions derived from domain logic (e.g., preventing a return flight date from preceding the departure date; hiding "Ship to billing address" when selling digital-only downloads).
   - **Logical Constraints**: Structural cause-and-effect deductions from spatial or functional relationships (e.g., if only two radio options exist and one is unselected, the remaining one must be the active choice; disabling "Submit" only when a concrete inline explanation is shown, or allowing submit to focus the first invalid field).
   - **Failure Mode**: Accepting arbitrary free-text dates (`"next Tuesday"`) on a strict ISO API field without a constrained date picker or parser.

4. **Natural Mappings**
   - **Definition**: Exploiting spatial analogies, physical correspondence, and cultural standards so the relationship between a control and its effect requires zero memorization (e.g., a vertical volume slider moving upward to increase volume; placing an "Edit" button directly on the row it edits; aligning table column sort arrows directly in the column header).
   - **Engineering Rule**: Position action controls spatially adjacent to the data object they mutate (proximity + spatial correspondence).
   - **Failure Mode**: Placing a single ambiguous "Toggle" switch in a global sidebar that mutates an off-screen panel without spatial alignment.

5. **Feedback**
   - **Definition**: Communicating the immediate result of an action back to the user. Feedback must be **immediate** (`<= 100ms` visual acknowledgment, `<= 400ms` Doherty completion or progress transition), **informative** (stating *what* changed), and **prioritized** (avoiding alert fatigue).
   - **Engineering Rule**: Use `aria-live="polite"` for non-blocking status updates (e.g., `"Draft saved at 14:32"`) and `aria-live="assertive"` strictly for critical errors or session expirations.
   - **Failure Mode**: Clicking "Save Settings" with zero visual, textual, or screen-reader confirmation, leaving the user unsure whether the mutation succeeded.

6. **Conceptual Models (Design Model vs. User's Model vs. System Image)**
   - **Definition**: Three distinct mental representations govern every system:
     - **Design Model**: The engineer's/designer's architectural conception of how the system works.
     - **User's Model**: The mental model the user constructs through interaction.
     - **System Image**: Everything the user actually perceives—UI layout, microcopy, terminology, affordances, and feedback.
   - **Core Law**: The designer never speaks directly to the user; the user's model is formed *exclusively* through the **System Image**. Usability fails whenever the System Image obscures or contradicts the underlying state machine.
   - **Failure Mode**: A cloud sync client whose System Image shows a static green checkmark while files are actually queued in a local conflict branch.

### 1.2 Gulfs of Execution & Evaluation and the Seven Stages of Action

- **Gulf of Execution**: The cognitive gap between the user's *goal* and the *means* to execute it in the interface. Bridged by **Discoverability** (Signifiers, Affordances, Constraints, Natural Mappings, and clear Conceptual Models).
- **Gulf of Evaluation**: The cognitive gap between the *physical state* of the system and the user's ability to *perceive and interpret* whether their goal was achieved. Bridged by **Feedback** and a transparent **Conceptual Model**.

| Phase | Stage # | Stage Name | Core User Question | Primary UI Engineering Bridge |
| :--- | :-: | :--- | :--- | :--- |
| **Goal** | 1 | Form the Goal | What do I want to accomplish? | Clear value proposition & task entry points |
| **Execution** | 2 | Plan | What are the alternative action sequences? | Navigation clarity & progressive disclosure |
| **Execution** | 3 | Specify | What concrete action can I take right now? | Signifiers, labels, & visible affordances |
| **Execution** | 4 | Perform | How do I execute the action physically? | Fitts-compliant hit targets & keyboard bindings |
| **Evaluation** | 5 | Perceive | What happened in the interface? | Immediate visual/ARIA feedback (`<= 100ms`) |
| **Evaluation** | 6 | Interpret | What does this new state mean? | Plain-language status copy & semantic icons |
| **Evaluation** | 7 | Compare | Is this outcome aligned with my goal? | Persistent summaries & confirmation receipts |

### 1.3 Norman's Human Error Taxonomy (Slips vs. Mistakes)

Norman classifies human error into two fundamentally different cognitive mechanisms requiring distinct engineering mitigations:

#### A. Slips (Correct Intention, Incorrect Execution — Subconscious / Automatic Action)
1. **Capture Slip**: A frequently performed habitual action hijacks a less frequent intended sequence that shares an initial prefix (e.g., reflexively clicking "Save" instead of "Save As" or hitting `Enter` in a search box when intending to add a newline).
   - *Mitigation*: Separate high-risk divergent paths visually and require distinct interaction gestures.
2. **Description-Similarity Slip**: Acting on an object that looks, feels, or sits similarly to the intended target (e.g., clicking "Delete Branch" right next to "Merge Branch" when both buttons share identical styling).
   - *Mitigation*: Apply distinct visual hierarchy (destructive red/danger vs. neutral secondary), icons, and spatial separation (`>= 16px` gap).
3. **Data-Driven Slip**: External sensory data intrudes into an active action sequence (e.g., typing a phone number read aloud nearby into a ZIP code field).
   - *Mitigation*: Explicit field labels, input masks, and domain-specific inline validation.
4. **Associative-Activation Slip**: Internal mental associations trigger an unintended related action (e.g., answering a chat ping by clicking "Publish" instead of "Send" on an adjacent tab).
   - *Mitigation*: Contextual confirmation summaries stating the exact target object name.
5. **Loss-of-Activation Slip (Lapse)**: Forgetting the original goal or a sub-step mid-task due to interruption or working-memory decay (e.g., forgetting to attach a file after writing an email, or leaving a form half-submitted after switching tabs).
   - *Mitigation*: Persistent visible state, automatic draft saving, and smart pre-send checks (`"You wrote 'attached' — did you forget an attachment?"`).
6. **Mode-Error Slip**: Executing an action valid in one system mode while the interface is silently in another mode (e.g., typing text in Vim Normal mode, or typing a password with `Caps Lock` active).
   - *Mitigation*: Eliminate unnecessary modes; when modes are unavoidable, render unmistakable persistent mode signifiers (`Caps Lock is on`, prominent edit-mode banners) and allow instant `Escape` exit.

#### B. Mistakes (Incorrect Intention or Flawed Mental Model — Conscious Planning Error)
1. **Rule-Based Mistake**: The user correctly diagnoses a situation or misdiagnoses it and applies a stored "if-then" rule that is inappropriate for the current system (e.g., clicking the browser Back button inside a poorly engineered SPA expecting to close a drawer, losing unsaved state).
   - *Mitigation*: Synchronize URL history (`history.pushState`) with modal/drawer state and warn on unsaved navigation.
2. **Knowledge-Based Mistake**: Facing a novel, unfamiliar situation with no pre-existing rule, the user reasons from an inaccurate mental model (e.g., misconfiguring IAM wildcard permissions or regex syntax).
   - *Mitigation*: Provide live interactive previews ("This policy grants read access to 14 buckets"), templates, and dry-run simulation modes.

### 1.4 Forcing Functions (All 3 Canonical Types)
A **Forcing Function** is a physical or logical constraint in which failure at one stage prevents the next stage from occurring:
1. **Interlock**: Forces operations to occur in a strict mandatory sequence (e.g., requiring a user to type the exact repository name `"prod-billing"` before the "Permanently Delete Repository" button unlocks).
2. **Lock-in**: Keeps an operation active and prevents premature exit until explicit confirmation is provided (e.g., triggering an `"Unsaved changes — Discard or Keep Editing?"` modal or `beforeunload` guard when closing a dirty editor).
3. **Lockout**: Prevents entry into a dangerous or invalid state altogether (e.g., disabling a "Deploy to Production" trigger while CI security checks are failing, with an explicit inline explanation of the blocking check).

---

## 2. Jakob Nielsen's 10 Usability Heuristics (1994 / NN/g)

### 2.1 Nielsen's Usability Severity Rating Scale (0–4)
Every defect identified in a heuristic evaluation MUST be scored using three factors (**Frequency**, **Impact**, **Persistence**) into a deterministic `0–4` severity rating:

| Rating | Label | Definition & Engineering Release Gate |
| :-: | :--- | :--- |
| **0** | Not a usability problem | Disagreement on aesthetic preference with zero measurable impact on user performance or comprehension. |
| **1** | Cosmetic problem only | Fix only if extra engineering capacity exists; does not impair task completion. |
| **2** | Minor usability problem | Low-priority fix; causes slight friction or momentary hesitation, easily overcome by users. |
| **3** | Major usability problem | **High-priority fix before GA**; causes significant delay, error rate elevation, or abandonment. |
| **4** | Usability catastrophe | **Mandatory release blocker**; prevents task completion, causes unrecoverable data loss, or creates severe accessibility/trust failure. |

### 2.2 Complete Catalog of All 10 Heuristics

#### Heuristic 1: Visibility of System Status
- **Definition**: The design should always keep users informed about what is going on through appropriate, timely feedback within reasonable time (`<= 100ms` direct acknowledgment, `<= 400ms` Doherty response).
- **Objective Inspection Checklist**: Are active navigation routes highlighted (`aria-current="page"`)? Do async actions show loading/progress state? Are background sync, offline state, and saved timestamps visible?
- **Concrete UI/Code Pattern**: `<button aria-busy={isSaving} disabled={isSaving}>{isSaving ? "Saving…" : "Save changes"}</button>` paired with an `aria-live="polite"` status region.
- **Failure Mode**: Submitting a payment form with no disabled state or progress indicator, resulting in duplicate charges when users click repeatedly.

#### Heuristic 2: Match Between System and the Real World
- **Definition**: The design should speak the users' language—using words, phrases, concepts, and natural logical order familiar to the user rather than internal engineering jargon.
- **Objective Inspection Checklist**: Are database codes (`ERR_CONN_REFUSED`, `502`, `NULL_REF`) translated into human outcomes? Do date/currency/measurement formats match the user's locale?
- **Concrete UI/Code Pattern**: Display `"We could not save your invoice because your session expired. Sign in to continue."` instead of `"HTTP 401: JWT_EXPIRED_AT_GATEWAY"`.
- **Failure Mode**: Exposing internal schema names (`tenant_uuid_v4`, `is_soft_deleted`) as table column headers in a customer-facing dashboard.

#### Heuristic 3: User Control and Freedom
- **Definition**: Users often perform actions by mistake and need a clearly marked "emergency exit" to leave unwanted states without traversing an extended process; systems must support Undo and Redo.
- **Objective Inspection Checklist**: Does every modal/drawer have a visible Close button and `Escape` dismissal? Do destructive actions support soft-delete with timed Undo toasts (`>= 5s–8s`)? Can multi-step flows step backward without wiping entered data?
- **Concrete UI/Code Pattern**:
  ```tsx
  // Soft-delete toast with deterministic Undo callback
  export function UndoToast({ itemName, onUndo }: { itemName: string; onUndo: () => void }) {
    return (
      <div role="status" aria-live="polite">
        <span>Deleted "{itemName}".</span>
        <button type="button" onClick={onUndo}>Undo</button>
      </div>
    );
  }
  ```
- **Failure Mode**: Irreversibly deleting a record on a single icon click with no confirmation and no undo mechanism, or trapping users inside an un-dismissible onboarding wizard.

#### Heuristic 4: Consistency and Standards
- **Definition**: Users should not have to wonder whether different words, situations, or actions mean the same thing. Follow both **Internal Consistency** (within the product's design system) and **External Consistency** (platform/OS/web conventions).
- **Objective Inspection Checklist**: Is the same concept named identically across every screen (never mixing "Workspace", "Org", and "Tenant" for the same entity)? Are primary/secondary button alignments consistent across all dialogs?
- **Concrete UI/Code Pattern**: Enforce a single shared `<ConfirmDialog>` component with fixed button order and semantic tokens from Layer 3 (`--color-action-primary`, `--color-action-danger`).
- **Failure Mode**: Putting "Cancel" on the left in one modal and on the right in another, or using a trash icon to mean "Archive" on one screen and "Permanently Delete" on another.

#### Heuristic 5: Error Prevention
- **Definition**: Good error messages are important, but the best designs carefully prevent problems from occurring in the first place by eliminating error-prone conditions or checking for them and presenting a confirmation option before users commit.
- **Objective Inspection Checklist**: Are invalid states constrained via input types/date pickers? Are destructive actions guarded by forcing functions? Are sensible defaults pre-populated?
- **Concrete UI/Code Pattern**: Constrain `<input type="date" min={departureDate} />` so return dates cannot precede departure dates.
- **Failure Mode**: Letting users spend 5 minutes filling out a form only to reject submission because a hidden character limit or unavailable username was never checked upfront.

#### Heuristic 6: Recognition Rather Than Recall
- **Definition**: Minimize the user's memory load by making elements, actions, and options visible rather than requiring users to remember information from one part of the interface to another.
- **Objective Inspection Checklist**: Are recent searches, selected filters, order summaries, and field format hints persistently visible? Do icons carry text labels in primary navigation?
- **Concrete UI/Code Pattern**: Render active filter chips (`Category: Audio ×`, `Price: < $200 ×`) directly above filtered results rather than hiding active filters inside a collapsed drawer.
- **Failure Mode**: Using `placeholder` text as the sole field label—once the user types a single character, the label vanishes and the user must recall what the field requested.

#### Heuristic 7: Flexibility and Efficiency of Use
- **Definition**: Shortcuts—hidden from novice users—can speed up interaction for expert users so the design caters to both inexperienced and experienced audiences.
- **Objective Inspection Checklist**: Are keyboard shortcuts (`Cmd/Ctrl+K`, `/` for search, `j`/`k` list navigation), bulk actions, saved presets, and copy-paste workflows supported without cluttering the novice UI?
- **Concrete UI/Code Pattern**: Provide a discoverable keyboard shortcut cheat sheet (`?`) and bulk multi-select checkboxes alongside standard single-row actions.
- **Failure Mode**: Forcing power users to delete 50 items one-by-one through 50 sequential confirmation modals with no bulk selection.

#### Heuristic 8: Aesthetic and Minimalist Design
- **Definition**: Interfaces should not contain information that is irrelevant or rarely needed. Every extra unit of information competes with relevant units and diminishes their relative visibility (signal-to-noise ratio).
- **Objective Inspection Checklist**: Does every visible element directly support the user's primary task on that screen? Are decorative dividers, redundant labels, and secondary metadata progressively disclosed?
- **Concrete UI/Code Pattern**: Show 3–4 decisive attributes on a catalog card (Title, Price, Rating, Primary Action) and move technical specs to the detail view.
- **Failure Mode**: Cramming 14 metadata badges, 3 borders, and full paragraph descriptions into every list row, destroying scannability.

#### Heuristic 9: Help Users Recognize, Diagnose, and Recover from Errors
- **Definition**: Error messages should be expressed in plain language (no error codes), precisely indicate the problem, and constructively suggest a concrete solution.
- **Objective Inspection Checklist**: Is the error positioned inline next to the offending field with `aria-invalid="true"` and `aria-describedby`? Does it state *what* went wrong and *how* to fix it without blaming the user?
- **Concrete UI/Code Pattern**:
  ```tsx
  <label htmlFor="coupon">Promo code</label>
  <input id="coupon" aria-invalid="true" aria-describedby="coupon-error" />
  <p id="coupon-error" role="alert">
    Code "SPRING10" expired on May 1. Remove it or enter an active code to continue.
  </p>
  ```
- **Failure Mode**: Showing `"Invalid input"` at the top of a 25-field form without identifying which field failed or why.

#### Heuristic 10: Help and Documentation
- **Definition**: Even when a system is usable without documentation, focused, searchable, task-oriented help must be available at the exact moment of need, listing concrete steps without excessive length.
- **Objective Inspection Checklist**: Are inline contextual tooltips/popovers available for domain-specific concepts (e.g., CVV location, webhook signing secrets)? Is documentation searchable from inside the app without losing current form state?
- **Concrete UI/Code Pattern**: Embed non-blocking `<aside>` contextual help drawers or `<details>` inline explanations beside complex configuration fields.
- **Failure Mode**: Linking every help icon to a generic 40-page PDF manual or opening a link in the same tab that wipes the user's unsaved form.

---

## 3. Ben Shneiderman's 8 Golden Rules of Interface Design (*Designing the User Interface*, 1986–2016)

1. **Rule 1: Strive for Consistency**
   - *Specification*: Maintain identical action sequences, terminology, prompt phrasing, menu structures, typography, color semantics, and layout grids across all screens and states.
   - *Code Architecture*: Centralize design tokens (Layer 3) and reusable primitive components (Layer 6); lint against hardcoded colors, arbitrary spacing, and ad-hoc modal layouts.
   - *Failure Mode*: Using `Cmd+S` to save in one module while another module uses `Cmd+S` to search.

2. **Rule 2: Seek Universal Usability**
   - *Specification*: Recognize diverse user needs—novice vs. expert, age ranges, physical/sensory/cognitive disabilities, low-bandwidth environments, and diverse devices—and bridge them through accessible markup, responsive ergonomics, and progressive accelerators.
   - *Code Architecture*: Enforce WCAG 2.2 AA semantics, full keyboard operability, `prefers-reduced-motion`, scalable `rem` typography (`200%` zoom without horizontal scroll), and `pointer: coarse`/`fine` adaptation.
   - *Failure Mode*: Designing hover-only tooltips or drag-only reordering with no keyboard or touch alternative.

3. **Rule 3: Offer Informative Feedback**
   - *Specification*: For every user action, provide proportional system feedback: modest, unobtrusive feedback for frequent minor actions (button press state, inline checkmarks) and substantial, explicit feedback for infrequent major actions (order confirmation screens, deployment summaries).
   - *Code Architecture*: Differentiate micro-feedback (`:active` scale/color transition in `<= 100ms`), toast confirmations (`role="status"`), and full-state confirmation banners.
   - *Failure Mode*: Showing a full blocking modal dialog for every minor checkbox toggle, or conversely giving zero feedback after deleting a production environment.

4. **Rule 4: Design Dialogs to Yield Closure**
   - *Specification*: Organize sequences of actions into clear groups with a **beginning, middle, and end**. Informative feedback at the completion of a group provides the user with a sense of accomplishment, relief, and readiness to move on.
   - *Code Architecture*: Multi-step wizards must display explicit step progression (`Step 2 of 3`), a review summary before final commit, and a dedicated terminal receipt/confirmation view.
   - *Failure Mode*: Submitting a multi-step checkout and silently dropping the user back onto the product catalog with no confirmation state.

5. **Rule 5: Prevent Errors**
   - *Specification*: Design interfaces so users cannot make serious errors (gray out/disable invalid menu items with explanation, enforce structured input formats, auto-format strings). When an error occurs, detect it early and provide simple, constructive, specific recovery instructions without discarding valid input.
   - *Code Architecture*: Preserve all valid form field values on validation failure; move keyboard focus to the first invalid field (`element.focus()`) and link inline error text via `aria-describedby`.
   - *Failure Mode**: Clearing the entire registration form—including valid fields—when only the CAPTCHA or password confirmation fails.

6. **Rule 6: Permit Easy Reversal of Actions**
   - *Specification*: As much as possible, actions should be reversible to relieve user anxiety and encourage safe exploration. Reversibility applies to single actions, data-entry edits, and multi-action batches (command-pattern Undo/Redo stacks, soft-delete trash bins, version history).
   - *Code Architecture*: Implement a bounded Undo/Redo stack (`Cmd/Ctrl+Z`, `Cmd/Ctrl+Shift+Z`) for editors and soft-delete retention windows (`30 days` or `8s` toast undo) for record deletions.
   - *Failure Mode*: Permanently overwriting a document or deleting a project without version history or undo capability.

7. **Rule 7: Keep Users in Control (Support Internal Locus of Control)**
   - *Specification*: Experienced users strongly desire the sense that they are in charge of the interface and that the interface responds predictably to their actions—never surprising them with unrequested changes, forced redirects, auto-playing audio/video, or locked-out controls.
   - *Code Architecture*: Never auto-submit forms on field blur; never hijack focus unexpectedly; provide explicit "Cancel" controls on long-running operations via `AbortController`.
   - *Failure Mode*: Automatically refreshing a feed while the user is reading, resetting scroll position and losing the item they were about to click.

8. **Rule 8: Reduce Short-Term Memory Load**
   - *Specification*: Respect human working memory limits (Cowan `4 ± 1` chunks) by keeping displays simple, consolidating multi-page reference data into persistent sidebars/summaries, minimizing cross-screen recall, and providing visible online syntax/format guides.
   - *Code Architecture*: Render sticky order summaries during checkout, inline unit labels (`kg`, `USD`, `%`), and persistent breadcrumb trails showing current hierarchy depth.
   - *Failure Mode*: Requiring users to memorize an 8-character invoice ID from Screen 1 and manually retype it on Screen 3.

---

## 4. Bastien & Scapin — Ergonomic Criteria for the Evaluation of Human-Computer Interfaces (INRIA Technical Report No. 156, 1993)

J.M. Christian Bastien and Dominique L. Scapin empirically validated **8 Main Ergonomic Criteria** subdivided into **18 Elementary Sub-Criteria** (13 explicit sub-criteria across the first 5 dimensions plus 3 standalone criteria and 2 sub-levels under Brevity = 18 operational evaluation units). Every criterion and sub-criterion is specified below.

### Criterion 1: Guidance
All means available to advise, orient, inform, instruct, and guide users throughout their interactions with a computer.

1. **1.1 Prompting**
   - *Definition*: Means available to lead users to perform specific actions (data entry format hints, required-field indicators, clear button labels, contextual instructions, and visible cursor focus).
   - *Engineering Rule*: Pair `<label>` with explicit format hints linked via `aria-describedby` (e.g., `"MM/YY"`, `"Optional"`), and visibly mark required fields.
   - *Failure Mode*: Blank unlabeled text boxes with no format guidance or default focus indicator.

2. **1.2 Grouping / Distinction by Location**
   - *Definition*: Spatial positioning of items relative to one another to indicate whether they belong to the same class or different classes (Gestalt Proximity & spatial layout).
   - *Engineering Rule*: Enforce strict spacing ratios (within-group spacing $\le 0.5\times$ between-group spacing) and group mutually exclusive options inside `<fieldset>` or `role="radiogroup"`.
   - *Failure Mode*: Scattering related billing fields across unrelated screen regions with uniform spacing.

3. **1.3 Grouping / Distinction by Format**
   - *Definition*: Graphical features (color, typography, borders, iconography, surface fills) that indicate whether items belong to the same class or distinct classes (Gestalt Similarity & Common Region).
   - *Engineering Rule*: Differentiate primary actions, secondary actions, read-only metadata, and status badges using distinct semantic visual tokens (never color alone).
   - *Failure Mode*: Using identical gray pill styling for clickable filter buttons and static read-only tags.

4. **1.4 Immediate Feedback**
   - *Definition*: System responses to user actions, ranging from keystroke echo and hover/focus states to long-running transaction acknowledgments, delivered promptly and proportionally.
   - *Engineering Rule*: Register visual input acknowledgment within `<= 100ms` and transition to progress/skeleton feedback if server work exceeds `400ms`.
   - *Failure Mode*: Clicking an "Export CSV" button with zero visual change for 6 seconds before a file download silently starts.

5. **1.5 Legibility**
   - *Definition*: Lexical and typographic characteristics of information presented on screen that facilitate or impede reading speed and accuracy (contrast, font size, line height, line length, letter spacing, character shape).
   - *Engineering Rule*: Body text `>= 16px` (`1rem`), line height `1.5`, measure `50–75ch`, WCAG 2.2 AA contrast `>= 4.5:1` (`>= 3:1` large text), and tabular numerals (`font-variant-numeric: tabular-nums`) for numeric columns.
   - *Failure Mode**: `11px` light-gray body text (`2.4:1` contrast) spanning `140ch` across an ultrawide viewport.

### Criterion 2: Workload
All interface elements that play a role in reducing the user's perceptual or cognitive load and increasing dialogue efficiency.

6. **2.1.1 Brevity — Conciseness**
   - *Definition*: Perceptual and cognitive workload of individual input/output items—keeping labels, menu items, messages, and input codes short, direct, and free of redundant verbiage.
   - *Engineering Rule*: Write scannable verb-first button labels (`"Save draft"`, `"Export PDF"`), avoid multi-word redundant prefixes in menus, and eliminate verbose filler prose.
   - *Failure Mode*: Labeling a button `"Click here in order to proceed to the next step of the submission process"`.

7. **2.1.2 Brevity — Minimal Actions**
   - *Definition*: Limiting as much as possible the number of physical steps (clicks, keystrokes, screen transitions) required to accomplish a goal.
   - *Engineering Rule*: Pre-populate sensible defaults, support `autocomplete`, auto-advance or single-paste OTP inputs, and eliminate unnecessary intermediate confirmation screens for reversible actions.
   - *Failure Mode*: Requiring 7 clicks across 4 modal dialogs just to rename a single file.

8. **2.2 Information Density**
   - *Definition*: Perceptual and cognitive workload of the *entire* screen or window viewed as a whole—preventing overcrowded displays while avoiding excessive fragmentation across too many sparse screens.
   - *Engineering Rule*: Maintain deliberate negative space (`>= 25%–35%` breathing room on analytical dashboards), cap visible primary KPI cards to Cowan's `4 ± 1` per section, and disclose secondary detail on demand.
   - *Failure Mode*: Packing 22 dense data tables, 6 charts, and 15 action buttons onto a single non-scrollable viewport.

### Criterion 3: Explicit Control
Both the system's processing of explicit user actions and the control users have over the processing of their actions.

9. **3.1 Explicit User Actions**
   - *Definition*: The relationship between computer processing and user actions must be explicit—the system should execute *only* the operations requested by the user, and *only* when the user explicitly triggers them.
   - *Engineering Rule*: Require explicit trigger events (`click`, `submit`, `Enter`) for state-mutating operations; never mutate records on hover or auto-submit forms simply because the last character was typed (unless clearly signaled, as in a dedicated 6-digit OTP verification step with error recovery).
   - *Failure Mode*: Automatically charging a saved credit card immediately upon clicking a plan card without an explicit review-and-pay trigger.

10. **3.2 User Control**
    - *Definition*: Users should always be in control of system processing—able to interrupt, pause, resume, cancel, or undo ongoing operations at any time.
    - *Engineering Rule*: Wire long-running fetches/uploads to `AbortController` with a visible `"Cancel"` button; allow pausing/dismissing carousels or animations (WCAG 2.2 SC 2.2.2).
    - *Failure Mode*: Running an uncancellable 45-second modal spinner that freezes the entire application until timeout.

### Criterion 4: Adaptability
The system's capacity to behave contextually according to user needs and preferences.

11. **4.1 Flexibility**
    - *Definition*: Means available to users to customize the interface to match their working habits, strategies, and environmental constraints (e.g., light/dark/high-contrast themes, density toggles, column reordering, multiple input methods).
    - *Engineering Rule*: Honor OS media queries (`prefers-color-scheme`, `prefers-reduced-motion`, `prefers-contrast`) and allow persistent user overrides for view density (list vs. grid) and locale/timezone.
    - *Failure Mode*: Hardcoding a single fixed-width table layout with no column sorting, no keyboard navigation, and no dark-mode or zoom support.

12. **4.2 Users' Experience**
    - *Definition*: Means implemented to respect varying levels of user expertise, offering guided pathways for novices and high-speed accelerators for experts.
    - *Engineering Rule*: Pair visual GUI workflows with keyboard shortcuts, command palettes, CLI/API copy-paste snippets, and dismissible onboarding hints.
    - *Failure Mode*: Forcing experienced daily operators through novice step-by-step wizards with no direct edit or shortcut path.

### Criterion 5: Error Management
All means available to prevent or reduce errors and to recover from them when they occur.

13. **5.1 Error Protection**
    - *Definition*: Mechanisms deployed to detect and prevent data entry errors, command errors, or actions with destructive consequences before execution.
    - *Engineering Rule*: Use constrained controls, live non-intrusive format validation, `beforeunload` dirty-form guards, and interlock confirmations on irreversible deletes.
    - *Failure Mode*: Allowing users to enter letters into a numeric currency field or click "Delete All" without any safeguard.

14. **5.2 Quality of Error Messages**
    - *Definition*: Pertinence, readability, precision, and constructive tone of error messages informing users about the nature of the error, its exact location, and the corrective action required.
    - *Engineering Rule*: Every error message must specify: (1) what failed, (2) why it failed in plain domain terms, and (3) exact next action to resolve it, bound via `aria-describedby`.
    - *Failure Mode*: Displaying `"An unexpected error occurred (Code: 0x8004)"` with only an `"OK"` button.

15. **5.3 Error Correction**
    - *Definition*: Means available to users to correct their errors immediately without losing unrelated work or restarting the entire workflow.
    - *Engineering Rule*: Keep all valid inputs intact, allow direct inline editing of the erroneous field, focus the first error automatically, and provide Undo for accidental mutations.
    - *Failure Mode*: Redirecting back to Step 1 of a 5-step checkout and wiping shipping/billing inputs when a credit card CVV digit is mistyped.

### Criterion 6: Consistency (Homogeneity / Coherence)
16. **6. Consistency**
    - *Definition*: The way interface design choices (codes, naming, formats, procedures, component locations) are maintained consistently in similar contexts and differentiated consistently when applied to different contexts.
    - *Engineering Rule*: Enforce a single canonical design system token and component library across all product surfaces; maintain identical terminology and control placement across views.
    - *Failure Mode*: Naming the same primary action `"Create"` on Page A, `"Add New"` on Page B, and `"Submit"` on Page C while moving its position from top-right to bottom-left.

### Criterion 7: Significance of Codes
17. **7. Significance of Codes**
    - *Definition*: The semantic relationship between a term, abbreviation, icon, or visual sign and its referent—ensuring codes are immediately meaningful, unambiguous, and distinct to the target user group.
    - *Engineering Rule*: Avoid cryptic abbreviations (`"STAT_CD_3"`, `"N/A"` without context); pair abstract icons with explicit visible text labels; ensure status icons are semantically unmistakable (`✓` success, `!` warning, `×` error).
    - *Failure Mode*: Displaying unlabeled icons (`⚡`, `❖`, `⌘`) in a primary toolbar whose meanings cannot be deduced without trial-and-error clicking.

### Criterion 8: Compatibility
18. **8. Compatibility**
    - *Definition*: Alignment between the interface's organization, workflows, terminology, and data formats and the user's real-world characteristics, task expectations, mental models, and external tools/documents.
    - *Engineering Rule*: Match field order to real-world source documents (e.g., credit card entry order: Card Number -> Expiration -> Security Code -> Name, matching physical cards), support standard CSV/JSON/clipboard import-export, and align dates/units to user locale.
    - *Failure Mode*: Ordering address fields backwards (Country -> Postal Code -> Apartment -> Street) when users read from standard local address formats, or refusing clipboard paste on account-number fields.

---

## 5. Cross-Framework Audit Mapping Table

Use this mapping when authoring a Classical HCI Heuristic Audit Report so every defect is traceable across all four academic frameworks:

| Defect Pattern | Norman Classification | Nielsen Heuristic (Severity) | Shneiderman Golden Rule | Bastien & Scapin Criterion |
| :--- | :--- | :--- | :--- | :--- |
| Unlabeled icon-only buttons | Missing Signifier / Gulf of Execution | #6 Recognition over Recall (Sev 3) | #8 Reduce Short-Term Memory Load | 1.1 Prompting; 7. Significance of Codes |
| Silent `2s` save with no spinner | Missing Feedback / Gulf of Evaluation | #1 Visibility of System Status (Sev 3) | #3 Offer Informative Feedback | 1.4 Immediate Feedback |
| Single-click irreversible delete | Description-Similarity Slip; Missing Forcing Function | #3 User Control & Freedom; #5 Error Prevention (Sev 4) | #5 Prevent Errors; #6 Easy Reversal | 5.1 Error Protection; 5.3 Error Correction |
| Form wiped on single field error | Loss-of-Activation / Poor Recovery | #9 Recognize, Diagnose & Recover (Sev 3–4) | #5 Prevent Errors | 5.2 Quality of Error Messages; 5.3 Error Correction |
| Auto-submitting or hijacking scroll | Broken Conceptual Model | #3 User Control & Freedom (Sev 3) | #7 Keep Users in Control | 3.1 Explicit User Actions; 3.2 User Control |
| `11px` low-contrast dense table | Extraneous Visual Friction | #8 Aesthetic & Minimalist Design (Sev 3) | #2 Seek Universal Usability | 1.5 Legibility; 2.2 Information Density |
| Inconsistent terminology/button order | Rule-Based Mistake trigger | #4 Consistency & Standards (Sev 2–3) | #1 Strive for Consistency | 6. Consistency; 8. Compatibility |
| No keyboard shortcuts / bulk edit | High Execution Cost | #7 Flexibility & Efficiency (Sev 2) | #2 Seek Universal Usability | 2.1.2 Minimal Actions; 4.2 Users' Experience |
