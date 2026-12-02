# Screen States & Core User Flows — Engineering Sign-Off Checklist

Every screen specification, Figma handoff, and frontend Pull Request MUST pass all applicable gates below before merge. Mark each item `[x]` with verifiable evidence (Storybook story ID, Playwright test, or route URL) or `[N/A]` only when the flow is structurally absent from the view.

---

## Gate 1: All 7 Mandatory Screen States

### 1. Ideal State (Populated Happy Path)
- [ ] Tested with realistic extreme data (45+ char names, large formatted currency values, long localized titles, `0` and `999+` counters) without overflow or clipping.
- [ ] Semantic HTML5 landmarks (`<header>`, unique `<nav aria-label="...">`, single `<main id="main-content">`, `<footer>`) and `aria-current="page"` verified.
- [ ] Skip Link (`Skip to main content`) is the first keyboard-focusable element and moves focus cleanly to `<main>`.

### 2. Empty State (Subtype-Specific Recovery)
- [ ] Correct subtype explicitly implemented:
  - [ ] **First-Use Blank Slate**: Explains value in 1 sentence + prominent primary creation CTA + optional sample-data/import path.
  - [ ] **User-Cleared (Inbox Zero)**: Calm confirmation message + optional link to archived/completed history (zero nagging CTAs).
  - [ ] **Zero Search / Filter Results**: Echoes active query/facets + 1-click filter relaxation / `"Clear all filters"` button + spelling or category suggestions.

### 3. Loading State (Doherty & Zero-CLS Budget)
- [ ] **0–400 ms Instant Window**: Loading indicators delayed `300–400 ms` so fast responses never flash a spinner.
- [ ] **1–5 s Medium Wait**: Geometry-matched Skeleton screen mirrors exact card/table dimensions (`CLS <= 0.1`, target `0.00`), sets `aria-busy="true"`, and disables shimmer under `@media (prefers-reduced-motion: reduce)`.
- [ ] **> 5 s Long Wait**: Determinate progress (`<progress>` / `role="progressbar"`) with stage text and `[Cancel]` or `[Run in background]` control.
- [ ] **Optimistic Mutations**: High-success mutations update immediately (`< 16 ms`) and deterministically roll back with a retry toast if the API fails.

### 4. Partial / Degraded State
- [ ] Sparse data (1 item, 1–2 chart points) renders cleanly without broken aspect ratios or empty grid holes.
- [ ] Secondary widgets (recommendations, activity feeds, metrics cards) are wrapped in isolated Error Boundaries with local `[Retry]` buttons so secondary failures never crash the entire page.

### 5. Error State (3 Severity Tiers)
- [ ] **Inline Recoverable**: Field/widget error explains *what went wrong* and *how to fix it* in neutral language, linked via `aria-describedby` + `aria-invalid="true"`.
- [ ] **Transient Banner / Toast**: Actionable error toasts do NOT auto-dismiss before the user can click `[Retry]`.
- [ ] **Fatal Route Error Boundary**: Preserves top-level navigation chrome, exposes a copyable `request_id`, preserves unsaved user input where feasible, and offers `[Reload]` + `[Return to Dashboard]`.

### 6. Offline / Connectivity Lost State
- [ ] Displays persistent non-blocking offline status banner (`role="status"`) when network drops.
- [ ] Clearly disables server-dependent actions (such as payment capture) with explanatory helper text, OR queues supported edits locally with a visible pending-sync count badge.
- [ ] Automatically syncs queued mutations with idempotency keys on reconnect and surfaces a side-by-side resolution prompt on `HTTP 409` conflicts.

### 7. Permission Denied / Entitlement Gate State
- [ ] Unauthenticated (`401`) redirects to `/login?returnTo=<validated-same-origin-path>` rather than rendering a broken error screen.
- [ ] Unauthorized (`403` RBAC) names the missing role/permission, identifies who can grant it, and offers a clean `[Request access]` or `[Go back]` path.
- [ ] Plan entitlement gate explains value and pricing transparently with zero confirmshaming or deceptive disabled chrome.

---

## Gate 2: Form & Validation Engineering (If View Contains Any Form)

- [ ] Single-column layout enforced by default (inline pairing restricted strictly to First/Last Name, City/State/Postal, Card Expiry/CVV, or Date/Numeric Ranges).
- [ ] Every input has a persistent visible top-aligned `<label>` (zero placeholder-only labels) and logical `<fieldset>`/`<legend>` grouping (`<= 4–6` fields per group).
- [ ] **Reward Early, Punish Late** verified: no keystroke error on pristine fields; error triggers on `blur` or submit; once invalid, live `input` validation clears the error the instant it becomes valid.
- [ ] Submit button remains enabled (never silently disabled without explanation); invalid submit focuses a top Error Summary Banner (`role="alert"`) with clickable field anchor links.
- [ ] Canonical WCAG 1.3.5 `autocomplete` tokens and mobile `inputmode` attributes assigned; `<input type="number">` is NOT used for cards, postal codes, phone numbers, or OTPs.
- [ ] Permissive parsing (Postel's Law) strips spaces/hyphens/parentheses without breaking paste or cursor position; `onPaste` is never blocked.
- [ ] Control types match semantics: Radio (`2–5`), Segmented (`2–4` instant view), Select (`6–15`), Combobox (`> 15`), Checkbox (`0..N` or form submit), Toggle/Switch (immediate system effect with no Save button).

---

## Gate 3: Core Recurring User Flows (Apply Matching Flow)

### Flow A: Authentication
- [ ] Passkeys (`WebAuthn`) and OAuth/SSO offered cleanly; password inputs allow paste and password-manager autofill (WCAG 2.2 SC 3.3.8) with visible show/hide toggle.
- [ ] Neutral error messaging prevents account enumeration; MFA supports `autocomplete="one-time-code"` and backup recovery codes; `returnTo` redirect is strictly same-origin validated.

### Flow B: Progressive Onboarding
- [ ] Zero unskippable multi-slide modal walls; users land directly in a functional workspace (blank slate or sample project).
- [ ] Optional dismissible setup checklist (`3–5` steps) shows live progress and deep-links straight to each action.

### Flow C: Faceted Search & Filtering
- [ ] Query, active facets, sort order, and page/cursor synchronize to URL `URLSearchParams` (shareable + lossless Back button).
- [ ] Live match counts appear per facet; every active filter renders as a removable chip with a `"Clear all"` button and `aria-live="polite"` result count announcement.

### Flow D: Checkout & Payment
- [ ] Enclosed distraction-free Checkout template (global marketing nav stripped); **Guest Checkout** offered prominently without forced account creation.
- [ ] Subtotal, shipping, taxes, and final total displayed transparently before payment submission (zero drip pricing).
- [ ] Payment submit sends a unique `Idempotency-Key` header and immediately engages `aria-busy="true"` click lock to prevent double charges; confirmation page displays order ID and receipt status.
