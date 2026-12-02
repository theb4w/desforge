# LGPD Consent Banner, Preference Center & Art. 18 Rights Portal Specification

This production asset defines the complete UX, visual-parity, accessibility, script-gating, and audit-receipt specification for an LGPD-compliant (`Lei nº 13.709/2018` — `Lei Geral de Proteção de Dados`) consent and privacy management system with **zero dark patterns**.

Use this specification alongside the reference React + TypeScript implementation in `assets/ConsentPreferenceCenter.tsx`.

---

## 1. Architecture Overview (Zero-Dark-Pattern Consent Lifecycle)

```text
Cold Page Load
  │
  ├──► Read persisted ConsentReceipt (cookie/localStorage + optional backend sync)
  │      ├──► Valid receipt matching current `policyVersion`?
  │      │      ├──► YES: Do not show Layer 1 banner; initialize ONLY opted-in SDKs.
  │      │      └──► NO:  Block ALL non-essential SDKs (`analytics`, `functional`, `marketing`);
  │      │                render Layer 1 Consent Banner (non-blocking, zero cookie wall).
  │
  ├──► Layer 1 Banner Actions (1-Click Visual & Click-Depth Parity)
  │      ├──► [Reject non-essential] ──► Save `{ analytics: false, functional: false, marketing: false }`
  │      ├──► [Accept all]           ──► Save `{ analytics: true,  functional: true,  marketing: true  }`
  │      └──► [Manage preferences]   ──► Open Modal Preference Center (`role="dialog"`)
  │
  └──► Persistent 1-Click Revocation Entry Point (Footer + Account > Privacy)
         └──► Calls `reopenPreferences()` ──► Opens Modal Preference Center with current saved state;
              saving or clicking `Reject non-essential` immediately halts revoked SDKs and logs a new receipt.
```

---

## 2. Layer 1 Consent Banner Specification

### 2.1 Visual & Click-Depth Parity Contract
1. **Non-Blocking Placement**: Docked cleanly at the bottom of the viewport (`position: fixed; inset-inline: 0; inset-block-end: 0;`) without blurring, locking, or blocking access to core content (zero cookie wall).
2. **Equal-Prominence Action Pair**: `Reject non-essential` and `Accept all` MUST share the exact same button class/design tokens:
   - Identical `background-color`, `color`, `border`, `font-size`, `font-weight`, `min-height: 44px`, and `padding`.
   - Contrast ratio `>= 4.5:1` for button labels and `>= 3:1` for button boundaries in both Light and Dark themes.
3. **Neutral Plain-Language Copy**:
   - Heading: `"Your privacy choices"`
   - Body: `"We use strictly necessary cookies to keep this site secure and working. With your permission, we also use optional cookies for analytics, functionality, and marketing. Core features work identically if you reject optional cookies."`
   - Inline link: `"Read Privacy Notice"` (opens Layer 2/3 Privacy Notice without implying consent).
4. **No Implicit Consent**: Scrolling, clicking outside the banner, or ignoring the banner NEVER counts as consent; non-essential SDKs remain blocked until an explicit click occurs.

---

## 3. Layer 2 Modal Preference Center Specification

### 3.1 Accessibility & Keyboard Contract (WAI-ARIA APG Dialog)
- Container uses `role="dialog"`, `aria-modal="true"`, `aria-labelledby="consent-dialog-title"`, and `aria-describedby="consent-dialog-desc"`.
- Opening the dialog moves keyboard focus programmatically to the dialog heading or close button and traps `Tab` / `Shift+Tab` inside the modal.
- Pressing `Escape` or activating the `Close` button dismisses the dialog **without modifying existing consent** and restores focus to the triggering element (for example, `Manage preferences` or the footer `Privacy & Cookie Preferences` button).
- Each optional category uses a native `<button type="button" role="switch" aria-checked={boolean}>` associated with its label (`aria-labelledby`) and purpose description (`aria-describedby`).

### 3.2 Consent Categories Matrix

