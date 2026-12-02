# WCAG 2.2 Level A & Level AA Complete Engineering Reference Manual

This manual documents **every single one of the 55 normative Level A & Level AA Success Criteria** in **W3C WCAG 2.2** (31 Level A + 24 Level AA, plus explicit documentation of `4.1.1 Parsing` as obsolete and removed in WCAG 2.2). Criteria are organized strictly under the four **POUR** principles: **Perceivable (20)**, **Operable (20)**, **Understandable (13)**, and **Robust (2)**.

Every criterion entry specifies:
- **Criterion & Level**: Exact WCAG 2.2 identifier, official title, and conformance level (`A` or `AA`).
- **Normative Requirement & Threshold**: Exact testable condition and quantitative boundary.
- **Engineering Pass vs. Fail Pattern**: Concrete HTML/CSS/JS/React implementation contrast.
- **Test Method**: Exact split between automated tooling (`axe-core`, static analysis) and manual inspection.
- **Failure Mode**: Real-world user impact and regression signature.

---

## Summary Accounting of WCAG 2.2 Level A & AA Criteria

| Principle | Level A | Level AA | Normative Total | New in WCAG 2.2 | Removed in WCAG 2.2 |
| :--- | :---: | :---: | :---: | :--- | :--- |
| **1. Perceivable** | 9 | 11 | **20** | None | None |
| **2. Operable** | 14 | 6 | **20** | `2.4.11` (AA), `2.5.7` (AA), `2.5.8` (AA) | None |
| **3. Understandable** | 7 | 6 | **13** | `3.2.6` (A), `3.3.7` (A), `3.3.8` (AA) | None |
| **4. Robust** | 1 | 1 | **2** | None | `4.1.1 Parsing` (Obsolete) |
| **Total** | **31** | **24** | **55** | **6 New A/AA Criteria** | **1 Removed** |

---

## Principle 1 — Perceivable (20 Success Criteria)

Information and user interface components must be presentable to users in ways they can perceive.

### Guideline 1.1 — Text Alternatives

#### 1.1.1 Non-text Content (Level A)
- **Normative Requirement & Threshold**: Every non-text element conveying information or performing a function (`<img>`, `<svg>`, `<canvas>`, icon buttons, CAPTCHAs, charts) has a text alternative serving the equivalent purpose. Purely decorative visuals are explicitly hidden from assistive technology.
- **Pass vs. Fail Pattern**:
  - **Pass**: `<img src="q4-revenue.png" alt="Q4 revenue rose 18% from $2.1M to $2.48M">` for informative media; `<img src="divider.svg" alt="" aria-hidden="true">` for decorative media; `<button aria-label="Close dialog"><svg aria-hidden="true">...</svg></button>` for icon-only controls.
  - **Fail**: Missing `alt` attribute (forces screen readers to read raw filenames like `img_49281.webp`), redundant `alt="image of chart"`, or non-empty `alt` on decorative flourish SVGs.
- **Test Method**: Automated (`axe-core` detects missing `alt` and unnamed SVGs) + Manual (verify semantic accuracy and conciseness of alternative text).
- **Failure Mode**: Screen reader users hear raw URLs/filenames or miss critical status icons and chart data entirely.

### Guideline 1.2 — Time-based Media

#### 1.2.1 Audio-only and Video-only (Prerecorded) (Level A)
- **Normative Requirement & Threshold**: Prerecorded audio-only media (podcasts, voice notes) provides a synchronized or linked full text transcript; prerecorded video-only media (silent product demos, animations) provides either a text transcript or an audio track describing all visual information.
- **Pass vs. Fail Pattern**:
  - **Pass**: `<audio controls src="briefing.mp3"></audio><details><summary>Read full transcript</summary><p>...</p></details>`.
  - **Fail**: Embedding a silent product walkthrough `<video>` with no accompanying text description or audio narration.
- **Test Method**: Manual (inspect every `<audio>` and silent `<video>` asset for equivalent text or audio alternative).
- **Failure Mode**: Deaf users cannot access podcast audio; blind users cannot interpret silent video tutorials.

#### 1.2.2 Captions (Prerecorded) (Level A)
- **Normative Requirement & Threshold**: Synchronized captions (WebVTT/SRT) are provided for all prerecorded audio content in synchronized media, including spoken dialogue, speaker identification, and meaningful non-speech sound effects (`[alarm chimes]`, `[applause]`).
- **Pass vs. Fail Pattern**:
  - **Pass**: `<video controls><source src="demo.mp4" type="video/mp4"><track kind="captions" src="demo.en.vtt" srclang="en" label="English" default></video>`.
  - **Fail**: Relying on unreviewed auto-generated captions with mangled technical terms or omitting non-speech audio cues.
- **Test Method**: Manual (play media with audio muted and verify caption accuracy, timing sync, and sound-effect coverage).
- **Failure Mode**: Deaf and hard-of-hearing users lose spoken instructions and contextual audio cues.

#### 1.2.3 Audio Description or Media Alternative (Prerecorded) (Level A)
- **Normative Requirement & Threshold**: Prerecorded synchronized video provides either an audio description track narrating essential visual details not spoken in the main soundtrack, or a complete descriptive text transcript (media alternative for time-based media).
- **Pass vs. Fail Pattern**:
  - **Pass**: Video player provides `<track kind="descriptions" src="demo-desc.vtt" srclang="en">` or an adjacent full descriptive screenplay transcript covering visual actions and on-screen text.
  - **Fail**: Video displays critical on-screen code, URLs, or diagram changes without narrating them or providing a descriptive transcript.
- **Test Method**: Manual (listen to video with eyes closed and verify zero essential visual information is omitted).
- **Failure Mode**: Blind users miss silent on-screen callouts, UI clicks, and visual transitions.

#### 1.2.4 Captions (Live) (Level AA)
- **Normative Requirement & Threshold**: Real-time synchronized captions are provided for all live audio content in synchronized media (webinars, livestreams, town halls, live support broadcasts).
- **Pass vs. Fail Pattern**:
  - **Pass**: Integrating live CART (Communication Access Realtime Translation) or low-latency live WebVTT caption streams into the player UI with user-toggleable CC controls.
  - **Fail**: Streaming a live product launch or webinar without real-time captions.
- **Test Method**: Manual (verify live caption feed renders within acceptable latency and remains readable during live broadcasts).
- **Failure Mode**: Deaf and hard-of-hearing attendees are excluded from live announcements and interactive Q&A.

#### 1.2.5 Audio Description (Prerecorded) (Level AA)
- **Normative Requirement & Threshold**: Prerecorded synchronized video provides a dedicated audio description track (either mixed into natural pauses or selectable as an alternate audio track) whenever essential visual content is not conveyed by the primary audio track. Unlike `1.2.3`, a text transcript alone does NOT satisfy `1.2.5`.
- **Pass vs. Fail Pattern**:
  - **Pass**: Video player exposes an "Audio Description" toggle switching to an AD-mixed audio stream (`demo-ad.mp4` or HLS alternate audio track) or scripts narration so all visual information is inherently spoken.
  - **Fail**: Providing only a text transcript for a visually driven tutorial video while claiming AA conformance.
- **Test Method**: Manual (verify AD audio track availability and synchronization on all prerecorded videos containing unspoken visual information).
- **Failure Mode**: Blind users watching synchronized video cannot follow visual demonstrations in real time.

### Guideline 1.3 — Adaptable

