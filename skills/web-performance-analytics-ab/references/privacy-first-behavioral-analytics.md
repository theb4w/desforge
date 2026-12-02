# Privacy-First Cookieless Behavioral Analytics Engineering

This reference defines the architecture, behavioral event taxonomy, UX frustration detection algorithms, PII-free schema enforcement, and zero-INP transport rules for `desforge` analytics. Product analytics must measure real user value and interface friction without compromising privacy, violating LGPD/GDPR parity, or degrading Core Web Vitals.

---

## 1. Why Cookieless First-Party Architecture Replaces Third-Party Trackers

Legacy third-party behavioral suites (cross-site cookie trackers, full-DOM session-replay scripts, and uncurated tag managers) create three compounding failures:

1. **Performance Regression**: Third-party tag containers frequently inject `150 KB – 600 KB` of main-thread JavaScript, hook global `click`/`mutation` observers synchronously, and add `80ms – 300ms` to INP Input Delay and Processing Duration.
2. **Legal & Trust Erosion**: Persistent cross-site identifiers require intrusive cookie consent gates under LGPD (`Lei nº 13.709/2018`) and GDPR/ePrivacy. When consent parity is respected ("Reject non-essential" equal to "Accept"), 35%–65% of users opt out—creating severe sample bias in cookie-based funnels.
3. **Data Toxicity & PII Leakage**: Autocapture scripts routinely scrape URL query parameters, form input labels, email addresses, and account IDs into third-party SaaS warehouses, expanding breach liability.

### 1.1 Approved Cookieless Architectures

| Implementation Option | Persistence Model | Cross-Site Tracking | Client Storage Footprint | Ideal Use Case |
| :--- | :--- | :--- | :--- | :--- |
| **Plausible Analytics** (self-hosted or EU cloud) | Daily rotating server-side salt hash | None | `0` cookies, `0` `localStorage` | Marketing sites, landing pages, lightweight funnel conversion |
| **Umami** (self-hosted first-party) | Session-scoped server hash | None | `0` cookies, `0` `localStorage` | Open-source self-hosted web & SaaS product telemetry |
| **PostHog Cookieless Mode** (`persistence: "memory"`, `cookieless_mode: "always"`) | Server-side privacy-preserving hash + in-memory page state | None | `0` cookies, `0` `localStorage`, `0` `sessionStorage` | Product funnels, feature flags, and A/B experiments without persistent client IDs |
| **Custom First-Party Telemetry Endpoint** | Daily rotating server-side salted SHA-256 hash discarded at midnight UTC | None | `0` cookies, `0` `localStorage` | Full control over typed UX frustration events, CWV RUM, and zero-PII enforcement |

### 1.2 Daily Rotating Server-Side Salted Hash Specification

To count unique daily visitors and stitch single-day funnel steps without storing any identifier on the user's device, compute an ephemeral visitor key strictly on the first-party ingestion server:

$$\text{ephemeral\_visitor\_key} = \text{SHA-256}(\text{daily\_salt} \parallel \text{site\_id} \parallel \text{client\_ip} \parallel \text{user\_agent})$$

**Mandatory Cryptographic & Retention Rules**:
- Generate a fresh 256-bit cryptographically random `daily_salt` at `00:00:00 UTC` each day and hold it **only in server RAM** (never written to disk, database, or logs).
- Discard the previous day's salt immediately at midnight UTC so yesterday's hashes become mathematically irreversible and unlinkable across days.
- Discard raw `client_ip` immediately after computing the hash; never persist IP addresses, raw `User-Agent` strings, canvas fingerprints, or hardware concurrency profiles.
- Zero client-side `document.cookie`, `localStorage`, `sessionStorage`, `IndexedDB`, or ETag tracking.