| Category Key | Display Label | Default State | Mutable? | LGPD Legal Basis | Consequence of Declining (Art. 18 VIII) |
| :--- | :--- | :---: | :---: | :--- | :--- |
| `strictlyNecessary` | Strictly Necessary | `true` | Locked (`aria-disabled="true"`) | Contract Execution / Legal Obligation (Art. 7 V, II) | Cannot be disabled; required for authentication, CSRF protection, cart state, and storing your privacy choices. |
| `analytics` | Analytics & Performance | `false` | Opt-in switch | Explicit Consent (Art. 7 I) | Zero impact on core functionality; we will not measure page performance or feature usage on your session. |
| `functional` | Enhanced Functionality | `false` | Opt-in switch | Explicit Consent (Art. 7 I) | Core features remain available; optional conveniences such as embedded third-party video players or saved UI layout presets stay off. |
| `marketing` | Marketing & Personalization | `false` | Opt-in switch | Explicit Consent (Art. 7 I) | Zero impact on core functionality; you will not receive interest-based ads or cross-site campaign attribution. |

### 3.3 Modal Action Footer
- `Reject non-essential` (equal-weight parity button)
- `Accept all` (equal-weight parity button)
- `Save preferences` (commits exact switch state and closes modal)

---

## 4. Script-Blocking & Runtime Revocation Gate

1. **Before Opt-In**: Analytics, functional embeds, and marketing tags MUST NOT inject `<script>` tags or fire `fetch`/`sendBeacon` requests unless `receipt.categories[category] === true`.
2. **Immediate Revocation Enforcement**: When a user switches a previously enabled category from `true` to `false` or clicks `Reject non-essential`:
   - Invoke each vendor's disable/opt-out runtime API immediately.
   - Purge non-essential first-party cookies and `localStorage` keys belonging to the revoked category.
   - Persist a new immutable `ConsentReceipt` with `method: "preferences_revocation"` (or `"banner_reject_non_essential"`).

---

## 5. LGPD Art. 18 Data Subject Rights Portal Blueprint

Expose a dedicated route (`/privacy/rights` and `Account > Privacy & Data Rights`) providing direct, self-service workflows for all **9 LGPD Art. 18 rights**:

1. **Processing Confirmation (Art. 18 I)**: Real-time status badge + 1-click downloadable confirmation PDF/JSON.
2. **Data Access (Art. 18 II)**: Categorized data viewer + full archive request with 15-day statutory SLA tracker.
3. **Data Correction (Art. 18 III)**: Direct profile editor + verified correction ticket for locked legal fields.
4. **Anonymization / Blocking / Deletion of Excessive Data (Art. 18 IV)**: Scoped dataset blocking form with status tracker.
5. **Data Portability (Art. 18 V)**: Self-service structured `JSON` / `CSV` export with SHA-256 verification.
6. **Deletion of Consent-Based Data (Art. 18 VI)**: Scoped consent-data purge and full account deletion with transparent Art. 16 legal-retention disclosure.
7. **Third-Party Sharing Registry (Art. 18 VII)**: Live table of all public and private subprocessors, shared data fields, legal bases, and international transfer safeguards (Art. 33).
8. **Consequences of Refusal (Art. 18 VIII)**: Plain-language impact statement displayed inline next to every consent category.
9. **Consent Revocation (Art. 18 IX)**: Persistent footer link (`"Privacy & Cookie Preferences"`) invoking `reopenPreferences()` in 1 click from every page.

---

## 6. Verifiable `ConsentReceipt` Audit Payload Example

```json
{
  "consentId": "c8f1b9c2-4e7a-4b63-9d1a-6a2f8b0e5d31",
  "subjectId": null,
  "timestampUtc": "2026-04-20T14:32:10.000Z",
  "policyVersion": "2026.04",
  "locale": "en-US",
  "method": "banner_reject_non_essential",
  "sourceSurface": "layer1_banner",
  "categories": {
    "strictlyNecessary": true,
    "analytics": false,
    "functional": false,
    "marketing": false
  }
}
```
