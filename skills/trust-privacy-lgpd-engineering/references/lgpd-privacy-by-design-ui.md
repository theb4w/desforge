# Privacy by Design & LGPD Compliance UI Reference

Privacy compliance is not a legal footer bolted onto a finished application — it is a core architectural property of data flows, state defaults, UI hierarchy, and audit logging. This reference manual operationalizes **Ann Cavoukian's 7 Foundational Principles of Privacy by Design** alongside Brazil's **`Lei nº 13.709/2018`** (**`Lei Geral de Proteção de Dados`** — LGPD) into deterministic UI/UX specifications, legal-basis mappings, self-service Data Subject Rights workflows, and machine-readable consent receipts.

---

## 1. Ann Cavoukian's 7 Foundational Principles of Privacy by Design

Every product feature, telemetry pipeline, form, and consent experience MUST implement all **7 Foundational Principles of Privacy by Design**. Zero principles may be skipped.

### Principle 1: Proactive not Reactive; Preventative not Remedial
- **Architectural Meaning**: Anticipate and prevent privacy-invasive events before they occur rather than patching leaks or regulatory violations after deployment.
- **UI/UX & Engineering Implementation**:
  - Execute a Privacy Impact Assessment (PIA / RIPD) and data-inventory review during design review before any new form field, third-party SDK, or analytics event is merged.
  - Enforce Content Security Policy (CSP) allowlists and tag-manager blocking gates in code so unapproved third-party tracking scripts cannot execute in production.
  - Run automated CI checks verifying zero non-essential cookies or tracking requests fire on cold page load prior to explicit consent.

### Principle 2: Privacy as the Default Setting
- **Architectural Meaning**: If an individual takes zero action, their personal data remains maximally protected automatically — no opt-out gymnastics required.
- **UI/UX & Engineering Implementation**:
  - Initialize all non-essential consent categories (`analytics`, `functional`, `marketing`), marketing email subscriptions, public profile visibility, and AI model-training toggles to `false` by default.
  - Disable third-party ad pixels, cross-site identifiers, and session-replay recorders until an explicit, logged opt-in state is present.
  - Apply strict data retention TTLs (Time-to-Live) and automatic anonymization/deletion jobs by default on logs and inactive records.

### Principle 3: Privacy Embedded into Design
- **Architectural Meaning**: Privacy is built directly into component APIs, database schemas, and design systems — not appended as a post-hoc modal or legal disclaimer.
- **UI/UX & Engineering Implementation**:
  - Embed consent-state hooks (`useConsent()`) directly into the application's analytics, media-embed, and marketing wrapper components so no engineer can accidentally fire a tracking call without checking consent state.
  - Partition personal data (PII) from operational telemetry at the schema level (pseudonymized UUIDs, zero raw emails/CPFs in URL query strings or client-side analytics payloads).
  - Include privacy tokens and parity button variants inside the core Design System so teams cannot ship asymmetric consent banners.

### Principle 4: Full Functionality — Positive-Sum, not Zero-Sum
- **Architectural Meaning**: Reject the false dichotomy between privacy and utility; deliver full core product functionality without coercing users into surrendering unnecessary personal data.
- **UI/UX & Engineering Implementation**:
  - Guarantee 100% access to core product features, account management, purchasing, and customer support when the user selects `Reject non-essential` on Layer 1.
  - Prohibit cookie walls or degraded-experience punishment (such as artificial slowdowns or broken layouts) for users who decline behavioral tracking.
  - Use privacy-preserving, cookieless, aggregated telemetry for essential product reliability instead of invasive cross-site surveillance.

### Principle 5: End-to-End Security — Full Lifecycle Protection
- **Architectural Meaning**: Protect personal data from the moment of UI collection through transmission, storage, processing, and verified destruction.
- **UI/UX & Engineering Implementation**:
  - Enforce TLS 1.3 in transit, authenticated encryption at rest, field-level encryption for sensitive attributes (LGPD Art. 11), and short-lived scoped tokens.
  - Mask sensitive inputs (`CPF`, `CNPJ`, card numbers, recovery codes) appropriately, prevent sensitive fields from leaking into browser history, `localStorage`, or crash-reporting breadcrumbs (`Sentry`/`Datadog` scrubbing).
  - Execute cryptographic erasure or verified hard deletion across primary databases, replicas, search indexes, and backups within documented SLAs upon Art. 18 deletion requests.