#### 1.3.1 Info and Relationships (Level A)
- **Normative Requirement & Threshold**: Information, structure, and relationships conveyed visually (headings, lists, tables, form field labels, grouped radio buttons, required markers) MUST be programmatically determinable in the DOM/Accessibility Tree.
- **Pass vs. Fail Pattern**:
  - **Pass**: Real `<h1>`–`<h6>` hierarchy, `<label for="email">`, `<fieldset><legend>Billing frequency</legend>...</fieldset>`, `<table><thead><tr><th scope="col">Plan</th></tr></thead>...</table>`.
  - **Fail**: Styling `<div class="heading-xl">` instead of `<h2>`, using `placeholder` instead of `<label>`, or building data tables out of nested flexbox `<div>`s without table semantics.
- **Test Method**: Automated (`axe-core` catches unlabeled inputs, invalid list nesting, orphaned table headers) + Manual (inspect Accessibility Tree and disable CSS to verify structural hierarchy).
- **Failure Mode**: Screen readers flatten the page into undifferentiated text, breaking heading navigation, table cell-header announcement, and form field association.

#### 1.3.2 Meaningful Sequence (Level A)
- **Normative Requirement & Threshold**: When the reading order affects meaning, the DOM source order MUST match the logical visual presentation sequence.
- **Pass vs. Fail Pattern**:
  - **Pass**: DOM order matches top-to-bottom, left-to-right (or RTL) logical reading flow; CSS Grid/Flexbox is used for layout alignment without scrambling source order.
  - **Fail**: Using `flex-direction: row-reverse` or CSS `order: -1` to visually place a primary CTA or heading before content that precedes it in the DOM.
- **Test Method**: Manual (linearize page by disabling CSS or stepping through with a screen reader in browse mode).
- **Failure Mode**: Screen reader and keyboard users encounter answers before questions, footers before main content, or scrambled multi-column cards.

#### 1.3.3 Sensory Characteristics (Level A)
- **Normative Requirement & Threshold**: Instructions for understanding and operating content MUST NOT rely solely on sensory characteristics such as shape, color, size, visual location, orientation, or sound.
- **Pass vs. Fail Pattern**:
  - **Pass**: "Select the **Continue** button (green arrow on the right) to proceed."
  - **Fail**: "Click the round green button on the right" or "Proceed when you hear the chime."
- **Test Method**: Manual (review all instructional microcopy, onboarding tooltips, and help text).
- **Failure Mode**: Blind users, color-blind users, and users on responsive mobile layouts (where "on the right" stacks vertically) cannot locate referenced controls.

#### 1.3.4 Orientation (Level AA)
- **Normative Requirement & Threshold**: Content MUST NOT restrict its view and operation to a single display orientation (portrait or landscape) unless a specific display orientation is strictly essential (such as a piano keyboard or bank check capture).
- **Pass vs. Fail Pattern**:
  - **Pass**: Responsive CSS layouts adapting cleanly to both `orientation: portrait` and `orientation: landscape` without JavaScript `screen.orientation.lock()` or "Please rotate your device" overlays.
  - **Fail**: Displaying a blocking modal demanding portrait mode on tablets mounted in landscape orientation on wheelchair arms.
- **Test Method**: Manual (rotate mobile/tablet viewport between portrait and landscape in DevTools and physical devices).
- **Failure Mode**: Users with fixed-mount devices (wheelchair mounts, desktop monitors) are completely locked out of the application.

#### 1.3.5 Identify Input Purpose (Level AA)
- **Normative Requirement & Threshold**: Every form input collecting personal data about the user (name, email, street address, postal code, credit card, telephone, password, one-time code) MUST declare its programmatic purpose via standard HTML `autocomplete` tokens (W3C WCAG Input Purposes list).
- **Pass vs. Fail Pattern**:
  - **Pass**: `<input type="email" name="email" autocomplete="email">`, `<input type="text" name="postal" autocomplete="postal-code">`, `<input type="password" autocomplete="current-password">`.
  - **Fail**: Omitting `autocomplete` or setting `autocomplete="off"` on standard profile/checkout/login fields.
- **Test Method**: Automated (partial via `axe-core` `autocomplete-valid`) + Manual (verify correct token mapping on all personal-data inputs).
- **Failure Mode**: Users with cognitive/motor disabilities and browser/AT autofill extensions cannot automatically populate or attach personalized icons to personal form fields.

### Guideline 1.4 — Distinguishable

#### 1.4.1 Use of Color (Level A)
- **Normative Requirement & Threshold**: Color MUST NOT be used as the sole visual means of conveying information, indicating an action, prompting a response, or distinguishing a visual element. Inline links without underlines require BOTH `>= 3.0:1` contrast against surrounding body text AND a non-color visual cue on hover/focus (best practice: keep underlines visible by default).
- **Pass vs. Fail Pattern**:
  - **Pass**: Error inputs combine red border + error icon + explicit error text; chart series pair distinct hues with unique dash patterns/markers and direct data labels; inline links retain `text-decoration: underline`.
  - **Fail**: Indicating required fields solely with red label text, showing stock status solely via red/green dots without text/icons, or removing link underlines with `< 3:1` link-to-body contrast.
- **Test Method**: Manual (simulate grayscale and deuteranopia/protanopia in browser DevTools Rendering panel).
- **Failure Mode**: Color-blind users (~8% of males) and users in monochrome/Forced Colors displays cannot distinguish errors, active states, or inline links.

#### 1.4.2 Audio Control (Level A)
- **Normative Requirement & Threshold**: If any audio plays automatically for more than `3 seconds`, either a mechanism is available to pause/stop the audio, or an independent volume control (separate from system volume) is immediately accessible at the top of the DOM.
- **Pass vs. Fail Pattern**:
  - **Pass**: Never auto-play audio; if media auto-plays visually, default to `muted` (`<video autoplay muted playsinline>`) with an accessible pause/mute toggle.
  - **Fail**: Auto-playing background music or hero video with sound enabled for > 3 seconds without a prominent stop/mute button.
- **Test Method**: Manual (load page fresh with audio on and verify no unrequested audio exceeds 3 seconds).
- **Failure Mode**: Auto-playing audio drowns out screen reader speech synthesis, preventing blind users from finding the stop button.

#### 1.4.3 Contrast (Minimum) (Level AA)
- **Normative Requirement & Threshold**: Visual presentation of text and images of text MUST achieve a minimum WCAG 2.2 relative luminance contrast ratio of **`4.5:1`** for normal text and **`3.0:1`** for large text (`>= 18pt` / `24px` regular, or `>= 14pt` / `18.66px` bold). Incidental/disabled controls and pure logotypes are exempt.
- **Pass vs. Fail Pattern**:
  - **Pass**: Body text `#1F2937` on `#FFFFFF` (`14.7:1`); secondary text `#52525B` on `#FFFFFF` (`7.7:1`); verified via `python -B skills/visual-foundations-semiotics/scripts/check_color_contrast.py`.
  - **Fail**: Placeholder or muted helper text `#9CA3AF` on `#FFFFFF` (`2.54:1` — fails `4.5:1`), or white text over bright hero photography without a dark scrim.
- **Test Method**: Automated (`axe-core` for solid backgrounds; `check_color_contrast.py` for token verification) + Manual (sample text over gradients, images, and hover/focus states).
- **Failure Mode**: Low-vision users, aging eyes, and users in bright outdoor sunlight cannot read body text, placeholders, or labels.

#### 1.4.4 Resize Text (Level AA)
- **Normative Requirement & Threshold**: Except for captions and images of text, text MUST be resizable up to **`200%`** without assistive technology and without loss of content or functionality (no clipped text, overlapping controls, or truncated labels).
- **Pass vs. Fail Pattern**:
  - **Pass**: Typography sized in `rem` units; containers use `min-height` instead of fixed `height`; flex/grid items allow `flex-wrap: wrap`; `<meta name="viewport" content="width=device-width, initial-scale=1">` (never `maximum-scale=1` or `user-scalable=no`).
  - **Fail**: Fixed `height: 40px; overflow: hidden;` on buttons or cards causing 200% text to clip or collide with adjacent elements.
