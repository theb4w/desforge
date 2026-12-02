# Trust & Perceived Security Engineering Reference

Digital trust is not an abstract brand sentiment; it is a measurable engineering outcome shaped by verifiable credibility signals, transparent commercial mechanics, calm security feedback during vulnerable moments, and calibrated human-AI transparency. Users make initial credibility judgments within milliseconds and revise them continuously whenever an interface handles their money, credentials, device permissions, or irreversible actions.

This reference manual translates empirical credibility research (B.J. Fogg / Stanford Persuasive Technology Lab), Baymard Institute checkout security usability findings, authentication and permission ergonomics, and human-AI interaction standards (Google PAIR *People + AI Guidebook* and Amershi et al. CHI *Guidelines for Human-AI Interaction*) into concrete UI and engineering specifications.

---

## 1. The 10 Stanford Web Credibility Guidelines (Fogg / Stanford Persuasive Technology Lab)

Every public-facing product, marketing site, checkout flow, and authenticated application MUST satisfy all **10 Stanford Web Credibility Guidelines**. Each guideline below is paired with its empirical basis, deterministic UI/engineering specification, and objective verification test.

### Guideline 1: Make It Easy to Verify the Accuracy of the Information on Your Site
- **Empirical Basis**: Users distrust unsubstantiated claims, even when the claim is factually true. Providing direct, frictionless third-party verification increases perceived honesty and competence.
- **UI & Engineering Specification**:
  - Attach clickable inline citations, primary-source links, benchmark methodology notes, or downloadable audit reports (for example, SOC 2 Type II summary, ISO 27001 certificate ID, or peer-reviewed methodology) directly adjacent to every quantitative claim, SLA percentage, or performance metric.
  - Display exact sample sizes, measurement dates, and scope footnotes for all case-study metrics (for example, `"Measured across 142 production accounts between Jan 2026 and Jun 2026"`).
  - External verification links MUST open predictably without obfuscated redirect trackers and MUST return HTTP `200` (verified in CI link-checking).
- **Verification Check**: Every factual, statistical, security, or compliance claim on the page has a verifiable source link or methodology disclosure within 1 click.

### Guideline 2: Show That There Is a Real Organization Behind Your Site
- **Empirical Basis**: Anonymous digital storefronts trigger immediate fraud heuristics. Concrete proof of physical and legal existence anchors accountability.
- **UI & Engineering Specification**:
  - Publish full legal entity name, corporate registration identifier (such as CNPJ in Brazil, EIN/Delaware registration in the US, or VAT/Company Number in the EU/UK), registered physical street address, and jurisdiction in the persistent site footer and Legal/About pages.
  - Provide structured `Organization` JSON-LD metadata (`legalName`, `address`, `contactPoint`, `sameAs`) synchronized with visible footer text.
  - Display real, non-stock photography of offices, operations, or verifiable public registry badges where appropriate.
- **Verification Check**: Legal entity name, registration ID, and physical street address are rendered in the DOM footer and match official corporate filings.

### Guideline 3: Highlight the Expertise in Your Organization and in the Content and Services You Provide
- **Empirical Basis**: Credibility rises when users can inspect the credentials of authors, engineers, clinicians, or institutional partners rather than reading anonymous marketing copy.
- **UI & Engineering Specification**:
  - Attribute technical documentation, security advisories, research articles, and clinical/financial guidance to named authors with verifiable role titles, credentials, and publication/review dates.
  - List verified institutional certifications, open-source contributions, or customer affiliations ONLY with explicit permission and verifiable proof; never display unapproved logo walls.
  - Surface clear product architecture and security whitepapers (`Security & Trust Center`) linked from primary navigation or footer.
- **Verification Check**: Editorial, legal, and technical authority pages include named authorship/ownership metadata and verifiable credentials.

### Guideline 4: Show That Honest and Trustworthy People Stand Behind Your Site
- **Empirical Basis**: Human accountability reduces perceived institutional distance and signals willingness to stand behind product commitments.
- **UI & Engineering Specification**:
  - Provide a real leadership/team page or founder statement with authentic photographs (never AI-generated synthetic portraits masquerading as real employees), accurate roles, and direct organizational channels.
  - Publish transparent incident post-mortems, public status history (`status.<domain>`), and candid product limitations rather than claiming perfection.
  - Use plain, verifiable customer testimonials attributed to real named individuals and verifiable organizations (with permission), never generic first-name-only stock quotes.
