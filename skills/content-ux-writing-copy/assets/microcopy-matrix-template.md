# UI Microcopy & WAI-ARIA Specification Matrix

> **Purpose**: Developer-ready string catalog pairing every UI surface with its `i18n_key`, ICU MessageFormat copy, Baymard UX rationale, and mandatory HTML/WAI-ARIA bindings.  
> **Hard Rules**: Persistent top-aligned `<label>` on every input (zero placeholder-only fields); 3-part blameless errors; explicit `[Verb] + [Object]` buttons; zero confirmshaming.

---

## 1. Form Inputs, Labels, Helpers & Inline Errors

| Surface / Field | `i18n_key` Prefix | Persistent `<label>` | Persistent Helper Text (`aria-describedby`) | 3-Part Actionable Inline Error (`aria-invalid="true"`) | HTML / ARIA Binding Contract |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Work Email** | `auth.email` | `Work email` | `Used for sign-in links and billing receipts.` | `Work email needs an "@" symbol and domain, such as alex@company.com.` | `<label for="work-email">`, `type="email"`, `autoComplete="email"`, `aria-required="true"`, `aria-describedby="email-error email-helper"` |
| **Password (Create)** | `auth.password` | `Password` | `At least 12 characters, including 1 number and 1 symbol.` | `Password needs at least 12 characters and 1 number ({remaining, plural, one {# more character} other {# more characters}} needed).` | `type="password"`, `autoComplete="new-password"`, live checklist bound via `aria-describedby`, explicit `Show password` toggle button (`aria-pressed`) |
| **Company Name (Optional)** | `profile.company` | `Company name (Optional)` | `Shown on PDF invoices for your accounting team.` | `Company name must be 120 characters or fewer. Shorten the name and try again.` | Explicitly marked `(Optional)` per Baymard; `autoComplete="organization"` |
| **Phone Number (Delivery)** | `checkout.phone` | `Mobile phone` | `Used only by the carrier for delivery text updates.` | `Enter a 10-digit phone number including area code, such as 415-555-0192.` | `type="tel"`, `inputMode="tel"`, `autoComplete="tel"`, strip spaces/dashes server-side |

---

## 2. Baymard Checkout & Payment Microcopy

| Checkout Element | `i18n_key` | Production Copy (ICU MessageFormat) | UX / Trust Specification |
| :--- | :--- | :--- | :--- |
| **Guest Checkout Primary Path** | `checkout.guest_cta` | `Continue as guest` | Equal visual prominence to `Sign in`; never force registration prior to payment. |
| **Card Security Container Reassurance** | `checkout.card_trust` | `Encrypted with TLS 1.3 · Card details are processed by Stripe and never stored on our servers.` | Placed inside the card input fieldset directly above `Card number` with decorative padlock (`aria-hidden="true"`). |
| **CVV Label & Disclosure** | `checkout.cvv_label` / `checkout.cvv_help` | Label: `Security code (CVV)`<br>Helper: `3 digits on back of card (4 digits on front for Amex).` | Bound via `aria-describedby`; never rely on hover-only tooltip. |
| **Billing Address Default** | `checkout.same_billing` | `Use shipping address as billing address` | Checkbox checked by default; billing inputs collapsed until unchecked. |
| **Collapsed Promo Code Link** | `checkout.promo_toggle` | `Have a promo or gift code?` | `<button type="button" aria-expanded="false" aria-controls="promo-panel">` to prevent coupon-hunting abandonment. |
| **Payment Declined Error** | `checkout.card_declined` | `Your bank declined the {amount} charge. Check your card details, try another card, or contact your bank to authorize the transaction.` | Blameless 3-part error; preserves all non-sensitive form inputs on retry. |
| **Order Submit Button** | `checkout.place_order` | `Place order — {formattedTotal}` | Explicit verb + object + exact final cost; never `Submit` or `Continue`. |

---

## 3. Top Error Summary Banner (Long Forms `>= 4` Fields)

| Element | `i18n_key` | Production Copy | ARIA / Focus Behavior |
| :--- | :--- | :--- | :--- |
| **Summary Heading** | `form.error_summary_title` | `{count, plural, one {Fix 1 error before continuing} other {Fix # errors before continuing}}` | Container has `role="alert"` and `tabindex="-1"`; move `.focus()` here immediately on failed submit. |
| **Summary Anchor Item** | `form.error_summary_item` | `<a href="#{fieldId}">{fieldLabel}: {shortFix}</a>` | Clicking/activating moves keyboard focus directly to the broken `<input>`. |

---

## 4. Empty States, Loading States & Destructive Dialogs

| State Type | `i18n_key` | Headline | Body Copy | Primary / Secondary Actions |
| :--- | :--- | :--- | :--- | :--- |
| **Empty State (Webhooks)** | `webhooks.empty` | `No webhook endpoints yet` | `Receive real-time payment and deployment events at your HTTPS endpoint with automatic retries.` | Primary: `Create webhook endpoint`<br>Secondary: `Read webhook quickstart` |
| **Empty State (Search Zero Results)** | `search.empty` | `No results for "{query}"` | `Check spelling, remove active filters, or search by invoice ID instead.` | Primary: `Clear all filters` |
| **Long-Running Wait (`> 4 s`)** | `import.loading` | `Importing {count, number} records…` | `Step {currentStep} of {totalSteps} — about {seconds} seconds remaining. You can leave this page; we'll email you when done.` | Secondary: `Cancel import`<br>Container: `aria-live="polite"` |
| **Destructive Confirmation (Irreversible)** | `keys.delete_modal` | `Permanently delete {count, plural, one {1 API key} other {# API keys}}?` | `Services authenticating with {count, plural, one {this key} other {these keys}} will lose access immediately. This action cannot be undone.` | Destructive: `Delete {count, plural, one {1 key} other {# keys}}`<br>Safe Cancel: `Keep {count, plural, one {key} other {keys}}` |
| **Consent / Privacy Banner (LGPD Parity)** | `privacy.banner` | `Choose your analytics preferences` | `Essential cookies keep you signed in. Optional analytics help us measure page speed and fix broken flows. You can change this anytime in Privacy settings.` | Equal-weight buttons: `Accept optional analytics` / `Reject optional analytics` / `Customize preferences` |

---

## 5. Verification Checklist Before Merge

- [ ] Every `<input>`, `<select>`, and `<textarea>` has a visible, top-aligned `<label for="...">`.
- [ ] Every helper text and inline error binds via `aria-describedby`, and invalid fields toggle `aria-invalid="true"`.
- [ ] Zero strings use `+` concatenation; all dynamic counts use ICU `plural` syntax.
- [ ] Every button and link uses `[Specific Verb] + [Specific Object]` with zero `OK`, `Submit`, `Click here`, or confirmshaming copy.
- [ ] Pseudo-localization (`+35%` length expansion) passes with zero clipped labels or overflowing buttons.