- **Test Method**: Manual (set browser default font size to `32px` or Firefox "Zoom Text Only" to `200%` and inspect every component and layout).
- **Failure Mode**: Low-vision users who enlarge OS/browser base fonts encounter illegible overlapping text and unreachable buttons.

#### 1.4.5 Images of Text (Level AA)
- **Normative Requirement & Threshold**: Use real HTML text styled with CSS rather than rasterized images of text, except when the visual presentation is customizable or strictly essential (such as brand logotypes).
- **Pass vs. Fail Pattern**:
  - **Pass**: Styled webfont headline `<h1>` positioned over a responsive `<picture>` background with a verified contrast scrim.
  - **Fail**: Exporting promotional banners, pricing tables, or CTA buttons as PNG/JPEG graphics containing baked-in text.
- **Test Method**: Manual (attempt to select text across banners, hero sections, and marketing cards).
- **Failure Mode**: Text pixelates at high zoom, ignores user font/color overrides, fails `1.4.12` text spacing, and cannot be translated or resized cleanly.

#### 1.4.10 Reflow (Level AA)
- **Normative Requirement & Threshold**: Content MUST reflow without loss of information or functionality and without requiring two-dimensional scrolling at **`320 CSS px` width** (equivalent to `1280px` viewport at `400%` browser zoom) for vertical-scrolling content, or **`256 CSS px` height** for horizontal-scrolling content. Only 2D-essential content (data tables, maps, diagrams, complex toolbars) may scroll horizontally within its own container.
- **Pass vs. Fail Pattern**:
  - **Pass**: Fluid CSS Grid/Flexbox (`grid-template-columns: repeat(auto-fit, minmax(min(100%, 280px), 1fr))`), wrapping toolbars, and sticky headers that collapse or unstick below `600px` height/width.
  - **Fail**: Fixed-width containers (`min-width: 1024px`), non-wrapping horizontal navbars, or oversized fixed headers consuming > 50% of viewport height at 400% zoom.
- **Test Method**: Manual (set DevTools viewport to `1280x1024` at `400%` zoom, or `320x256` CSS px, and verify `document.documentElement.scrollWidth <= window.innerWidth`).
- **Failure Mode**: Low-vision users zooming to 400% must endlessly scroll horizontally back and forth to read every single line of text.

#### 1.4.11 Non-text Contrast (Level AA)
- **Normative Requirement & Threshold**: Visual presentation of **UI Component boundaries/states** (input borders, checkboxes, radio rings, toggle tracks, focus indicators, slider thumbs) and **Graphical Objects** (meaningful icons, chart bars/lines) MUST achieve at least **`3.0:1`** contrast against adjacent colors.
- **Pass vs. Fail Pattern**:
  - **Pass**: Text input border `#767676` on `#FFFFFF` (`4.54:1 >= 3.0:1`); checked switch fill `#0F62FE` on `#FFFFFF` (`4.56:1`); focus outline `#005FCC` on `#FFFFFF` (`6.0:1`).
  - **Fail**: Subtle light-gray input border `#D1D5DB` on `#FFFFFF` (`1.47:1` — fails `3.0:1` unless the input background itself has `>= 3.0:1` contrast with the page background).
- **Test Method**: Manual + `check_color_contrast.py` (automated tools generally cannot measure border/icon/chart contrast reliably).
- **Failure Mode**: Low-vision users cannot locate form input boundaries, tell whether a checkbox is checked, or see which control currently holds focus.

#### 1.4.12 Text Spacing (Level AA)
- **Normative Requirement & Threshold**: No loss of content or functionality occurs when users override CSS typography spacing to at least:
  - `line-height`: `>= 1.5` times font size
  - Paragraph spacing (`margin-bottom`): `>= 2` times font size
  - `letter-spacing`: `>= 0.12` times font size
  - `word-spacing`: `>= 0.16` times font size
- **Pass vs. Fail Pattern**:
  - **Pass**: Containers grow vertically with content (`height: auto; min-height: 2.75rem;`), avoiding `white-space: nowrap` and `overflow: hidden` on multi-word text containers.
  - **Fail**: Fixed-height cards, pills, or table cells that clip lines or hide text behind `text-overflow: ellipsis` with no full-text access when spacing expands.
- **Test Method**: Manual (inject the WCAG 1.4.12 bookmarklet/stylesheet in DevTools and inspect all views for truncation or overlap).
- **Failure Mode**: Users with dyslexia or low vision applying custom reading stylesheets lose clipped labels, buttons, and paragraph lines.

#### 1.4.13 Content on Hover or Focus (Level AA)
- **Normative Requirement & Threshold**: Additional content triggered by pointer hover or keyboard focus (tooltips, hover cards, flyout submenus) MUST be:
  1. **Dismissible**: Closable via `Escape` without moving pointer or keyboard focus (unless reporting an input error or not obscuring other content).
  2. **Hoverable**: Pointer can move from the trigger onto the popup content without the popup disappearing.
  3. **Persistent**: Remains visible until hover/focus leaves, user dismisses it, or the information is no longer valid (no auto-dismiss timeout).
- **Pass vs. Fail Pattern**:
  - **Pass**: Tooltip closes on `Escape`, bridges the hover gap between trigger and popup so moving the mouse over the tooltip keeps it open, and never auto-hides while hovered/focused.
  - **Fail**: CSS-only `:hover` tooltip that vanishes when the pointer moves toward it, cannot be dismissed with `Escape`, or obscures adjacent text for screen magnifier users.
- **Test Method**: Manual (trigger with mouse and keyboard, press `Escape`, and sweep mouse cursor onto the popup).
- **Failure Mode**: Screen magnifier users cannot read magnified tooltips because moving the magnified viewport onto the tooltip dismisses it; keyboard users cannot clear popups covering underlying text.

---

## Principle 2 — Operable (20 Success Criteria)

User interface components and navigation must be operable across keyboard, pointer, voice, and switch modalities.

### Guideline 2.1 — Keyboard Accessible

#### 2.1.1 Keyboard (Level A)
- **Normative Requirement & Threshold**: All functionality of the content is operable through a keyboard interface without requiring specific timings for individual keystrokes (except where the underlying function depends on the path of user movement, such as freehand drawing).
- **Pass vs. Fail Pattern**:
  - **Pass**: Every interactive action uses `<button>`, `<a href>`, `<input>`, or a full APG widget with `tabindex="0"` and `keydown` handlers for `Enter`/`Space`/arrows.
  - **Fail**: `<div onClick={openMenu}>Menu</div>` with no `tabindex` or keyboard handler, or actions accessible exclusively via mouse `onMouseEnter` or double-click.
- **Test Method**: Manual (unplug mouse and complete every user flow using only `Tab`, `Shift+Tab`, `Enter`, `Space`, `Escape`, and arrow keys).
- **Failure Mode**: Keyboard-only users, blind screen reader users, and switch/voice-control users are completely blocked from triggering actions.

#### 2.1.2 No Keyboard Trap (Level A)
- **Normative Requirement & Threshold**: If keyboard focus can be moved to a component using a keyboard interface, then focus can be moved away from that component using only a keyboard interface (`Tab`, `Shift+Tab`, or `Escape`), and if non-standard keys are required, the user is advised how to exit.
- **Pass vs. Fail Pattern**:
  - **Pass**: Modal dialogs intentionally confine `Tab` inside the modal while open, AND always allow immediate exit via `Escape` or a visible Close button, restoring focus cleanly. Rich-text editors document exit shortcuts (for example, `Escape` then `Tab`).
  - **Fail**: Embedded third-party widgets, datepickers, or infinite-loop custom `keydown` handlers that capture `Tab` with no keyboard escape route.