- **Verification Check**: Zero synthetic/stock portraits presented as team members or customers; public status/trust history and real organizational leadership are accessible.

### Guideline 5: Make It Easy to Contact You
- **Empirical Basis**: Hiding contact paths behind circular chatbots or unmonitored forms signals that an organization intends to evade post-purchase accountability.
- **UI & Engineering Specification**:
  - Expose at least two direct, human-reachable contact channels (for example, monitored support email, live support queue with published operating hours, phone number, or dedicated privacy/security emails such as `privacy@` and `security@`) within 1 click from every page.
  - State expected response SLAs clearly on every support form (for example, `"Typical response time: under 4 business hours"`), and immediately emit a confirmation ticket ID plus email receipt upon submission.
  - Never trap authenticated or billing-dispute users inside an infinite automated bot loop without a visible `"Talk to a human"` escalation path.
- **Verification Check**: Contact page is reachable in 1 click from the persistent footer/header, displays real channels and SLAs, and issues verifiable confirmation IDs.

### Guideline 6: Design Your Site So It Looks Professional (or Is Appropriate for Your Purpose)
- **Empirical Basis**: Visual craft acts as a rapid peripheral heuristic for engineering rigor and operational stability (the Aesthetic-Usability Effect). Inconsistent typography, broken alignment, or cluttered layouts trigger immediate suspicion.
- **UI & Engineering Specification**:
  - Enforce strict Layer 2 visual foundations (modular typographic scale, consistent spacing grid, verified WCAG 2.2 AA / APCA contrast, cohesive elevation tokens) and Layer 3 W3C DTCG design tokens across every route, including legal, billing, authentication, and error pages.
  - Eliminate visual jarring transitions between marketing pages, hosted checkout, and authenticated dashboards (consistent brand header, typography, and color tokens).
  - Ensure zero layout shift (`CLS <= 0.1`), crisp high-DPI vector icons/logos, and zero clipped or overlapping elements across `320px` to `1440px+` viewports.
- **Verification Check**: Visual regression suite and responsive layout audit pass across marketing, checkout, auth, and error states with zero unstyled fallbacks.

### Guideline 7: Make Your Site Easy to Use — and Useful
- **Empirical Basis**: Functional friction erodes trust faster than visual polish builds it. If basic tasks fail or confuse users, users generalize incompetence to data security and billing integrity.
- **UI & Engineering Specification**:
  - Optimize primary user tasks for minimal Time-to-Value (TTV), predictable navigation, clear inline form validation, and WCAG 2.2 AA keyboard and screen-reader operability.
  - Maintain Core Web Vitals within green thresholds (`LCP <= 2.5s`, `INP <= 200ms`, `CLS <= 0.1`) so every interaction feels responsive and reliable.
  - Provide meaningful empty states, actionable error messages (explaining what happened, why, and how to fix it), and preserved form state on validation error.
- **Verification Check**: Primary user journeys pass task-completion usability testing, CWV budgets, and WCAG 2.2 AA automated + keyboard audits.

### Guideline 8: Update Your Site's Content Often (At Least Show It Has Been Reviewed Recently)
- **Empirical Basis**: Stale copyright years, outdated pricing, or dead changelog entries signal abandonment and unpatched security posture.
- **UI & Engineering Specification**:
  - Display explicit `"Last updated: YYYY-MM-DD"` or `"Last reviewed: YYYY-MM-DD"` timestamps on pricing pages, security documentation, privacy policies, terms of service, and help-center articles.
  - Maintain a live, dated product changelog and status page showing recent maintenance and operational health.
  - Automate staleness alerts in CI or CMS workflows for legal, pricing, and security pages older than 180 days.
- **Verification Check**: All legal, security, pricing, and documentation pages render accurate ISO/localized review dates and zero outdated year references.