```ts
// Server-side Node.js / Edge ingestion helper (never runs in browser)
import { createHash, randomBytes } from "node:crypto";

let currentSaltDate = "";
let currentDailySalt = "";

function getDailySalt(now: Date = new Date()): string {
  const utcDay = now.toISOString().slice(0, 10);
  if (utcDay !== currentSaltDate || currentDailySalt.length === 0) {
    currentDailySalt = randomBytes(32).toString("hex");
    currentSaltDate = utcDay;
  }
  return currentDailySalt;
}

export function computeEphemeralVisitorKey(
  siteId: string,
  clientIp: string,
  userAgent: string,
  now: Date = new Date()
): string {
  const salt = getDailySalt(now);
  return createHash("sha256")
    .update(`${salt}|${siteId}|${clientIp}|${userAgent}`)
    .digest("hex")
    .slice(0, 32);
}
```

---

## 2. Complete UX Behavioral Event Taxonomy

Every tracked event MUST follow the strict **`object_action`** lowercase snake_case naming convention (never vague names like `click`, `track`, or `event_1`) and belong to one of four analytical layers.

### 2.1 Activation & Conversion Funnel Milestones

Map every product flow to five observable behavioral milestones so conversion drop-offs isolate whether the problem is messaging, onboarding friction, or core product value:

| Funnel Stage | Canonical Event Name | Definition & Measurable Trigger | Key Properties |
| :--- | :--- | :--- | :--- |
| **1. Landing** | `page_viewed` | Route rendered and visible (`visibilityState === "visible"`) | `route_pattern`, `referrer_domain`, `viewport_bucket` |
| **2. Value Interaction** | `funnel_step_completed` (`stage: "value_interaction"`) | User engages meaningfully with core value artifact (calculator, interactive demo, pricing comparison, search) | `funnel_id`, `step_index`, `step_name`, `elapsed_ms` |
| **3. Setup Moment** | `funnel_step_completed` (`stage: "setup_moment"`) | User completes minimum configuration required to experience value (account created, first project imported, payment method validated) | `funnel_id`, `step_index`, `step_name`, `elapsed_ms` |
| **4. Aha! Moment** | `funnel_step_completed` (`stage: "aha_moment"`) | User experiences core product outcome for the first time (first report generated, first token export validated, first order confirmed) | `funnel_id`, `step_index`, `step_name`, `elapsed_ms` |
| **5. Habit Moment** | `funnel_step_completed` (`stage: "habit_moment"`) | Repeated voluntary completion of core value workflow within target cadence (measured via aggregated cohort retention, zero PII) | `funnel_id`, `step_index`, `step_name`, `elapsed_ms` |

### 2.2 Feature Adoption & Engagement Depth

Measure feature health across three orthogonal dimensions rather than vanity click totals:

- **Breadth**: Percentage of active daily sessions triggering `feature_interacted` for feature `X`.
- **Depth**: Completion ratio of multi-step workflows (`completed_count / started_count`) and parameter/filter utilization.
- **Frequency**: Distribution of feature invocations per session (`1`, `2–3`, `4–10`, `> 10`).

### 2.3 UX Frustration Telemetry (Exact Detection Thresholds & Algorithms)

Frustration signals surface silent usability defects that users rarely report in support tickets. Implement all five detectors deterministically on the client without recording raw keystrokes or PII:

| Frustration Type | Exact Trigger Threshold | Exclusion Rules (Prevent False Positives) | Primary UX Root Causes |
| :--- | :--- | :--- | :--- |
| **Rage Click** | `>= 3` pointer clicks within `1,000ms` inside a `30px` Euclidean bounding radius (`dx^2 + dy^2 <= 30^2`) on the same control or region | Exclude explicit incrementing controls marked `data-analytics-repeatable="true"` (quantity steppers, carousel next/prev arrows, pagination buttons, zoom +/-) | Frozen main thread (high INP), broken submit handler, missing loading indicator on async button, unclickable element styled like a button |
| **Dead Click** | Click on a visually interactive-looking element (`button`, `a`, `[role="button"]`, `cursor: pointer`, or card/badge with border/hover affordance) that produces **zero** DOM mutation (`MutationObserver`), **zero** URL/history change, **zero** focus shift, and **zero** custom state transition within `300ms` | Exclude text selection drags (`window.getSelection().toString().length > 0`) and disabled controls with explicit `aria-disabled="true"` explanation | False affordance (non-interactive badge styled as CTA), swallowed click event behind invisible overlay, broken client-side router link |
| **Error Click** | Click immediately followed within `500ms` by an uncaught `window.error`, `unhandledrejection`, or HTTP `4xx`/`5xx` API response | Exclude intentional client-side form validation errors (tracked separately in form telemetry) | Runtime JS exception in click handler, stale API contract, broken third-party checkout endpoint |
| **Form Field Abandonment & Correction Loops** | (a) **Abandonment**: Field receives `focus` and user navigates away or closes tab without `submit`. (b) **Correction Loop**: User edits, leaves, and returns to refill the same field `>= 2` times (`refill_count >= 2`), OR triggers validation errors on the same field `>= 2` times | Never capture the field's actual typed value; capture only semantic `field_id`, `refill_count`, `validation_error_code`, and `focus_duration_ms` | Ambiguous format requirements (phone/date/postal mask), hostile regex validation, missing password rule hints, hidden input constraints |
| **Navigation Thrashing** | `>= 3` rapid back/forward or sibling-route reversals within `10,000ms` (`A -> B -> A -> B`) | Exclude intentional browser history debugging or pagination stepping | Misleading information architecture labels, pogo-sticking in search results, broken detail pages |