- **Test Method**: Manual (`Tab` and `Shift+Tab` through the entire page, including iframes, modals, editors, and carousels).
- **Failure Mode**: Keyboard users become permanently stranded inside a widget and must reload or close the browser tab.

#### 2.1.4 Character Key Shortcuts (Level A)
- **Normative Requirement & Threshold**: If a keyboard shortcut is implemented using only letter, punctuation, number, or symbol characters (no `Ctrl`/`Alt`/`Meta` modifier), at least one of the following MUST be true:
  1. **Turn off**: A mechanism exists to disable the shortcut.
  2. **Remap**: A mechanism exists to remap it to include a non-printable modifier key (`Ctrl`, `Alt`).
  3. **Active only on focus**: The shortcut is active only when that specific component holds focus.
- **Pass vs. Fail Pattern**:
  - **Pass**: Single-key shortcuts (such as `j`/`k` navigation or `c` compose) can be disabled in User Settings, OR require `Ctrl+K` / `Alt+C`.
  - **Fail**: Global `keydown` listener firing destructive actions on `d` or `x` with no way to disable or remap.
- **Test Method**: Manual (inspect global `keydown` listeners and test dictating common words while focus is on the document body).
- **Failure Mode**: Speech-recognition users (Dragon NaturallySpeaking, Voice Control) accidentally trigger dozens of unintended commands while speaking normal sentences.

### Guideline 2.2 — Enough Time

#### 2.2.1 Timing Adjustable (Level A)
- **Normative Requirement & Threshold**: For any time limit set by the content (session timeout, checkout timer, quiz countdown), users MUST be able to either **turn off** the limit, **adjust** it up to `10x` default, or **extend** it via a warning presented at least `20 seconds` before expiration allowing extension at least `10 times` with a simple action (e.g., pressing `Space`). Real-time auctions and essential > 20-hour limits are exempt.
- **Pass vs. Fail Pattern**:
  - **Pass**: Session timeout modal appears `>= 60 seconds` before expiry, announces via `role="alertdialog"`, and lets the user press `Enter` on "Extend session by 30 minutes" up to 10 times.
  - **Fail**: Silent 5-minute session expiration that wipes an in-progress form with zero warning or extension option.
- **Test Method**: Manual (inspect auth/checkout timeout timers and trigger expiration warning flow).
- **Failure Mode**: Users with motor, cognitive, or screen-reader navigation overhead lose unsaved work mid-task.

#### 2.2.2 Pause, Stop, Hide (Level A)
- **Normative Requirement & Threshold**: For any moving, blinking, or scrolling information that starts automatically, lasts more than `5 seconds`, and is presented in parallel with other content (auto-advancing carousels, marquee tickers, background videos), provide a mechanism to **pause, stop, or hide** it. For auto-updating content (live feeds, stock tickers), provide a mechanism to pause/stop/hide or control update frequency.
- **Pass vs. Fail Pattern**:
  - **Pass**: Auto-advancing carousel includes a visible keyboard-operable Pause/Play button, pauses on hover/focus, and disables auto-advance under `@media (prefers-reduced-motion: reduce)`.
  - **Fail**: Continuously looping hero video or auto-rotating testimonial slider with no pause control.
- **Test Method**: Manual (observe page for > 5 seconds and check every animated/auto-updating element for an accessible pause/stop control).
- **Failure Mode**: Users with ADHD, vestibular disorders, or low-vision reading pace cannot read surrounding text due to relentless peripheral motion.

### Guideline 2.3 — Seizures and Physical Reactions

#### 2.3.1 Three Flashes or Below Threshold (Level A)
- **Normative Requirement & Threshold**: Web pages MUST NOT contain anything that flashes more than **`3 times in any 1-second period`**, or the flash stays strictly below the general flash and red flash thresholds (<= 25% of any `10°` visual field).
- **Pass vs. Fail Pattern**:
  - **Pass**: Smooth CSS transitions (`>= 200ms`), subtle skeleton shimmers (`<= 1 Hz` low-contrast opacity pulse), and zero rapid strobe animations or high-contrast red flashes.
  - **Fail**: Rapidly blinking notification badges, strobe video effects, or high-frequency loading flickers exceeding 3 Hz.
- **Test Method**: Manual (inspect all CSS `@keyframes`, Lottie animations, GIFs, and videos; verify borderline video with PEAT/Photosensitive Epilepsy Analysis Tool).
- **Failure Mode**: Can trigger photosensitive epileptic seizures or severe migraines.

### Guideline 2.4 — Navigable

#### 2.4.1 Bypass Blocks (Level A)
- **Normative Requirement & Threshold**: A mechanism is available to bypass blocks of content repeated across multiple pages (global header, mega-menu, sidebar).
- **Pass vs. Fail Pattern**:
  - **Pass**: First focusable element in `<body>` is `<a class="skip-link" href="#main-content">Skip to main content</a>` (visually revealed on `:focus`), targeting `<main id="main-content" tabindex="-1">`, paired with proper HTML5 landmarks (`<header>`, `<nav>`, `<main>`, `<footer>`).
  - **Fail**: Forcing keyboard users to `Tab` through 40+ navigation links on every page load with no skip link.
- **Test Method**: Automated (checks landmark presence) + Manual (press `Tab` immediately on page load, activate skip link, verify focus lands on `<main>` and next `Tab` enters main content).
- **Failure Mode**: Keyboard and switch users suffer severe repetitive strain navigating repeated global headers on every route change.

#### 2.4.2 Page Titled (Level A)
- **Normative Requirement & Threshold**: Every web page and SPA route has a unique, descriptive `<title>` identifying the specific topic or purpose (front-loading unique context before the brand name).
- **Pass vs. Fail Pattern**:
  - **Pass**: `<title>Billing Settings — Acme Cloud</title>`; SPA router updates `document.title` on every client-side navigation.
  - **Fail**: Static `<title>Acme Cloud</title>` across all routes, or empty `<title></title>`.
- **Test Method**: Automated (`axe-core` `document-title`) + Manual (navigate across SPA views and verify `document.title` updates uniquely and meaningfully).
- **Failure Mode**: Screen reader users cannot tell which browser tab or SPA view they just opened.

#### 2.4.3 Focus Order (Level A)
- **Normative Requirement & Threshold**: If a page can be navigated sequentially and the navigation sequence affects meaning or operation, focusable components receive focus in an order that preserves meaning and operability.
- **Pass vs. Fail Pattern**:
  - **Pass**: Natural DOM order (`tabindex="0"` or native elements); opening a modal moves focus inside the modal; closing a modal restores focus to the trigger button.
  - **Fail**: Using positive `tabindex="1"`, `tabindex="2"` (which hijacks global tab order), or leaving focus behind an open modal/drawer.
- **Test Method**: Automated (`axe-core` flags `tabindex > 0`) + Manual (tab through the entire page and every overlay/drawer/accordion state).
- **Failure Mode**: Focus jumps erratically across unrelated columns or vanishes into hidden background elements behind modals.

#### 2.4.4 Link Purpose (In Context) (Level A)
- **Normative Requirement & Threshold**: The purpose of each link can be determined from the link text alone, or from the link text together with its programmatically determined link context (same `<p>`, `<li>`, `<td>` + `<th>`, or `aria-describedby` / `aria-labelledby`).
- **Pass vs. Fail Pattern**:
  - **Pass**: `<a href="/plans/pro">Compare Pro Plan features</a>` or `<a href="/invoice/84" aria-label="Download PDF for Invoice #84">Download PDF</a>`.
  - **Fail**: Repeating ambiguous `<a href="...">Learn more</a>` or `<a href="...">Click here</a>` inside standalone card divs with no programmatic association to the card heading.