### Guideline 9: Use Restraint With Any Promotional Content
- **Empirical Basis**: Aggressive pop-ups, blinking banners, interstitial overlays, and cluttered promotional widgets destroy perceived authority and mimic malware/scam sites.
- **UI & Engineering Specification**:
  - Prohibit full-screen promotional interstitials on initial page load, auto-playing audio/video ads, and exit-intent guilt overlays.
  - Visually and semantically separate any sponsored or promotional placement with clear, high-contrast `"Sponsored"` or `"Advertisement"` labels (never disguised as editorial content or primary navigation).
  - Keep transactional surfaces (login, checkout, security settings, consent dialogs, error pages) 100% free of third-party ads and cross-sell clutter.
- **Verification Check**: Zero promotional overlays on transactional routes; all promotional slots clearly labeled and capped to non-disruptive visual weight.

### Guideline 10: Avoid Errors of All Types, No Matter How Small They Seem
- **Empirical Basis**: Typographical mistakes, broken links, raw stack traces, `NaN` currency values, or `404` legal links cause disproportionate credibility collapse because users infer sloppy engineering underneath.
- **UI & Engineering Specification**:
  - Run automated spellcheck/linting on all UI copy, CI link verification (`0` broken internal/external links), strict TypeScript null-safety so `undefined`/`NaN`/`[object Object]` can never render in UI text, and deterministic currency/date formatting via `Intl.NumberFormat` / `Intl.DateTimeFormat`.
  - Provide calm, branded, actionable error boundaries (`404`, `500`, offline, payment gateway timeout) that preserve user input and never expose raw stack traces or internal SQL/API errors.
- **Verification Check**: Automated CI checks confirm `0` broken links, `0` console errors in E2E critical paths, `0` raw formatting tokens, and verified error-boundary coverage.

---

## 2. Pricing, Billing & Process Transparency Engineering

Commercial surprise is the single fastest driver of chargebacks, regulatory complaints, and permanent brand defection. Pricing and process transparency MUST be engineered into layout and data contracts:

| Transparency Dimension | Mandatory Engineering & UI Specification | Prohibited Failure Pattern |
| :--- | :--- | :--- |
| **All-In Upfront Pricing** | Display the true total cost (base price + mandatory taxes + service/platform fees + estimated shipping) on the product/plan card and cart summary before requesting payment details. | Drip pricing that hides mandatory fees until the final payment step. |
| **Itemized Cost Breakdown** | Render a clean line-item ledger (`Subtotal`, `Estimated Tax`, `Shipping`, `Discounts`, `Total Due Today`) using tabular numerals (`font-variant-numeric: tabular-nums`) and explicit ISO currency code (`USD`, `BRL`, `EUR`). | Lumping undisclosed fees into a vague `"Handling & Fees"` total without explanation. |
| **Adjacent Renewal & Cancellation Terms** | Place plain-language recurring terms directly beside the primary `Subscribe` / `Start Trial` button: exact post-trial price, billing frequency, next charge date, and 1-sentence cancellation policy (`"Renews at $29/month on May 14, 2026. Cancel anytime in Account > Billing in 2 clicks."`). | Burying auto-renewal terms in 10px low-contrast footnotes or off-page Terms of Service links. |
| **Pre-Renewal Notification** | Send proactive email/in-app notice 3–7 days prior to trial-to-paid conversion or annual renewal, including a direct link to manage or cancel the plan. | Silent forced continuity billing after a free trial ends. |
| **Real-Time Process Status** | For multi-step or asynchronous workflows (checkout processing, KYC verification, refund issuance, data export), display deterministic stage indicators, realistic ETA ranges, and live status updates (`role="status"`). | Indefinite spinners with zero progress explanation or silent background failures. |
| **Verifiable Audit Receipts** | Immediately after any purchase, subscription change, cancellation, or privacy action, render an on-screen confirmation with a unique immutable reference ID, exact UTC + local timestamp, itemized summary, and downloadable/emailed receipt. | Unverifiable toast messages that vanish after 3 seconds with no persistent record. |

---

## 3. Perceived Security Feedback in Critical Flows

Security engineering (TLS 1.3, HSTS, PCI-DSS tokenization, Argon2id/Passkeys, least-privilege IAM) is necessary but insufficient: users must also **accurately perceive** that sensitive moments are protected, without theatrical fake security gimmicks.