### Principle 6: Visibility and Transparency — Keep It Open
- **Architectural Meaning**: Every data collection, processing purpose, third-party processor, and automated decision must remain observable and verifiable by both users and independent auditors.
- **UI/UX & Engineering Implementation**:
  - Publish a 3-layer Privacy Notice (Section 4.2), a live Subprocessor Registry naming every third-party entity receiving personal data, and a verifiable versioned `ConsentReceipt` for every consent change.
  - Surface just-in-time contextual explanations right beside sensitive inputs explaining why the field is needed and how long it is kept.
  - Expose clear timestamps, policy version numbers, and Data Protection Officer (DPO, LGPD Art. 41) contact information on every privacy surface.

### Principle 7: Respect for User Privacy — Keep It User-Centric
- **Architectural Meaning**: Architect interfaces around the user's autonomy, offering clear defaults, timely notices, and frictionless self-service rights controls.
- **UI/UX & Engineering Implementation**:
  - Provide a dedicated `Privacy & Data Controls` portal implementing all 9 LGPD Art. 18 Data Subject Rights without requiring phone calls, notarized letters, or hidden email chains.
  - Guarantee strict visual and click-depth parity between granting and refusing or revoking consent (`Accept all` vs. `Reject non-essential`).
  - Write all privacy microcopy in clear, accessible plain language (grade 8 reading level) avoiding legalese obfuscation.

---

## 2. LGPD (`Lei nº 13.709/2018` — `Lei Geral de Proteção de Dados`) UX & Engineering Translation

### 2.1 Legal Bases Mapped Directly to UI Design (Art. 7 & Art. 11)

Never default blindly to "Consent" for every processing activity, and never abuse "Legitimate Interest" to hide surveillance marketing. Map every data operation to its true LGPD legal basis before designing the UI:

| LGPD Legal Basis | Statutory Citation | Valid Product Examples | Mandatory UI & Engineering Pattern | Prohibited Misuse |
| :--- | :--- | :--- | :--- | :--- |
| **Contract Execution** | Art. 7, V | Authentication session cookies, shopping cart state, payment processing, order delivery, core SaaS workspace persistence. | Always active as `Strictly Necessary`; disclose transparently in Layer 2/3 notices and Preference Center (`locked on`, `aria-disabled="true"`). **Do NOT ask for consent** to run strictly necessary contract mechanisms. | Bundling marketing analytics or retargeting pixels inside `Strictly Necessary`. |
| **Legal or Regulatory Obligation** | Art. 7, II | Tax invoice (`NF-e`) issuance requiring CPF/CNPJ, anti-money-laundering (AML/KYC) retention, statutory accounting records. | State the exact statutory reason inline beside the form field (`"Required for Brazilian tax invoice issuance"`). Retain strictly for the statutory window and disclose why immediate deletion cannot override legal retention. | Collecting optional demographic data while claiming it is "required by law". |
| **Legitimate Interest** | Art. 7, IX & Art. 10 | Fraud prevention, DDoS/bot mitigation, first-party security telemetry, narrowly scoped B2B service notices with documented Legitimate Interest Assessment (LIA). | Document LIA internally; disclose clearly in Privacy Notice; provide a **frictionless, 1-click Opt-Out** control where applicable (Art. 18 §2º). | **NEVER** use Legitimate Interest for cross-site behavioral advertising, third-party ad retargeting, data brokering, or Sensitive Personal Data (Art. 11 forbids Legitimate Interest for sensitive data). |
| **Explicit Consent** | Art. 7, I & Art. 8 | Behavioral analytics, third-party advertising pixels, marketing newsletters, personalized recommendations, AI model training on user data. | Explicit opt-in (`false` by default), granular by purpose, Layer 1 visual and click-depth parity (`Accept all` vs. `Reject non-essential`), logged in an immutable `ConsentReceipt`, 1-click revocable. | Pre-checked boxes, browse-wrap `"By using this site you consent"`, or cookie walls blocking core services. |
| **Sensitive Personal Data** | Art. 5, II & Art. 11 | Racial/ethnic origin, religious belief, political opinion, union membership, health/biometric/genetic data, sexual life. | Requires **specific, highlighted, separate consent** (Art. 11, I) with elevated visual prominence and field-level encryption, OR narrow non-consent legal bases (Art. 11, II). Never bundle sensitive data consent with general marketing or terms of service. | Relying on Legitimate Interest (prohibited under Art. 11) or silent inference from behavioral tracking. |
| **Children & Adolescents** | Art. 14 | Any service directed to or knowingly used by minors under 18 (strict parental/legal guardian consent required for children under 12 per Art. 14 §1º). | Age-appropriate plain-language visual notices, verified parental/guardian consent flow, zero behavioral profiling or targeted ads for minors. | Allowing minors to self-consent to marketing or data sharing. |