- **Test Method**: Manual (open screen reader Elements/Links List and verify every link is distinguishable out of visual context).
- **Failure Mode**: Screen reader users scanning a page by links hear twenty identical "Read more" entries with zero indication of destination.

#### 2.4.5 Multiple Ways (Level AA)
- **Normative Requirement & Threshold**: More than one way is available to locate a web page within a set of web pages (for example: primary navigation + site search, or primary navigation + sitemap/breadcrumbs), except where the page is a step in a linear process (like checkout).
- **Pass vs. Fail Pattern**:
  - **Pass**: Global navigation menu paired with an accessible site search bar (`<search>`) and footer sitemap/breadcrumbs.
  - **Fail**: Deep multi-page documentation or SaaS portal offering only a single nested navigation tree with no search or sitemap.
- **Test Method**: Manual (confirm at least two independent discovery mechanisms exist across the site architecture).
- **Failure Mode**: Users with cognitive or motor disabilities who struggle with deep hierarchical menus have no direct search or overview alternative.

#### 2.4.6 Headings and Labels (Level AA)
- **Normative Requirement & Threshold**: Headings (`<h1>`–`<h6>`) and form/control labels MUST clearly describe the topic or purpose of their associated section or input.
- **Pass vs. Fail Pattern**:
  - **Pass**: Clear, specific labels (`Work email address`, `Card expiration date (MM/YY)`) and descriptive section headings (`Shipping address`, `Order summary`).
  - **Fail**: Vague headings (`Section 1`, `More Info`) or ambiguous form labels (`Value`, `Field A`).
- **Test Method**: Manual (review heading outline and every form label for semantic clarity).
- **Failure Mode**: Screen reader users jumping by headings (`H` key) or navigating form controls cannot determine what content or input is expected.

#### 2.4.7 Focus Visible (Level AA)
- **Normative Requirement & Threshold**: Any keyboard-operable user interface has a mode of operation where the keyboard focus indicator is clearly visible on every focusable control.
- **Pass vs. Fail Pattern**:
  - **Pass**: `:focus-visible { outline: 2px solid var(--color-focus-ring); outline-offset: 2px; }` achieving `>= 3.0:1` contrast (per `1.4.11`), preserved under `forced-colors: active`.
  - **Fail**: Global CSS reset `*:focus { outline: none; }` without a high-contrast replacement indicator.
- **Test Method**: Manual (`Tab` through every interactive element on the page and verify a clear, high-contrast focus ring is always visible).
- **Failure Mode**: Sighted keyboard users completely lose track of where they are on the page.

#### 2.4.11 Focus Not Obscured (Minimum) (Level AA — NEW in WCAG 2.2)
- **Normative Requirement & Threshold**: When a user interface component receives keyboard focus, the component is **NOT entirely hidden** due to author-created content (sticky headers, fixed footers, cookie banners, floating chat widgets, sidebars). At least part of the focused element MUST remain visible (best practice: 100% visible, aligning with AAA `2.4.12`).
- **Pass vs. Fail Pattern**:
  - **Pass**: Apply `scroll-padding-top` / `scroll-padding-bottom` on `html` matching sticky header/footer heights (plus buffer), make cookie banners non-blocking or modal with proper focus trap, and ensure floating widgets never sit over tabbable controls.
  - **Fail**: Pressing `Shift+Tab` scrolls upward so the focused button slides completely underneath a `position: fixed; top: 0; height: 72px;` header.
- **Test Method**: Manual (`Tab` forward and `Shift+Tab` backward across the entire page at desktop and `320px` reflow widths while sticky headers/footers/cookie banners are active).
- **Failure Mode**: Sighted keyboard users cannot see the focused button or link because fixed chrome completely covers it. *(See Deep Engineering Spotlight below.)*

### Guideline 2.5 — Input Modalities

#### 2.5.1 Pointer Gestures (Level A)
- **Normative Requirement & Threshold**: All functionality using multipoint gestures (pinch-to-zoom, two-finger rotate) or path-based gestures (swiping a carousel, drawing a pattern) can also be operated with a **single pointer without a path-based gesture** (simple tap/click), unless multipoint/path input is strictly essential.
- **Pass vs. Fail Pattern**:
  - **Pass**: Map provides `+` / `-` zoom buttons alongside pinch-zoom; swipeable carousel provides `Previous` / `Next` click buttons.
  - **Fail**: Image viewer or carousel operable solely via horizontal touch swipe or two-finger pinch.
- **Test Method**: Manual (verify every gesture-driven widget has single-click button equivalents).
- **Failure Mode**: Users with tremors, head-pointers, eye-gaze systems, or single-finger motor limitations cannot perform multipoint or swipe gestures.

#### 2.5.2 Pointer Cancellation (Level A)
- **Normative Requirement & Threshold**: For functionality operated using a single pointer, at least one of the following is true:
  1. **No Down-Event**: The down-event (`mousedown`/`pointerdown`) does NOT execute the function.
  2. **Abort or Undo**: Completion is on the up-event (`click`/`pointerup`) and users can abort by moving the pointer off the target before release, or undo immediately.
  3. **Up Reversal**: Up-event reverses the down-event outcome.
  4. **Essential**: Down-event execution is strictly essential (such as a piano key).
- **Pass vs. Fail Pattern**:
  - **Pass**: Use standard `click` event handlers so users who press down accidentally can slide off the button before releasing to cancel.
  - **Fail**: Binding destructive actions or navigation directly to `onMouseDown` / `onPointerDown` / `onTouchStart`.
- **Test Method**: Manual (press and hold pointer on controls, drag pointer off the control, release, and confirm no action fires).
- **Failure Mode**: Users with motor tremors who accidentally touch a button cannot cancel the press before triggering an unintended action.

#### 2.5.3 Label in Name (Level A)
- **Normative Requirement & Threshold**: For UI components with visible text labels (or images of text), the programmatic **Accessible Name** MUST contain the exact visible text string (ideally starting with the visible text verbatim).
- **Pass vs. Fail Pattern**:
  - **Pass**: Visible text `Save`, programmatic name `Save` or `Save draft changes` (`<button aria-label="Save draft changes">Save</button>` — starts with visible text).
  - **Fail**: Visible text `Submit`, programmatic `<button aria-label="Send form">Submit</button>` (mismatched string breaks voice commands).
- **Test Method**: Automated (partial via `axe-core` `label-content-name-mismatch`) + Manual (compare visible label text against DevTools Accessibility Tree computed name).
- **Failure Mode**: Speech-input users saying "Click Submit" receive zero response because the accessibility tree exposes "Send form" instead.

#### 2.5.4 Motion Actuation (Level A)
- **Normative Requirement & Threshold**: Functionality triggered by device motion (shake-to-undo, tilt-to-scroll) or user motion (camera gestures) MUST also be operable via standard UI components, AND users MUST be able to disable motion actuation to prevent accidental triggers.
- **Pass vs. Fail Pattern**:
  - **Pass**: Shake-to-undo is paired with a visible `Undo` button and a Settings toggle "Disable shake gestures."
  - **Fail**: Triggering undo or refreshing a feed exclusively via accelerometer shake with no opt-out.
- **Test Method**: Manual (audit any `DeviceMotionEvent` / `DeviceOrientationEvent` listeners for UI parity and disable switch).
- **Failure Mode**: Users with tremors accidentally trigger shake-to-undo constantly; users with mounted devices cannot shake them at all.