### 3.1 Payments & Checkout (Baymard Institute Standards)
Baymard Institute usability testing consistently demonstrates that users evaluate checkout security primarily through **visual framing and input polish** rather than technical URL inspection:

1. **Visual Encapsulation of Credit Card Inputs**:
   - Group sensitive payment fields (`Card number`, `Expiration date`, `Security code / CVC`, `Cardholder name`) inside a distinct, visually encapsulated container (`background: var(--color-surface-subtle)`, `border: 1px solid var(--color-border-strong)`, generous padding, subtle lock icon in the container header) clearly separated from shipping or promotional fields.
   - Use PCI-compliant hosted iframes (such as Stripe Elements, Adyen Drop-in, or Braintree Hosted Fields) styled with matching design tokens so focus rings, typography, and error states remain cohesive and accessible.
2. **Calm, Authoritative Security Microcopy vs. Tacky Fake Seals**:
   - Place concise, factual microcopy inside the encapsulated payment header: `"Encrypted TLS connection • Card details are tokenized directly by [Payment Processor] and never stored on our servers."`
   - **Prohibited**: Flashing padlock GIFs, self-authored `"100% HACK-PROOF!"` clipart badges, unclickable Norton/McAfee/PCI logos, or redundant padlock icons inside every individual input field. Real processor marks (Visa, Mastercard, Elo, Pix, Apple Pay) are shown cleanly as accepted payment methods, not loud security theater.
3. **Tokenization & Saved-Card Clarity**:
   - When offering to save a payment method, keep the `"Save card for faster future checkout"` checkbox **unchecked by default** (unless required for an explicit recurring subscription, in which case state why it is stored).
   - Display saved cards strictly as brand + masked last 4 digits + expiration (`"Visa ending in 4242 • Exp 08/2028"`) with a 1-click `Remove card` button.
4. **Clear Recurring Billing Summary**:
   - Directly above the final `Pay $X.XX` button, restate the exact amount charged today, the recurring schedule (if applicable), and the refund/cancellation window. Label the submit button with the exact action and currency amount (`"Pay $49.00"` or `"Start 14-day free trial"`), never ambiguous `"Continue"` on the final charge step.

### 3.2 Credentials & Authentication
1. **Passkeys / WebAuthn as Primary Frictionless Path**:
   - Offer Passkeys (`WebAuthn` / FIDO2 biometric or hardware keys) as a first-class sign-in and MFA method with plain-language onboarding (`"Sign in faster with Face ID, Touch ID, or device PIN — no password to remember or phish."`).
   - Support standard password manager autofill (`autocomplete="username"`, `autocomplete="current-password"`, `autocomplete="new-password"`, `autocomplete="one-time-code"`) and NEVER block paste (`onPaste`) in password or 2FA fields.
2. **Real-Time `zxcvbn` Entropy Feedback**:
   - Replace arbitrary brittle complexity rules (`"Must contain 1 uppercase, 1 symbol, no repeating chars"`) with NIST SP 800-63B aligned length minimums (`>= 12` characters, supporting up to `64+` characters and spaces) paired with real-time `zxcvbn` strength estimation.
   - Communicate strength using both color and explicit text (`Weak`, `Fair`, `Strong`, `Very strong`) plus actionable `zxcvbn` suggestions (`"Avoid common dictionary words or add another unrelated word"`), announced politely via `aria-live="polite"`.
   - Check candidate passwords against breached-password APIs using k-anonymity (HIBP SHA-1 prefix range) before account creation.
3. **Active Session Inventory & 1-Click Remote Revoke**:
   - Provide an `Account > Security > Active Sessions` table listing every active session's device/browser, approximate city/region, IP address (masked or toggleable), last active timestamp, and `"Current session"` badge.
   - Include a 1-click `Sign out` button per session and a `Sign out all other devices` action with immediate token invalidation.
4. **Suspicious Login Alerts**:
   - Trigger out-of-band email/push alerts on sign-in from a new device, impossible travel, or MFA change, displaying exact timestamp, device, approximate location, and two clear actions: `"Yes, this was me"` and `"Secure my account"` (leading directly to session revocation and credential reset).