### 2.4 Task Efficiency & Time-to-Value (TTV) Histograms

Never report only arithmetic mean durations (a single backgrounded browser tab skews the mean by 10x). Always pause duration timers when `document.visibilityState === "hidden"` and aggregate `duration_ms` into **p50 (median), p75, and p95** percentiles plus discrete histogram buckets:

- **Micro-task TTV** (filter, modal action, search): `< 2s`, `2–5s`, `5–15s`, `15–30s`, `> 30s`
- **Core Flow TTV** (signup, checkout, first artifact): `< 30s`, `30–60s`, `60–180s`, `180–600s`, `> 600s`

---

## 3. PII-Free Typed Event Contracts & Automated Sanitization

Privacy-by-design requires **technical enforcement**, not policy wishes. Every analytics payload MUST pass both compile-time TypeScript discriminated unions and runtime allowlist + regex scrubbing before leaving the browser.

### 3.1 Strict Allowlist & Parameterized Route Rules

- **Never log raw `window.location.href`**. Strip all query parameters except an explicit marketing/UTM allowlist (`utm_source`, `utm_medium`, `utm_campaign`) and normalize dynamic path segments containing IDs or emails into route templates:
  - Raw URL: `/accounts/maria.silva@example.com/invoices/994821?token=eyJhbGci...`
  - Sanitized `route_pattern`: `/accounts/:id/invoices/:id`
- **Explicitly forbid PII keys** in both the TypeScript type definitions and JSON Schema (`email`, `phone`, `name`, `full_name`, `cpf`, `ssn`, `address`, `ip`, `password`, `token`, `credit_card`, `user_id`, `raw_input`).
- **Automated Regex Scrubbing**: Scan every string property value against deterministic PII detectors before serialization and reject or redact matches:
  - Email pattern: `/[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}/gi`
  - Phone / E.164 pattern: `/(?:\+?\d{1,3}[\s.-]?)?(?:\(?\d{2,3}\)?[\s.-]?)?\d{4,5}[\s.-]?\d{4}/g`
  - Brazilian CPF (`000.000.000-00` or 11 contiguous digits in sensitive contexts) and US SSN (`\b\d{3}-\d{2}-\d{4}\b`)
  - Payment card PAN (13–19 digits with optional spaces/hyphens passing Luhn-like digit count)
  - Bearer / JWT tokens (`eyJ[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+\.[A-Za-z0-9_-]+`)

### 3.2 Zero-INP Transport (`navigator.sendBeacon` & `fetch` `keepalive`)

Analytics transmission MUST NEVER compete with UI interactions or block page unload:

1. **In-Memory Batch Queue**: Buffer events in a lightweight in-memory array (max `10` events or `5,000ms` idle flush interval).
2. **Idle Flushing**: Schedule non-urgent flushes via `requestIdleCallback` (with `setTimeout(..., 1000)` fallback) so serialization never runs inside a click handler or animation frame.
3. **Guaranteed Pagehide Delivery**: Flush remaining queued events strictly on `visibilitychange` (`document.visibilityState === "hidden"`) and `pagehide` using `navigator.sendBeacon(endpoint, blob)` (or `fetch(endpoint, { method: "POST", keepalive: true, body })` when payload headers require JSON content-type). Never use synchronous `XMLHttpRequest` or `unload` listeners (which break Back/Forward Cache `bfcache`).