#### 2.5.7 Dragging Movements (Level AA — NEW in WCAG 2.2)
- **Normative Requirement & Threshold**: All functionality that uses a dragging movement for operation (Kanban card reordering, sortable lists, range sliders, map panning, file dropzones) MUST be achievable by a **single pointer without dragging** (simple clicks/taps), unless dragging is strictly essential.
- **Pass vs. Fail Pattern**:
  - **Pass**: Sortable list items expose "Move Up" / "Move Down" buttons or a "Move to column..." menu; range sliders allow clicking anywhere along the track or clicking `-`/`+` stepper buttons; file dropzones include a standard `<input type="file">` button.
  - **Fail**: Drag-and-drop Kanban board or sortable list where holding mouse button down while moving is the only way to reorder items.
- **Test Method**: Manual (attempt to perform every drag/reorder/resize/slider operation using only discrete single clicks).
- **Failure Mode**: Users with dexterity impairments, trackball/head-pointer devices, or touch-screen difficulties cannot maintain continuous press-and-drag pressure. *(See Deep Engineering Spotlight below.)*

#### 2.5.8 Target Size (Minimum) (Level AA — NEW in WCAG 2.2)
- **Normative Requirement & Threshold**: The interactive target size for pointer inputs MUST be at least **`24 x 24 CSS pixels`**, except when one of the following exceptions applies:
  1. **Spacing**: Undersized targets (`< 24px`) are positioned so a `24px`-diameter circle centered on the bounding box of each target does NOT intersect another target or another undersized target's `24px` circle.
  2. **Equivalent**: The exact same function is available via another control on the same page that meets `24 x 24 CSS px`.
  3. **Inline**: The target is inside a sentence or block of text (inline prose links).
  4. **User Agent Control**: Target size is determined natively by the browser and unmodified by the author.
  5. **Essential**: A specific smaller presentation is legally or functionally essential.
- **Pass vs. Fail Pattern**:
  - **Pass**: All buttons, icon buttons, pagination links, checkboxes, and close icons have `min-width: 24px; min-height: 24px;` (recommended ergonomic target: `44 x 44 CSS px` on coarse touch pointers via `@media (pointer: coarse)`).
  - **Fail**: Tightly packed `16 x 16px` icon toolbar buttons or `18px` pagination numbers with `2px` gaps (`18 + 2 = 20px < 24px` center-to-center).
- **Test Method**: Automated (partial via `axe-core` `target-size` rule) + Manual (measure bounding boxes and center-to-center spacing in DevTools).
- **Failure Mode**: Users with hand tremors, large fingers, or coarse touch screens repeatedly hit adjacent buttons by mistake. *(See Deep Engineering Spotlight below.)*

---

## Principle 3 — Understandable (13 Success Criteria)

Information and the operation of the user interface must be understandable and predictable.

### Guideline 3.1 — Readable

#### 3.1.1 Language of Page (Level A)
- **Normative Requirement & Threshold**: The default human language of every web page MUST be programmatically determinable via a valid BCP 47 `lang` attribute on the `<html>` element.
- **Pass vs. Fail Pattern**:
  - **Pass**: `<html lang="en">` or `<html lang="en-US">`.
  - **Fail**: `<html>` with no `lang` attribute, or invalid tag `<html lang="english">`.
- **Test Method**: Automated (`axe-core` `html-has-lang` and `html-lang-valid`).
- **Failure Mode**: Screen readers pronounce the entire page using the user's OS fallback accent/phonetics (e.g., reading English words with French or Portuguese pronunciation rules).

#### 3.1.2 Language of Parts (Level AA)
- **Normative Requirement & Threshold**: The human language of any passage, phrase, or quote that differs from the page's default language MUST be programmatically determinable via a `lang` attribute on the enclosing element (proper names, technical terms, and borrowed words in common vernacular are exempt).
- **Pass vs. Fail Pattern**:
  - **Pass**: `<p>The treaty clause reads <q lang="fr">liberté, égalité, fraternité</q>.</p>` and language switcher items `<a href="/es" lang="es">Español</a>`.
  - **Fail**: Displaying foreign-language quotes or language-switcher names without `lang`.
- **Test Method**: Manual (inspect multilingual copy, quotes, and locale pickers for accurate `lang` attributes).
- **Failure Mode**: Screen readers fail to switch voice synthesizers, rendering foreign phrases unintelligible.

### Guideline 3.2 — Predictable

#### 3.2.1 On Focus (Level A)
- **Normative Requirement & Threshold**: When any UI component receives keyboard focus, it MUST NOT initiate a **change of context** (navigating to a new URL, submitting a form, opening a modal, or unexpectedly moving focus elsewhere).
- **Pass vs. Fail Pattern**:
  - **Pass**: Focus reveals a visible focus ring or a non-focus-stealing tooltip; explicit activation (`Enter`/`Space`/`Click`) triggers navigation or modals.
  - **Fail**: `onFocus={() => window.open('/help')}` or opening a blocking modal the moment a user tabs onto an input field.
- **Test Method**: Manual (`Tab` through every interactive element and confirm zero unexpected navigations, submissions, or focus jumps).
- **Failure Mode**: Keyboard and screen reader users cannot traverse past a control without being forcibly redirected.

#### 3.2.2 On Input (Level A)
- **Normative Requirement & Threshold**: Changing the setting of any UI component (selecting a `<select>` option, checking a radio button, typing in a field) MUST NOT automatically cause a change of context unless the user has been explicitly advised of the behavior BEFORE using the component.
- **Pass vs. Fail Pattern**:
  - **Pass**: `<select>` country/language filter paired with an explicit `Apply` button, OR explicit preceding instruction ("Selecting a currency immediately reloads prices").
  - **Fail**: `<select onChange={(e) => location.href = e.target.value}>` which redirects immediately when a keyboard user presses `ArrowDown` to browse options.
- **Test Method**: Manual (change every `<select>`, radio, checkbox, and text input via keyboard and observe whether context shifts unannounced).
- **Failure Mode**: Keyboard users attempting to inspect `<select>` options with arrow keys trigger immediate unwanted page reloads on the first option.

#### 3.2.3 Consistent Navigation (Level AA)
- **Normative Requirement & Threshold**: Navigational mechanisms repeated across multiple pages within a site MUST occur in the **same relative order** each time they are repeated, unless the user explicitly initiates a change.
- **Pass vs. Fail Pattern**:
  - **Pass**: Global `<nav>` renders `Dashboard`, `Projects`, `Analytics`, `Settings` in identical order across all routes.
  - **Fail**: Reordering top-level navigation links dynamically based on page context or moving `Settings` from the end to the beginning on sub-pages.
- **Test Method**: Manual (compare DOM and visual order of repeated navbars, sidebars, and footers across at least 5 distinct routes).
- **Failure Mode**: Screen reader and cognitive-disability users who rely on spatial/sequential muscle memory become disoriented.

#### 3.2.4 Consistent Identification (Level AA)
- **Normative Requirement & Threshold**: Components having the **same functionality** across a set of pages MUST be identified consistently (identical visible labels, icons, and programmatic accessible names).
- **Pass vs. Fail Pattern**:
  - **Pass**: Every search submit button across the product uses the same icon and accessible name `"Search"`; every PDF download link uses `"Download PDF"`.
  - **Fail**: Naming the search button `"Find"` on the home page, `"Go"` on docs, and `"Search"` on settings, or using the same magnifying glass icon for both "Search" and "Zoom In".
- **Test Method**: Manual (audit recurring controls, icons, and `aria-label` strings across key templates).
- **Failure Mode**: Users with cognitive disabilities and screen reader users cannot recognize familiar actions across pages.

#### 3.2.6 Consistent Help (Level A — NEW in WCAG 2.2)
- **Normative Requirement & Threshold**: If a web page contains any of the following human/self-help mechanisms — **human contact details**, **human contact mechanism** (chat, phone, contact form), **self-help option** (FAQ, knowledge base), or **fully automated contact mechanism** (chatbot) — and they are repeated across multiple pages, they MUST occur in the **same relative order** to other page content on every page where they appear, unless the user initiates a change.
- **Pass vs. Fail Pattern**:
  - **Pass**: Placing the "Help & Support" link consistently as the last item in the global `<header>` and/or keeping the "Support" section consistently in Column 4 of the `<footer>` across all pages.
  - **Fail**: Putting the Help link in the header on Page A, moving it to the footer on Page B, and swapping its relative order with "Settings" on Page C.