### 3.3 Permissions & OAuth Scopes
1. **Just-in-Time Contextual Pre-Prompt**:
   - Never fire native browser/OS permission dialogs (`Notifications`, `Geolocation`, `Camera`, `Microphone`, `Clipboard`) on initial page load.
   - Trigger permissions strictly in response to an explicit user action, preceded by a calm in-app pre-prompt explaining the **exact user benefit** and **what happens if declined** (for example, `"Allow location access to sort nearby pickup lockers by distance. You can also enter your ZIP code manually."`).
   - Provide equal-weight `Continue` and `Not now` controls; if the user selects `Not now`, do not trigger the OS prompt and do not re-prompt aggressively.
2. **Granular Least-Privilege OAuth Scopes**:
   - Request the minimum OAuth scopes required for the immediate task (incremental authorization) rather than demanding broad read/write access upfront.
   - On OAuth consent and connected-apps screens, translate technical scope strings (`calendar.events.readonly`) into plain-language capability bullets (`"View your upcoming calendar events — cannot edit or delete events"`), show last-used timestamps, and provide a 1-click `Disconnect` button.

### 3.4 Irreversible & High-Stakes Actions
Actions that permanently delete data, revoke organization-wide access, transfer ownership, or trigger large financial disbursements require **deliberate friction** (ethical friction, never sludge):

1. **Explicit Impact Summary**:
   - Before execution, render a structured modal listing the **exact affected resources and counts** (for example, `"Deleting workspace 'Acme Prod' will permanently remove 14 projects, 38 API keys, and 4,210 stored records. Billing will stop immediately."`).
2. **Typed Confirmation or Re-Authentication**:
   - For destructive irreversible actions, require typing the exact resource identifier (for example, `"Type acme-prod to confirm"`) or completing fresh Passkey/password re-authentication. Never rely solely on a generic `"Are you sure? [Cancel] [OK]"` dialog.
   - Label the primary destructive button with the exact verb and object (`"Permanently delete workspace"`), visually styled with semantic danger tokens, and place initial keyboard focus on the safe `Cancel` button (never pre-focusing the destructive button).
3. **Cooling-Off & Soft-Delete Recovery Windows**:
   - Wherever legally and technically feasible (outside immediate LGPD Art. 18 deletion execution), implement a recoverable soft-delete grace period (for example, 14–30 days in Trash with an explicit `"Undo"` toast and scheduled permanent purge date) so accidental human error is reversible.

---

## 4. AI Interface Explainability & Calibrated Trust

Grounded in the **Google PAIR *People + AI Guidebook*** and **Amershi et al. (CHI) *Guidelines for Human-AI Interaction***, AI interfaces MUST cultivate **calibrated trust** — helping users know accurately when to rely on AI output and when to verify or override it. Over-trusting hallucinated output is just as harmful as distrusting valid automation.

| Human-AI Trust Pillar | Concrete UI & Engineering Specification | Anti-Pattern to Eliminate |
| :--- | :--- | :--- |
| **1. Transparent AI Disclosure** | Clearly label AI-generated content, summaries, chat responses, and automated decisions with a persistent semantic badge (for example, `"AI-generated summary"` or `"Automated recommendation"`), stating the model's scope and known limitations upfront (Amershi G1–G2). | Anthropomorphic personas that pretend to be human agents or hide automated decision-making behind ambiguous `"Expert Assistant"` branding. |
| **2. Calibrated Confidence & Uncertainty Indicators** | Surface explicit uncertainty when model confidence is low, context is incomplete, or inputs fall outside training/retrieval scope (for example, `"Low confidence — 2 conflicting policy documents found"` or `"No verified source found in workspace"`). Reserve numeric scores strictly for statistically calibrated probabilities with plain-language bands; never display uncalibrated arbitrary `"98% match"` percentages. | Confident, authoritative prose for unverified guesses or fabricated precision that masks model hallucination. |
| **3. Inline Source Citations & Click-to-Verify Provenance** | For every factual claim, RAG summary, or data extraction, attach numbered inline citation chips linking directly to the exact underlying document, page/line excerpt, timestamp, or SQL query result so users can verify provenance in 1 click. | Unsourced wall-of-text answers forcing users to manually hunt for whether a claim is grounded or invented. |
| **4. One-Click Human Edit, Override & Undo** | Keep the human in control (Amershi G8–G9): every AI-drafted action, form autofill, classification, or code diff MUST support direct inline editing, 1-click `Revert / Undo`, and granular accept/reject controls before committing external side effects. | Auto-executing irreversible emails, purchases, or database mutations from probabilistic AI output without explicit human approval. |
| **5. Explicit Opt-In / Opt-Out for Model Training** | Decouple core product usage from training foundation models on user inputs. Default enterprise and sensitive workspaces to **opt-out (`false`)**; provide a dedicated, plain-language toggle in `Settings > Privacy & AI` explaining exactly what data is retained, for how long, and whether human reviewers inspect it, honoring LGPD Art. 7 & Art. 20 (right to review automated decisions). | Silently enrolling user prompts, uploaded documents, or customer records into model training via buried Terms of Service updates. |