### 2.2 Valid Consent Engineering Standard (LGPD Art. 5 XII & Art. 8)

Under LGPD Art. 5 XII and Art. 8, consent is **legally void** unless it satisfies all seven verifiable properties:

1. **Free**: No coercion, no cookie wall blocking core contract access, and no degraded service for refusing non-essential tracking.
2. **Informed**: Plain-language disclosure of the controller's identity, exact processing purposes, data categories, retention periods, third-party sharing, and consequences of refusal.
3. **Unambiguous**: Requires a clear, affirmative user action (clicking `Accept all` or toggling an explicit opt-in switch and clicking `Save preferences`). Scrolling, dismissing via `X`, or continuing to browse MUST NEVER be treated as consent.
4. **Purpose-Specific**: Each distinct purpose (`Analytics`, `Functional`, `Marketing`) is described separately; generic blanket clauses (`"To improve your experience and for partner purposes"`) are void under Art. 8 §4º.
5. **Granular**: Users can enable or disable each non-essential purpose independently without all-or-nothing bundling.
6. **Verifiable**: The controller bears the legal burden of proof (Art. 8 §2º). Every consent decision MUST generate an immutable server-backed `ConsentReceipt` storing policy version, timestamp, categories, and collection surface.
7. **As Easy to Revoke as to Grant (Art. 8 §5º)**: Revocation MUST be free, expedited, and reachable in 1 click from a persistent footer/settings link (`"Privacy & Cookie Preferences"`).

### 2.3 Strict Visual & Click-Depth Parity Rule (Layer 1 Release Gate)

Every Layer 1 consent banner or dialog MUST enforce mathematical parity between acceptance and rejection:

| Attribute | `Accept all` Button | `Reject non-essential` Button | Release Gate Status |
| :--- | :--- | :--- | :--- |
| **Layer Presence** | Present on Layer 1 | Present on Layer 1 (never buried inside `Manage preferences`) | Mandatory |
| **Click Depth** | 1 click | 1 click | Mandatory |
| **Button Dimensions** | Identical height, min-width, padding (`>= 44px` touch height) | Identical height, min-width, padding (`>= 44px` touch height) | Mandatory |
| **Visual Weight & Color** | Identical fill/border token, identical contrast ratio (`>= 4.5:1` text, `>= 3:1` boundary) | Identical fill/border token, identical contrast ratio (`>= 4.5:1` text, `>= 3:1` boundary) | Mandatory |
| **Typography** | Identical font family, size, weight, letter-spacing | Identical font family, size, weight, letter-spacing | Mandatory |
| **Third Action (`Manage preferences`)** | Neutral secondary/outline button or clearly labeled button on Layer 1 | Opens accessible Modal Preference Center with all non-essential switches defaulting to `false` | Mandatory |

---

## 3. Complete Data Subject Rights Control Panel (LGPD Art. 18 — All 9 Rights)

Under LGPD Art. 18, the Data Subject has **9 distinct statutory rights** exercisable at any time via a clear, accessible UI (`Account > Privacy & Data Rights` plus a public web form for unauthenticated visitors). Every single right below MUST be engineered as a concrete workflow:

| # | LGPD Art. 18 Right | Self-Service UI Workflow | Backend & SLA Engineering Contract | Verification Receipt |
| :-: | :--- | :--- | :--- | :--- |
| **1** | **Confirmation of Existence of Processing** (Art. 18, I) | Instant status card on the Privacy Portal (`"We currently process your personal data across 3 active purposes"`) plus 1-click `"Download Processing Confirmation"` button. | Query identity index across primary store and active processors; deliver immediate simplified confirmation (Art. 19, I) or full declaration within 15 days (Art. 19, II). | Timestamped PDF/JSON confirmation with controller CNPJ and request ID. |
| **2** | **Access to Personal Data** (Art. 18, II) | Interactive `"View My Data"` ledger grouped by category (Identity, Billing, Activity, Consents, Shared Entities) with search/filter and full export trigger. | Assemble complete snapshot of stored personal data, origins, processing criteria, and retention periods; authenticate via active session or re-auth before revealing PII. | Complete human-readable report + machine-readable archive within statutory SLA. |
| **3** | **Correction of Incomplete, Inaccurate, or Outdated Data** (Art. 18, III) | Inline self-service profile editor for mutable fields (`Name`, `Email`, `Phone`, `Address`) + structured `"Request Correction"` ticket for verified/locked fields (`CPF`, `Tax ID`, `KYC records`). | Immediate atomic update with optimistic UI + audit log for self-editable fields; propagate updates to connected subprocessors via event bus. | Confirmation banner + email receipt logging updated fields and timestamp. |
| **4** | **Anonymization, Blocking, or Deletion of Unnecessary/Excessive Data** (Art. 18, IV) | Granular `"Request Data Minimization / Blocking"` form allowing users to select specific datasets or non-essential records they deem excessive or non-compliant. | Flag target records as `blocked` immediately (halting active processing), run automated compliance review, and execute cryptographic anonymization or deletion with status tracking. | Case ID with stage tracker (`Received` -> `Blocked` -> `Anonymized/Deleted`). |
| **5** | **Data Portability** (Art. 18, V) | 1-click `"Export Portable Copy"` control letting users select structured machine-readable formats (`JSON` or `CSV`) for their provided and observed account data. | Asynchronous export worker generates signed, time-limited, encrypted download archive excluding trade secrets while preserving full user-provided structured records; notify via email when ready. | Downloadable `JSON`/`CSV` bundle + SHA-256 checksum + expiration timestamp. |
| **6** | **Deletion of Personal Data Processed With Consent** (Art. 18, VI) | Dedicated `"Delete Consent-Based Data"` and `"Delete Account & Personal Data"` controls displaying exact data categories to be erased plus any narrow statutory retention exceptions (Art. 16, such as tax invoices). | Cascade deletion across primary DB, analytics, search indexes, and subprocessor deletion webhooks; retain only strictly required Art. 16 legal-obligation records in isolated archival storage. | Immutable deletion certificate listing purged categories and statutory retention citations (if any). |
| **7** | **Information on Public & Private Entities With Which Data Is Shared** (Art. 18, VII) | Live `"Who Receives Your Data"` table inside the Privacy Portal listing every public and private third party (payment processor, cloud host, email provider, analytics vendor), exact data shared, legal basis, country/international transfer mechanism (Art. 33), and vendor privacy link. | Backed by version-controlled `subprocessors.json` manifest updated prior to any new vendor integration. | Accessible in-app view + downloadable snapshot tied to current policy version. |
| **8** | **Information on Possibility of Denying Consent & Exact Consequences** (Art. 18, VIII) | Inline `"What happens if I decline?"` disclosure directly inside every consent dialog and per-category preference accordion (for example, `"If you decline Analytics, all core features continue working identically; we simply will not measure feature usage on your session."`). | Copy-validated in design review to guarantee factual accuracy and zero coercive exaggeration or confirmshaming. | Displayed before any consent action and preserved in policy version snapshot. |
| **9** | **Revocation of Consent** (Art. 18, IX) | Persistent footer link (`"Privacy & Cookie Preferences"`) + `Account > Privacy` switches allowing 1-click `Reject non-essential` or per-category toggle off at any time. | Immediately stops non-essential SDKs, deletes non-essential client cookies/storage keys, emits a new `ConsentReceipt` (`method: "revocation"`), and triggers downstream opt-out webhooks. | Updated `ConsentReceipt` ID displayed in UI and persisted in audit log. |

---

## 4. Data Minimization, Layered Privacy Notices & Consent Receipt Schema

### 4.1 Data Minimization in Forms
- **Strict Necessity Audit**: Every form input MUST pass the necessity test: *"Can the user complete this exact task without providing this field?"* If yes, remove the field from the form.
- **Progressive Collection**: Do not request phone numbers, birthdates, company sizes, or tax IDs during initial newsletter sign-up or free-trial creation; collect them only at the exact workflow stage where they become legally or contractually necessary (for example, CPF at tax-invoice checkout).
- **Just-in-Time Field Purpose Microcopy**: Attach concise helper text (`aria-describedby`) beneath every sensitive input explaining *why* it is requested and *who* sees it (for example, `"Used only to issue your electronic tax invoice (NF-e). Never shared for marketing."`).
- **Explicit Optional Marking**: Mark optional fields explicitly (`(Optional)`) rather than cluttering required fields or tricking users into thinking optional profiling fields are mandatory.

### 4.2 Layered Privacy Notices (3-Layer Architecture)
Never dump a 12,000-word legal wall as the sole privacy disclosure. Implement a structured **3-Layer Privacy Notice**:

