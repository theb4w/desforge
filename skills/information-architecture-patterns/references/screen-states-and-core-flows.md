# Screen States & Core Recurring User Flows

Designing only the populated "happy path" guarantees broken production interfaces. Every view in a `desforge` product MUST explicitly specify **all 7 Mandatory Screen States** (extending **Scot Hurff's** 5 UI States with Offline and Permission Denied states) and implement deterministic engineering patterns for the **4 Core Recurring User Flows** (Authentication, Progressive Onboarding, Faceted Search & Filtering, and Checkout & Payment).

---

## Part 1: The Seven Mandatory Screen States

No screen design, Figma frame, or frontend PR is complete until every one of these seven states has explicit layout, copy, ARIA, and recovery behavior.

### 1. Ideal State (Populated Happy Path)
The fully realized view with realistic domain data, real text lengths (including long international names and large currency figures), and clear primary/secondary visual hierarchy.
- **Engineering Rule**: Stress-test with **realistic extreme data** (e.g., 45-character customer names, `$1,245,890.00` figures, `12`-word titles, `0` and `999+` badge counts) rather than sanitized short sample strings.

### 2. Empty State (Three Distinct Subtypes)
An empty screen is a high-leverage guidance surface—never a blank white void. You MUST distinguish its three semantic subtypes:

| Subtype | Trigger Condition | Required Content & Recovery CTA | Example Copy |
| :--- | :--- | :--- | :--- |
| **2a. First-Use Blank Slate** | New user/workspace has zero created objects yet | Value explanation (1 sentence) + **Primary Creation CTA** + optional `"Load sample data"` or template shortcut | *"No invoices yet. Create your first invoice in under 60 seconds or import from CSV."* -> `[Create invoice]` `[Import CSV]` |
| **2b. User-Cleared (Inbox Zero)** | User completed or archived all pending items | Calm positive confirmation + optional link to view archived/completed history; **no nag CTA** | *"All caught up. Zero pending approvals remaining."* -> `[View approved history]` |
| **2c. Zero Search / Filter Results** | Active query or facet combination matched `0` records | Echo active query/filters + **1-click filter relaxation / Clear all** + spelling or broad category suggestions | *"No transactions match 'acme' with status 'Failed'."* -> `[Remove 'Failed' filter (12 results)]` `[Clear all filters]` |

### 3. Loading State (Latency-Tiered Engineering Budget)
Loading feedback MUST follow **Doherty Threshold (`<= 400 ms`)** and Core Web Vitals **CLS (`<= 0.1`)** budgets:

| Latency Tier | Duration Window | Required UI & Accessibility Pattern |
| :--- | :--- | :--- |
| **Instant** | `0–400 ms` | **No spinner, no skeleton.** Rendering a spinner for `150 ms` creates jarring flash-of-loading-state and makes the app feel *slower*. Delay loading indicators by `300–400 ms`. |
| **Short Wait** | `400 ms – 1,000 ms` | Subtle non-layout-shifting indicator (inline button spinner, thin top progress bar, or quiet `aria-busy="true"` region). |
| **Medium Wait** | `1,000 ms – 5,000 ms` | **Geometry-Matched Skeleton Screen**: Mirror the exact dimensions, aspect ratios, and line counts of the incoming content to keep `CLS = 0.00`. Set `aria-busy="true"` on the container and announce `"Loading transactions..."` once via a visually hidden `role="status"` live region. Disable shimmer animations under `@media (prefers-reduced-motion: reduce)`. |
| **Long Wait** | `> 5,000 ms` | **Determinate Progress Indicator** (`<progress>` or `role="progressbar"` with `%` or stage label: `"Analyzing 420 rows..."`) + **Cancel / Run in Background** button so users never feel trapped. |
| **Optimistic UI** | Known high-success mutations (`> 99%`, e.g., Like, Archive, Toggle, Reorder) | Apply the target state **immediately (`< 16 ms`)** on click while executing the network request asynchronously. If the request fails, **deterministically roll back** to the pre-mutation snapshot and surface a clear inline/toast retry error. |

### 4. Partial / Degraded State
Real-world screens rarely load all-or-nothing. Design explicitly for:
- **Sparse Data**: A user with only `1` project or `2` data points on a 12-month chart—render clean baselines and single-point annotations rather than broken stretched layouts.
- **Partial API Failure (Widget Isolation)**: If the *Recommendations* or *Activity Feed* microservice times out while the core *Order Details* payload succeeds, isolate the failure inside a **local widget Error Boundary** with a local `"Retry"` button—**never crash the entire page** for a secondary widget failure.

### 5. Error State (Three Severity Tiers)
Every error state MUST preserve user-entered work, explain the failure in plain language, and provide an actionable recovery path:
1. **Inline Recoverable Error**: Field-level validation or widget-level fetch error. Rendered directly adjacent to the affected element (`role="alert"`, `aria-describedby`).
2. **Transient Banner / Toast Error**: Non-blocking background mutation failure (e.g., `"Could not save draft. Retrying in 5s..."` with explicit `[Retry now]` action). Never auto-dismiss an error toast that contains a required action!
3. **Fatal Route Error Boundary**: Unrecoverable crash or `500`/`404` route failure. Render an intact navigation header so the user is never stranded, display a human-readable explanation + correlation `request_id` (copyable for support), and offer `[Reload page]` and `[Return to Dashboard]` actions.

### 6. Offline / Connectivity Lost State
Modern web apps and PWAs MUST handle flaky mobile networks gracefully:
- **Detection & Status Banner**: Listen to `navigator.onLine` + failed fetch heartbeats (`ERR_NETWORK`). Display a persistent, non-blocking top banner (`role="status"`): `"You are offline. Viewing cached data."`
- **Read-Only vs. Queued Mutations**: Disable actions that require live server consensus (e.g., payment capture) with clear tooltip/helper text; for supported offline mutations (e.g., draft edits, checklist toggles), enqueue changes locally (IndexedDB) and show a `"3 changes queued — will sync when reconnected"` badge.
- **Reconnect & Conflict Resolution**: On reconnect, flush the queue sequentially using idempotency keys, display `"Back online — all changes synced"`, and if a server version conflict (`HTTP 409`) occurs, present a side-by-side resolution prompt rather than silently overwriting user work.

### 7. Permission Denied / Entitlement Gate State
Distinguish **Unauthenticated (`401`)** (redirect to Login with `?returnTo=` preserved) from **Unauthorized / Unentitled (`403`)**:
- **Role-Based (`RBAC`) Block**: State clearly *which permission is missing*, *which role grants it*, and *who in the organization can approve it* (e.g., `"You need Billing Admin access to export tax reports. Contact workspace admin Maya Lin or request access below."`).
- **Plan Entitlement Gate**: Explain the exact capability clearly with transparent pricing and a non-coercive `[Compare plans]` or `[Request upgrade from admin]` action—zero confirmshaming, zero deceptive fake-disabled chrome.

---

## Part 2: The Four Core Recurring User Flows

### Flow 1: Authentication Flow (Passkeys, OAuth/SSO, Magic Link, Password + MFA)

Authentication must maximize security while minimizing cognitive load and complying with **WCAG 2.2 SC 3.3.8 (Accessible Authentication — Minimum)**:

```mermaid
flowchart TD
  Start["Entry: /login?returnTo=/invoices"] --> CheckPasskey{"Passkey / WebAuthn<br/>Available?"}
  CheckPasskey -->|"Yes"| WebAuthn["One-Tap Passkey Prompt"]
  CheckPasskey -->|"No / Fallback"| Method["Email + Continue / SSO / Magic Link"]
  WebAuthn -->|"Verified"| Redirect["Redirect to Validated returnTo"]
  Method -->|"Enterprise Domain"| SSO["Redirect to SAML/OIDC IdP"]
  Method -->|"Password"| Pwd["Password Input (autocomplete=current-password, paste allowed)"]
  Pwd -->|"MFA Enrolled"| MFA["TOTP / WebAuthn MFA (autocomplete=one-time-code)"]
  Pwd -->|"No MFA"| Redirect
  MFA -->|"Valid"| Redirect
```

**Mandatory Engineering Rules**:
1. **Passkeys & Password-Manager First**: Offer Passkey (`WebAuthn`) and OAuth/SSO prominently. On password inputs, NEVER block copy/paste, NEVER disable browser autofill, and provide a visible `"Show password"` toggle (`aria-pressed`).
2. **Safe Account-Enumeration Prevention**: On password reset and login failures, use neutral responses (`"If an account exists for that email, we sent a reset link"` / `"Email or password is incorrect"`) paired with rate limiting—never reveal whether an email is registered on login errors.
3. **Safe `returnTo` Preservation**: Preserve the user's intended destination URL across login and MFA redirects, validating strictly that `returnTo` is a relative same-origin path (preventing Open Redirect vulnerabilities).
4. **MFA Recovery**: Always support `autocomplete="one-time-code"` for TOTP/SMS codes and display a clear `"Use a backup recovery code"` fallback link.

### Flow 2: Progressive Onboarding Flow (Value-First / TTV Acceleration)

Onboarding exists to minimize **Time-to-Value (TTV)**—not to trap users inside 5-slide product-tour carousels they immediately dismiss.
1. **Zero Modal-Wall Tours**: Never block first entry with an unskippable multi-slide modal carousel or 8-step tooltip tour.
2. **Value-First Workspace Entry**: Drop new users directly into a functional workspace pre-loaded with either an interactive sample dataset (`[Try with sample project]`) or a focused 1-action First-Use Blank Slate.
3. **Optional, Persistent, Dismissible Checklist**: Present a compact `3–5` step setup checklist (e.g., *1. Create project -> 2. Invite teammate -> 3. Connect Slack*) with visible progress (`"1 of 3 complete"`), a `"Dismiss checklist"` button, and deep links directly to each task.
4. **Contextual Progressive Profiling**: Ask role/goal questions (`<= 2` single-click cards) only if the answer visibly tailors the workspace template immediately; always include a `"Skip for now"` link.

### Flow 3: Faceted Search & Filtering Flow

Faceted search bridges known-item lookup and exploratory browsing in catalogs, dashboards, and documentation hubs:
1. **URL Query-Parameter Synchronization**: Mirror every active query, facet, sort order, and page/cursor into URL search params (`?q=invoice&status=overdue,open&sort=amount_desc`). This guarantees shareable links, bookmarking, and lossless browser Back-button restoration.
2. **Live Result Counts Per Facet**: Display predicted match counts beside each unselected facet option (`Overdue (14)`, `Paid (128)`). Disable or grey out `0`-count facets only when selecting them would create an impossible intersection; allow OR-logic within a single facet group (`Status: Open OR Overdue`) and AND-logic across distinct facet groups (`Status AND Currency`).
3. **Visible Removable Filter Chips**: Render every active filter as an individual removable chip (`[Status: Overdue ×]`) directly above the results list, accompanied by a `"Clear all"` button whenever `>= 2` filters are active.
4. **Screen-Reader Live Announcements**: Announce updated result counts (`"Showing 14 overdue invoices"`) via a debounced `aria-live="polite"` status region so assistive-tech users confirm filter application immediately.
5. **Mobile Filter Drawer**: On `< 1024px`, collapse the left facet sidebar into a bottom/side Filter Sheet with an explicit sticky `"Show 14 results"` apply button and `"Reset"` control.

### Flow 4: Checkout & Payment Flow

Grounded in **Baymard Institute** checkout benchmarks (where average cart abandonment is `~70%`, and `22%` of abandoners cite overly long/complicated checkout):
1. **Guest Checkout First-Class**: Never force account creation before purchase. Present `"Continue as guest"` with equal or higher prominence than `"Sign in"`, and offer 1-click post-purchase account creation using the already-entered email on the receipt screen.
2. **Total Cost Transparency Upfront**: Surface subtotal, shipping cost/estimate, taxes, and final total **before** the payment step—zero hidden fees or drip pricing at final confirmation.
3. **Concise Linear Stepper + Address Autocomplete**: Collapse checkout into `<= 3–4` clean steps (`Contact & Shipping -> Delivery -> Payment -> Review`) with single-column inputs, address autocomplete (with manual fallback), and automatic `"Billing address same as shipping"` default.
4. **Idempotent Payment Submission**: Generate a deterministic client-side `Idempotency-Key` per checkout attempt, transition the `"Pay $148.00"` button immediately to `aria-busy="true"` (`softDisabled` guard blocking double-clicks), and disable accidental duplicate charge submissions.
5. **Deterministic Confirmation & Receipt**: Upon capture, transition immediately to a printable/bookmarkable Order Confirmation screen showing order number, itemized total, delivery window, support link, and confirmation that a receipt email has been dispatched.

---

## Part 3: Production Engineering Blueprints

### 3.1 Doherty-Compliant Delayed Skeleton & Optimistic Rollback Pattern (TypeScript / React)

```tsx
import { useEffect, useState } from "react";

/**
 * Suppresses loading chrome during the 0-400ms Doherty instant window
 * so fast responses never flash a spinner or skeleton.
 */
export function useDelayedLoading(isLoading: boolean, delayMs = 350): boolean {
  const [showIndicator, setShowIndicator] = useState(false);

  useEffect(() => {
    if (!isLoading) {
      setShowIndicator(false);
      return;
    }
    const timer = window.setTimeout(() => setShowIndicator(true), delayMs);
    return () => window.clearTimeout(timer);
  }, [isLoading, delayMs]);

  return showIndicator;
}

/**
 * Deterministic Optimistic UI mutation with automatic snapshot rollback.
 */
export async function runOptimisticMutation<T>(params: {
  snapshot: T;
  applyOptimistic: () => void;
  commit: () => Promise<void>;
  rollback: (previous: T) => void;
  onError: (message: string) => void;
}): Promise<boolean> {
  params.applyOptimistic();
  try {
    await params.commit();
    return true;
  } catch {
    params.rollback(params.snapshot);
    params.onError("Change could not be saved. Reverted to previous state.");
    return false;
  }
}
```

### 3.2 URL-Synchronized Faceted Search State & Idempotent Payment Guard

```ts
export interface FacetQueryState {
  q: string;
  statuses: string[];
  sort: "date_desc" | "amount_desc" | "amount_asc";
  page: number;
}

export function parseFacetParams(search: string): FacetQueryState {
  const params = new URLSearchParams(search);
  const rawStatuses = params.get("status");
  return {
    q: params.get("q") ?? "",
    statuses: rawStatuses ? rawStatuses.split(",").filter(Boolean) : [],
    sort: (params.get("sort") as FacetQueryState["sort"]) || "date_desc",
    page: Math.max(1, Number(params.get("page") ?? "1") || 1),
  };
}

export function serializeFacetParams(state: FacetQueryState): string {
  const params = new URLSearchParams();
  if (state.q.trim()) params.set("q", state.q.trim());
  if (state.statuses.length > 0) params.set("status", state.statuses.join(","));
  if (state.sort !== "date_desc") params.set("sort", state.sort);
  if (state.page > 1) params.set("page", String(state.page));
  return params.toString();
}

export async function submitIdempotentPayment(
  checkoutSessionId: string,
  payload: Record<string, unknown>,
  inFlightRef: { current: boolean }
): Promise<Response | null> {
  if (inFlightRef.current) return null;
  inFlightRef.current = true;
  try {
    const idempotencyKey = `checkout-${checkoutSessionId}-${crypto.randomUUID()}`;
    return await fetch("/api/v1/payments/capture", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        "Idempotency-Key": idempotencyKey,
      },
      body: JSON.stringify(payload),
    });
  } finally {
    inFlightRef.current = false;
  }
}
```

---

## Part 4: Anti-Patterns & Failure Modes

| Failure Mode | Observable Symptom | Root Cause | Concrete Engineering Fix |
| :--- | :--- | :--- | :--- |
| **Happy-Path-Only Design** | Production app shows blank white screens, raw `NaN`, or unstyled `"Error"` strings on edge cases | Only designing the Ideal State in Figma and specs | Gate every screen PR on `assets/screen-states-checklist.md` verifying all **7 Mandatory Screen States** |
| **Layout-Shifting Skeletons** | Page content jumps violently when data resolves (`CLS > 0.25`) | Generic placeholder rectangles whose height does not match real content | Build geometry-matched skeletons with identical line heights, aspect ratios, and explicit `min-height` containers |
| **Full-Page Crash on Secondary Widget** | Entire dashboard displays `"Something went wrong"` because an optional analytics widget timed out | Single top-level error boundary with zero widget isolation | Wrap independent widgets in isolated Error Boundaries that degrade gracefully with local `[Retry]` controls |
| **Lost Filter State on Back Button** | User clicks a product from a filtered catalog, clicks Back, and all filters reset to default | Storing filter/search state exclusively in React `useState` instead of URL params | Synchronize query, facets, sort, and pagination/cursor state to URL `URLSearchParams` |
| **Double-Charge on Slow Payment** | User clicks `"Pay now"` twice on a slow mobile connection and is billed twice | Missing click guard and missing backend idempotency key | Apply `aria-busy="true"` submission lock immediately on click and transmit a unique `Idempotency-Key` header |
| **Forced Registration Checkout Wall** | High drop-off before shipping step when new buyers are forced to create a password first | Requiring account creation prior to checkout | Provide prominent **Guest Checkout** and offer optional 1-click password/passkey setup on the post-purchase receipt |