- **Test Method**: Manual (inspect DOM order and visual position of all help/contact/chatbot mechanisms across representative pages in the same viewport).
- **Failure Mode**: Users with cognitive impairments who need assistance cannot reliably locate support when stuck on a difficult step. *(See Deep Engineering Spotlight below.)*

### Guideline 3.3 — Input Assistance

#### 3.3.1 Error Identification (Level A)
- **Normative Requirement & Threshold**: If an input error is automatically detected, the item in error MUST be identified and the error MUST be described to the user **in text** (programmatically linked to the field via `aria-invalid="true"` and `aria-describedby`).
- **Pass vs. Fail Pattern**:
  - **Pass**: `<input id="email" aria-invalid="true" aria-describedby="email-err"><p id="email-err" role="alert">Enter a valid email address.</p>`.
  - **Fail**: Highlighting a field solely with a red border, or showing a generic banner "Form has errors" without identifying which fields failed.
- **Test Method**: Manual (submit invalid/empty forms and verify text error messages, `aria-invalid="true"`, and screen reader announcement).
- **Failure Mode**: Blind and color-blind users cannot determine which field failed or why submission was blocked.

#### 3.3.2 Labels or Instructions (Level A)
- **Normative Requirement & Threshold**: Visible labels or instructions are provided whenever content requires user input (including required-field indicators and expected formats such as `MM/DD/YYYY` or password rules BEFORE submission).
- **Pass vs. Fail Pattern**:
  - **Pass**: Persistent visible `<label for="dob">Date of birth (MM/DD/YYYY)</label>` linked to `<input id="dob">`.
  - **Fail**: Using `placeholder="Date of birth"` as the sole label (disappears as soon as the user types).
- **Test Method**: Automated (detects missing programmatic labels) + Manual (verify labels remain persistently visible and format constraints are stated upfront).
- **Failure Mode**: Users with memory/cognitive impairments forget what a field expects once placeholder text vanishes on input.

#### 3.3.3 Error Suggestion (Level AA)
- **Normative Requirement & Threshold**: If an input error is automatically detected and suggestions for correction are known, the suggestions MUST be provided to the user in text (unless doing so would jeopardize security, such as hinting a password).
- **Pass vs. Fail Pattern**:
  - **Pass**: `"Invalid date. Enter a date in MM/DD/YYYY format, for example 04/15/2026."` or `"Password must include at least 12 characters and 1 number."`
  - **Fail**: `"Invalid input"` or `"Format error"` with zero actionable guidance.
- **Test Method**: Manual (trigger validation errors on every constrained field and verify specific corrective guidance).
- **Failure Mode**: Users repeatedly fail validation without knowing what syntax or constraint is required.

#### 3.3.4 Error Prevention (Legal, Financial, Data) (Level AA)
- **Normative Requirement & Threshold**: For pages causing **legal commitments**, **financial transactions**, modifying/deleting user-controllable data in storage systems, or submitting test responses, at least ONE of the following MUST be true:
  1. **Reversible**: Submissions can be undone/canceled.
  2. **Checked**: Entered data is checked for input errors and the user is given an opportunity to correct them.
  3. **Confirmed**: A review/confirmation step lets the user inspect, edit, and explicitly confirm all entered data before final submission.
- **Pass vs. Fail Pattern**:
  - **Pass**: Checkout review screen displaying shipping address, items, total cost, and "Edit" buttons prior to "Place Order"; destructive account deletion requiring explicit confirmation.
  - **Fail**: Single-click irreversible purchase or permanent database wipe with no confirmation or undo.
- **Test Method**: Manual (walk through every checkout, contract acceptance, and destructive delete flow).
- **Failure Mode**: Users with motor or cognitive disabilities suffer irreversible financial charges or permanent data loss from a single mistyped field or accidental click.

#### 3.3.7 Redundant Entry (Level A — NEW in WCAG 2.2)
- **Normative Requirement & Threshold**: Information previously entered by or provided to the user that is required to be entered again in the **same process** MUST be either **auto-populated** or **available for the user to select** (such as a "Same as shipping address" checkbox), unless re-entering the information is strictly essential (such as a memory game), required for security (password confirmation), or previously entered data is no longer valid.
- **Pass vs. Fail Pattern**:
  - **Pass**: Multi-step onboarding/checkout carries forward email, name, and shipping address to the billing step via a pre-selectable option or auto-populated fields; returning to an earlier step preserves all entered values.
  - **Fail**: Asking the user to manually re-type their full street address or phone number on Step 3 after they already entered it on Step 1.
- **Test Method**: Manual (complete every multi-step form/checkout/wizard and verify zero unassisted manual re-entry of already-supplied information).
- **Failure Mode**: Users with cognitive fatigue, memory impairments, or slow switch/voice typing face severe abandonment and transcription errors. *(See Deep Engineering Spotlight below.)*

#### 3.3.8 Accessible Authentication (Minimum) (Level AA — NEW in WCAG 2.2)
- **Normative Requirement & Threshold**: A **cognitive function test** (remembering a password, solving a puzzle, transcribing a 2FA code from memory, performing math) MUST NOT be required for any step in an authentication process unless at least one of the following is provided:
  1. **Alternative**: Another authentication method that does not rely on a cognitive function test (passkeys/WebAuthn, magic email links, OAuth SSO).
  2. **Mechanism**: A mechanism is available to assist the user in completing the cognitive function test — specifically allowing **copy/paste** and **password managers** (`autocomplete="username"`, `autocomplete="current-password"`, `autocomplete="one-time-code"`).
  3. **Object Recognition**: The cognitive test is recognizing common objects (e.g., selecting traffic lights — permitted at Level AA, banned at AAA `3.3.9`).
  4. **Personal Content**: Identifying non-text content the user themselves provided to the site.
- **Pass vs. Fail Pattern**:
  - **Pass**: Login form supports WebAuthn passkeys / magic link OR standard `<input type="password" autocomplete="current-password">` with paste fully enabled (no `onPaste={e => e.preventDefault()}`) and full browser password-manager compatibility.
  - **Fail**: Blocking paste (`onpaste="return false"`) in password or OTP fields, splitting 2FA inputs into 6 separate inputs that break pasting a 6-digit code, or requiring text-distortion CAPTCHAs with no accessible alternative.
- **Test Method**: Manual (test login, MFA, and password reset using a password manager autofill and clipboard copy/paste without typing a single character).
- **Failure Mode**: Users with dyslexia, dyscalculia, or memory disabilities are completely locked out of their accounts. *(See Deep Engineering Spotlight below.)*

---

## Principle 4 — Robust (2 Normative Success Criteria + `4.1.1` Retirement Note)

Content must be robust enough to be interpreted reliably by a wide variety of user agents, including assistive technologies.

### Guideline 4.1 — Compatible

#### 4.1.1 Parsing (OBSOLETE AND REMOVED in WCAG 2.2)
- **Status**: **Explicitly removed in WCAG 2.2** (always treated as automatically satisfied for WCAG 2.2 conformance, retained in numbering solely to prevent renumbering `4.1.2` and `4.1.3`).
- **Engineering Rationale**: Modern HTML5 parsing specifications define deterministic error-recovery rules implemented identically across all modern browsers; assistive technologies now read the browser's normalized Accessibility Tree rather than parsing raw HTML strings.
- **Residual Engineering Watchout**: Duplicate `id` attributes and malformed ARIA syntax still break accessibility when they corrupt `for`/`aria-labelledby`/`aria-describedby` references — those defects are now audited directly under **`1.3.1 Info and Relationships`** and **`4.1.2 Name, Role, Value`**.