```ts
// GOOD: Zero-INP, bfcache-safe, cookieless flush on visibilitychange
function flushQueue(endpoint: string, batch: readonly unknown[]): void {
  if (batch.length === 0) return;
  const payload = JSON.stringify({ events: batch });
  const blob = new Blob([payload], { type: "application/json" });

  if (typeof navigator !== "undefined" && typeof navigator.sendBeacon === "function") {
    const queued = navigator.sendBeacon(endpoint, blob);
    if (queued) return;
  }

  if (typeof fetch === "function") {
    void fetch(endpoint, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: payload,
      keepalive: true,
      credentials: "omit" // Enforces zero cookies transmitted
    }).catch(() => {
      // Fail silently; telemetry must never throw user-facing errors
    });
  }
}

// BAD: Synchronous analytics inside click handler + cookies enabled + unload breaks bfcache
window.addEventListener("unload", () => {
  const xhr = new XMLHttpRequest();
  xhr.open("POST", "/analytics", false); // Blocks navigation and breaks bfcache
  xhr.send(JSON.stringify({ email: localStorage.getItem("user_email") })); // PII leak
});
```

---

## 4. Reference Asset Contracts

Use the pre-built production contracts shipped in this skill whenever instrumenting an application:
- **`assets/cookieless-analytics-events.ts`**: Discriminated-union TypeScript event types (`page_viewed`, `funnel_step_completed`, `feature_interacted`, `frustration_detected`, `form_field_abandoned`, `cwv_metric_reported`, `experiment_exposed`), runtime PII scrubber, zero-INP `sendBeacon` queue, and Rage Click / Dead Click detectors.
- **`assets/cookieless-analytics-schema.json`**: JSON Schema (Draft 2020-12) validating the event batch envelope with `additionalProperties: false`, strict event enums, bounded numeric ranges, and explicit prohibition of PII keys.

---

## 5. Anti-Patterns & Failure Modes

| Failure Mode | Impact | Root Cause | Concrete Remediation |
| :--- | :--- | :--- | :--- |
| **Autocapture PII Leakage** | LGPD/GDPR compliance breach and forced data purge | Logging raw `window.location.href`, DOM `innerText`, or form input values | Enforce strict `object_action` allowlist schema, parameterize routes (`/users/:id`), and run client + server regex PII scrubbing |
| **`unload` Event Listener Destroying `bfcache`** | Repeat navigations lose instant back/forward load and degrade LCP/TTFB | Using `window.addEventListener("unload", ...)` to flush analytics | Replace `unload` with `visibilitychange` (`hidden`) and `pagehide` paired with `navigator.sendBeacon` |
| **Consent-Biased Funnel Distortion** | Cookie-based analytics misses 40%+ of privacy-conscious visitors, skewing conversion analysis | Relying on persistent third-party cookies requiring opt-in consent | Migrate core UX and funnel telemetry to first-party cookieless architecture with daily rotating server-side salted hashes |
| **False-Positive Rage Click Noise** | UX teams ignore frustration dashboards due to noisy alerts | Counting rapid clicks on quantity steppers, pagination arrows, or media scrubbers | Tag repeatable controls with `data-analytics-repeatable="true"` and exclude them from rage-click detection |
| **Analytics Blocking INP** | p75 INP regresses by `> 80ms` on interactive dashboards | Running heavy JSON serialization, DOM traversal, or synchronous `fetch` directly inside `click` handlers | Push minimal plain objects to an in-memory queue and flush asynchronously via `requestIdleCallback` + `sendBeacon` |
| **Mean TTV Skewed by Idle Tabs** | Reported average Task Time-to-Value jumps from `45s` to `14m` | Measuring `Date.now() - startTime` without pausing when tab is hidden | Accumulate active visible time only (pause on `visibilitychange === "hidden"`) and report `p50`, `p75`, and `p95` |