1. **Layer 1 — Just-in-Time Scannable Summary**: Rendered directly at the point of data collection (consent banner, signup form, checkout, AI prompt). Maximum 2–3 plain-language sentences summarizing what is collected, primary purpose, third-party sharing status, and immediate control links.
2. **Layer 2 — Structured Plain-Language Privacy Guide**: Interactive accordion or scannable card grid organized by user questions (*What we collect*, *Why we process it*, *Legal bases under LGPD*, *Who we share it with*, *How long we keep it*, *Your 9 Art. 18 rights*). Zero legalese.
3. **Layer 3 — Complete Legal Privacy Policy + Art. 41 DPO Contact**: Full versioned statutory text (`version: "2026.04"`, effective date, diff changelog of prior versions), complete corporate controller details, international transfer safeguards (Art. 33), and direct public contact for the **Data Protection Officer (DPO, LGPD Art. 41)** (full name or designated office, dedicated `dpo@<domain>` email, and response SLA).

### 4.3 Verifiable Consent Receipt Audit Schema (JSON Schema)
To satisfy the controller's burden of proof (LGPD Art. 8 §2º), every grant, modification, or revocation MUST persist an immutable audit record conforming to this schema:

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "$id": "https://desforge.dev/schemas/lgpd-consent-receipt.v1.json",
  "title": "LGPD Verifiable Consent Receipt",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "consentId",
    "timestampUtc",
    "policyVersion",
    "categories",
    "locale",
    "method",
    "sourceSurface"
  ],
  "properties": {
    "consentId": {
      "type": "string",
      "format": "uuid",
      "description": "Globally unique immutable identifier for this consent transaction."
    },
    "subjectId": {
      "type": ["string", "null"],
      "description": "Pseudonymized account UUID when authenticated, or null for anonymous sessions."
    },
    "timestampUtc": {
      "type": "string",
      "format": "date-time",
      "description": "ISO 8601 UTC timestamp recorded when the user confirmed the decision."
    },
    "policyVersion": {
      "type": "string",
      "minLength": 1,
      "description": "Exact Privacy Policy and Cookie Notice version presented to the user."
    },
    "categories": {
      "type": "object",
      "additionalProperties": false,
      "required": ["strictlyNecessary", "analytics", "functional", "marketing"],
      "properties": {
        "strictlyNecessary": { "const": true },
        "analytics": { "type": "boolean" },
        "functional": { "type": "boolean" },
        "marketing": { "type": "boolean" }
      }
    },
    "locale": {
      "type": "string",
      "pattern": "^[a-z]{2}(-[A-Z]{2})?$",
      "description": "BCP 47 locale in which the consent notice was rendered (for example, en-US or pt-BR)."
    },
    "method": {
      "type": "string",
      "enum": [
        "banner_accept_all",
        "banner_reject_non_essential",
        "preferences_save",
        "preferences_revocation"
      ]
    },
    "sourceSurface": {
      "type": "string",
      "enum": [
        "layer1_banner",
        "preference_center_dialog",
        "account_privacy_portal",
        "footer_revocation_link"
      ]
    }
  }
}
```

---

## 5. Anti-Patterns & Failure Modes

| Failure Mode | LGPD & Trust Violation | Engineering Remediation |
| :--- | :--- | :--- |
| **Firing Analytics/Ad Scripts Before Opt-In** | Violates LGPD Art. 7 I & Art. 8 (invalid retroactive consent) and Cavoukian Principle 2. | Gate all non-essential scripts behind `consent.categories.<key> === true` and verify zero network beacons on cold load in Playwright CI. |
| **Asymmetric Layer 1 Banner (`Accept` filled primary vs. `Manage` tiny text link)** | Violates free/unambiguous consent (Art. 5 XII) and triggers ANPD/EDPB Visual Interference enforcement. | Enforce identical button token, size, contrast, and 1-click depth for `Accept all` and `Reject non-essential`. |
| **Hiding Marketing Under "Legitimate Interest"** | Invalid legal basis under LGPD Art. 7 IX / Art. 10 and fails LIA balancing test. | Require explicit opt-in consent (`false` by default) for all marketing, ad pixels, and behavioral profiling. |
| **Cookie Wall Blocking Core Service** | Coerced consent is legally void (not free under Art. 5 XII) and violates Cavoukian Principle 4. | Guarantee full core contract functionality when non-essential cookies are rejected. |
| **Email-Only Manual Deletion Maze** | Violates Art. 18 expedited self-service access and Art. 8 §5º easy revocation. | Build the automated Art. 18 Privacy Portal with immediate confirmation receipts and SLA tracking. |
| **Unversioned Boolean Flag (`cookiesAccepted: true`)** | Fails controller burden of proof (Art. 8 §2º) during regulatory audit. | Store full immutable `ConsentReceipt` payloads including `policyVersion`, granular `categories`, `timestampUtc`, and `sourceSurface`. |