#### 4.1.2 Name, Role, Value (Level A)
- **Normative Requirement & Threshold**: For all UI components (form controls, links, custom widgets), the **Name** (accessible label) and **Role** (semantic type) MUST be programmatically determinable; **States, Properties, and Values** set by the user (`checked`, `expanded`, `selected`, `pressed`, `value`) MUST be programmatically settable and announce changes to assistive technologies.
- **Pass vs. Fail Pattern**:
  - **Pass**: `<button type="button" aria-expanded="false" aria-controls="faq-1">Shipping times</button>` toggling `aria-expanded="true"` on click.
  - **Fail**: Custom toggle built from `<div class="switch active" onClick={toggle}></div>` with zero `role="switch"`, zero `aria-checked`, and zero accessible name.
- **Test Method**: Automated (`axe-core` catches invalid ARIA roles, missing required ARIA attributes, unnamed buttons) + Manual (inspect Accessibility Tree and toggle every state while listening to a screen reader).
- **Failure Mode**: Screen readers announce nothing or report a generic "clickable group" with no name, type, or on/off state.

#### 4.1.3 Status Messages (Level AA)
- **Normative Requirement & Threshold**: Status messages that appear without receiving focus (search result counts `"14 results found"`, cart badge updates `"Item added to cart"`, async save confirmations `"Draft saved"`, inline form validation summaries, loading spinners) MUST be programmatically determinable through ARIA live region roles (`role="status"`, `role="alert"`, `role="progressbar"`, or `aria-live="polite"`) so assistive technologies announce them automatically without stealing keyboard focus.
- **Pass vs. Fail Pattern**:
  - **Pass**: Pre-mounted `<div role="status" aria-live="polite" aria-atomic="true"></div>` into which `"3 filters applied, 18 products shown"` is injected dynamically.
  - **Fail**: Rendering a visual toast `<div class="toast">Saved!</div>` with no live region role, OR stealing focus onto a non-critical toast.
- **Test Method**: Manual (trigger async saves, filters, form errors, and cart updates while listening to NVDA/VoiceOver and confirming keyboard focus stays put).
- **Failure Mode**: Blind users receive zero confirmation that a filter updated the list, an item entered the cart, or a form save succeeded/failed.

---

## Deep Engineering Spotlight: All 6 New WCAG 2.2 Level A & AA Criteria

The six criteria introduced in WCAG 2.2 are the highest-frequency audit failures in modern web applications. Implement these exact engineering patterns by default:

### 1. `2.4.11 Focus Not Obscured (Minimum)` (AA)
```css
/* Prevent sticky headers (72px) and fixed bottom bars (64px) from covering focused controls */
:root {
  --header-height: 72px;
  --footer-bar-height: 64px;
}

html {
  scroll-padding-top: calc(var(--header-height) + 16px);
  scroll-padding-bottom: calc(var(--footer-bar-height) + 16px);
}

/* Also apply to individual focusable elements inside scrollable containers */
:is(a, button, input, select, textarea, [tabindex]):focus-visible {
  scroll-margin-top: calc(var(--header-height) + 16px);
  scroll-margin-bottom: calc(var(--footer-bar-height) + 16px);
}
```
- **Cookie Banners & Chat Widgets**: Render consent banners either as a proper modal `<dialog>` (trapping focus until resolved) or anchored inside normal document flow above `<header>` so background links cannot receive focus beneath it. Ensure floating chat buttons never overlap bottom-right form submit buttons.

### 2. `2.5.7 Dragging Movements` (AA)
```tsx
/* Sortable list item exposing single-pointer alternatives alongside drag handle */
<li role="listitem" className="sortable-row">
  <button
    type="button"
    className="drag-handle"
    aria-label={`Drag ${item.title}`}
    onPointerDown={startDrag}
  >
    <GripIcon aria-hidden="true" />
  </button>
  <span>{item.title}</span>
  <div className="reorder-controls">
    <button
      type="button"
      aria-label={`Move ${item.title} up`}
      disabled={index === 0}
      onClick={() => moveItem(index, index - 1)}
    >
      Up
    </button>
    <button
      type="button"
      aria-label={`Move ${item.title} down`}
      disabled={index === items.length - 1}
      onClick={() => moveItem(index, index + 1)}
    >
      Down
    </button>
  </div>
</li>
```
- **Sliders & Maps**: Support single-click anywhere on slider tracks plus `-`/`+` buttons; provide directional pan buttons (`North`, `South`, `East`, `West`) alongside drag-panning on custom canvas maps.

### 3. `2.5.8 Target Size (Minimum)` (AA)
```css
/* Enforce 24x24px hard floor globally, 44x44px on coarse touch pointers */
.icon-button {
  position: relative;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-width: 24px;
  min-height: 24px;
  padding: 4px;
}

/* Expand invisible hit area without inflating visual icon footprint when needed */
.compact-control::after {
  content: "";
  position: absolute;
  inset: -6px; /* expands 12px visual icon to 24x24px hit area */
}

@media (pointer: coarse) {
  .icon-button {
    min-width: 44px;
    min-height: 44px;
  }
}
```
- **Pagination & Dense Tables**: When visual badges/buttons sit in dense clusters, ensure `gap >= 8px` or `min-width/min-height >= 24px` so no two undersized `24px` offset circles ever intersect.

### 4. `3.2.6 Consistent Help` (A)
- **Architectural Rule**: Mount help mechanisms (`Help Center`, `Contact Support`, `Live Chat` launcher) inside the shared application shell layout (`AppShell.tsx`) rather than per-page templates. Keep their DOM order and visual slot invariant across every route in the same breakpoint. If a page omits help entirely, `3.2.6` does not fail; it fails only when help appears in a different relative order across pages.

### 5. `3.3.7 Redundant Entry` (A)
```tsx
/* Persist multi-step form state and offer one-click reuse */
<fieldset>
  <legend>Billing Address</legend>
  <label>
    <input
      type="checkbox"
      checked={sameAsShipping}
      onChange={(e) => {
        setSameAsShipping(e.target.checked);
        if (e.target.checked) setBillingAddress(shippingAddress);
      }}
    />
    Same as shipping address ({shippingAddress.line1}, {shippingAddress.city})
  </label>
</fieldset>
```
- **Back-Navigation Persistence**: Store in-progress wizard state in React state / `sessionStorage` so navigating backward or correcting a validation error NEVER clears previously entered fields.

### 6. `3.3.8 Accessible Authentication (Minimum)` (AA)
```html
<!-- Password-manager and clipboard-paste friendly login + single-input OTP -->
<form method="post" action="/login">
  <label for="login-email">Email address</label>
  <input id="login-email" name="email" type="email" autocomplete="username" required />

  <label for="login-password">Password</label>
  <!-- NEVER attach onpaste="return false" or autocomplete="off" -->
  <input id="login-password" name="password" type="password" autocomplete="current-password" required />

  <button type="submit">Sign in</button>
  <button type="button" id="passkey-signin">Sign in with a passkey</button>
</form>

<!-- 2FA OTP: single input with autocomplete="one-time-code" guarantees full paste support -->
<label for="otp">6-digit verification code</label>
<input id="otp" name="otp" type="text" inputmode="numeric" autocomplete="one-time-code" maxlength="6" />
```
- **Multi-Box OTP Rule**: If design requires 6 visual digit boxes, handle `onPaste` on box 1 to distribute all 6 pasted characters automatically across boxes 1–6 and auto-advance focus, or render a single `<input>` styled with CSS character cells.