---

## 5. Reference Markup: Encapsulated Payment Container & Calibrated AI Provenance

### 5.1 Baymard-Compliant Payment Input Encapsulation
```html
<section
  aria-labelledby="payment-section-heading"
  style="background: var(--color-surface-subtle); border: 1px solid var(--color-border-strong); border-radius: var(--radius-md); padding: 20px;"
>
  <header style="display: flex; align-items: center; justify-content: space-between; margin-bottom: 12px;">
    <h2 id="payment-section-heading">Payment details</h2>
    <span aria-label="Encrypted TLS connection">TLS 1.3 Encrypted</span>
  </header>
  <p id="payment-security-note">
    Card details are tokenized directly by our PCI-DSS Level 1 processor and are never stored on our servers.
  </p>
  <div role="group" aria-describedby="payment-security-note">
    <!-- PCI hosted iframe mounts here using matching Design System tokens -->
  </div>
  <p class="recurring-summary">
    <strong>Total due today: $49.00 USD.</strong> Renews monthly on the 14th.
    Cancel anytime in Account &gt; Billing in 2 clicks.
  </p>
  <button type="submit" class="btn-primary">Pay $49.00 USD</button>
</section>
```

### 5.2 Calibrated AI Output With Verifiable Provenance & Human Override
```html
<article aria-label="AI-generated policy summary" data-ai-generated="true">
  <header>
    <span class="badge-ai">AI-generated summary</span>
    <span class="badge-confidence" data-confidence="medium">
      Medium confidence — verify highlighted clause
    </span>
  </header>
  <p>
    Enterprise workspaces retain audit logs for 365 days by default
    <a href="#source-doc-sec-4" aria-label="Verify source 1: Security Policy Section 4">[1]</a>.
  </p>
  <footer role="group" aria-label="Review AI output">
    <button type="button" data-action="edit-inline">Edit text</button>
    <button type="button" data-action="revert-original">Undo AI draft</button>
    <a href="/settings/privacy-ai">Manage AI training preferences (Off by default)</a>
  </footer>
</article>
```

---

## 6. Anti-Patterns & Failure Modes

| Failure Mode | User & Business Consequence | Engineering Remediation |
| :--- | :--- | :--- |
| **Fake Security Theater** (animated padlocks, unverified `"100% Secure"` PNGs) | Triggers scam heuristics among security-literate buyers and lowers checkout conversion (Baymard). | Replace with clean visual encapsulation of hosted PCI inputs and concise, factual TLS/tokenization microcopy. |
| **Hostile Password Rules & Paste Blocking** | Forces weak predictable patterns, breaks password managers, and increases support lockouts. | Adopt Passkeys + `>= 12`-char minimum + `zxcvbn` feedback + k-anonymity breach check + allow paste everywhere. |
| **On-Load Permission Ambush** | High OS-level permanent denial rates (`> 80%`) and immediate loss of trust. | Gate every browser/OS permission behind a contextual user action and a calm in-app pre-prompt. |
| **Uncalibrated AI Certainty** | Users act on fabricated legal, medical, or financial errors, causing direct harm and liability. | Enforce citation-backed provenance, explicit uncertainty states, 1-click human override, and LGPD Art. 20 review paths. |
| **Silent Auto-Renewal & Hidden Fees** | Spike in chargebacks, regulatory fines, and permanent brand attrition. | Display all-in upfront pricing, adjacent renewal terms, pre-renewal reminders, and parity self-service cancellation. |
