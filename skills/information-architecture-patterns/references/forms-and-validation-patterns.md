# Forms, Input Controls & Validation Engineering

Forms are the highest-friction conversion surface in any digital product. Grounded in **Luke Wroblewski** (*Web Form Design: Filling in the Blanks*), **Caroline Jarrett and Gerry Gaffney** (*Forms That Work*), **Baymard Institute** checkout and form usability benchmarks, **Postel's Law** (Robustness Principle), and **WCAG 2.2** (`1.3.5`, `3.3.1–3.3.8`), this manual defines deterministic architectural rules for form layout, control selection, validation timing, input formatting, and multi-step progression.

---

## 1. Single-Column Default Architecture & Visual Chunking

Eye-tracking studies (CXL Institute, Baymard Institute, Luke Wroblewski) consistently prove that **single-column forms are completed `15–20%` faster with significantly fewer skipped fields** than multi-column forms. Multi-column layouts force horizontal Z-pattern eye scanning, create ambiguity over vertical vs. horizontal reading order, and cause users to overlook right-column fields.

### Allowed Inline Pairing Exceptions (Exact Exhaustive List)
Place fields side-by-side on desktop (`>= 640px`) **ONLY** when the paired inputs form a single indivisible mental chunk:
1. `First Name` + `Last Name` (or prefer a single `Full Name` field unless separate billing/legal parsing is strictly required — Baymard reports single `Full Name` reduces field-switching errors).
2. `City` + `State / Province` + `Postal Code` (stack vertically on `< 640px`).
3. `Card Expiration (MM/YY)` + `Security Code (CVV/CVC)`.
4. `Start Date` + `End Date` (or `Min` + `Max` range bounds).

### Semantic Grouping & Field Density Rules
- **Top-Aligned Labels Default**: Always place `<label>` directly above its input (`margin-bottom: 4–6px`). Top-aligned labels minimize eye-fixation distance, prevent horizontal truncation during localization (German/Portuguese strings expand `30–40%`), and adapt seamlessly to mobile viewports. **Never use `placeholder` text as a replacement for a visible `<label>`**—placeholders disappear on focus, break short-term memory, and typically fail `4.5:1` contrast.
- **Semantic `<fieldset>` + `<legend>`**: Group every logically related cluster (`Shipping Address`, `Payment Method`, `Notification Preferences`) inside `<fieldset>` with a concise `<legend>`.
- **Visual Chunking Budget**: Limit each visible `<fieldset>` to `4–6` inputs. If a form exceeds `8–10` required inputs, decompose it into a **Multi-Step Stepper** or apply **Progressive Disclosure** (hide conditional fields—such as `"Company Tax ID"` or `"Different Billing Address"`—until the user activates the triggering control).
- **Explicit Optional vs. Required Marking**: If `>= 80%` of fields are required (the norm), mark ONLY the optional fields with `"(optional)"` in the label text (while keeping `required` / `aria-required="true"` in HTML). If most fields are optional, mark required fields with `"* (required)"` and include a top legend. Never rely on color alone.
- **Field Length Affordance**: Size short fixed-length inputs proportionally to expected content (`Postal Code: 10ch`, `CVV: 6ch`, `Expiry: 8ch`) so field width acts as a visual cue for expected format.

---

## 2. Inline Validation Architecture ("Reward Early, Punish Late")

Validation timing determines whether inline feedback feels helpful or hostile. Following **Luke Wroblewski** and **Mihael Končić's** empirical *"Reward Early, Punish Late"* state machine:

### Deterministic Validation Timing State Machine

| Field State | Trigger Event | Required Behavior | Why |
| :--- | :--- | :--- | :--- |
| **Pristine (Untouched)** | `input` (user typing first attempt) | **DO NOT show error.** Optionally show live positive feedback ONLY for constrained rules (e.g., password strength checklist ticks turning green as criteria are met). | Showing `"Invalid email"` after the user types `"a"` is premature punishment that breaks typing flow and triggers frustration. |
| **First Blur (`onBlur`)** | User leaves the field (`blur`) | **Validate now.** If invalid, render inline error (`aria-invalid="true"`, `aria-describedby="field-error"`). If valid and non-trivial (email, username availability, promo code), show subtle green check. | User has finished their initial input attempt; immediate feedback prevents discovering 6 errors only after clicking Submit. |
| **Invalid (Dirty-Error)** | `input` (user actively fixing error) | **Validate live on every keystroke.** The instant the value becomes valid, **clear the error immediately** and remove `aria-invalid`. | **Reward Early**: instant relief confirms the fix worked before the user even tabs away. |
| **Form Submission (`onSubmit`)** | Submit clicked with `>= 1` invalid fields | Validate all fields; render an **Error Summary Banner** at the top of the form (`role="alert"`, `tabindex="-1"`, focus moved programmatically to summary) listing clickable `<a href="#field-id">` jump links to every invalid field. | Satisfies WCAG 2.2 SC 3.3.1 (Error Identification) and prevents silent off-screen errors on long forms. |

### Error Message Engineering Rules
Every error message MUST contain two parts: **(1) What went wrong** and **(2) How to fix it**, written in neutral, non-blaming language:
- *Bad*: `"Invalid input"` / `"Error 422: regex mismatch"` / `"You forgot to enter your phone number!"`
- *Good*: `"Enter a valid email address, such as name@company.com."` / `"Expiration date must be in MM/YY format and in the future."`

---

## 3. Permissive Parsing & Input Masks (Postel's Law)

> **Postel's Law**: *Be conservative in what you send, be liberal in what you accept.*

Users copy-paste phone numbers, credit cards, postal codes, and national IDs (`SSN`, `CPF`, `VAT`) in dozens of regional formats (`+1 (415) 555-0192`, `415.555.0192`, `4155550192`). Rejecting valid data because of harmless punctuation or whitespace is an engineering defect.

### Engineering Rules for Input Formatting
1. **Normalize on Parse, Format Gently on Display**: Strip whitespace, hyphens, dots, and parentheses before validation and API submission. Never throw `"Do not include spaces or dashes"` errors.
2. **Never Break Paste or Caret Position**: Naive `onChange` regex strippers jump the text cursor to the end of the input when editing a middle digit and silently truncate pasted strings containing spaces (e.g., pasting `"4242 4242 4242 4242"` into `maxLength={16}` cuts off the last 3 digits!). Always set `maxLength` to accommodate formatting characters (`19` for 16-digit cards with 3 spaces; `23` for 19-digit cards) and preserve selection offset when formatting.
3. **Never Block Paste on Password or Email Confirmation Fields**: Blocking `onPaste` violates **WCAG 2.2 SC 3.3.8 (Accessible Authentication)** and breaks password managers.
4. **Never Auto-Tab Between Split Inputs (Except Structured OTP)**: Avoid splitting phone numbers or credit cards across 3–4 separate `<input>` boxes. Use a single `<input>` with soft visual formatting. For 6-digit MFA/OTP codes, prefer a single `autocomplete="one-time-code"` input (or if segmented boxes are used, support full 6-digit paste, `Backspace` crossing backward, and arrow navigation).

---

## 4. HTML `autocomplete` (WCAG 1.3.5) & Mobile `inputmode` Optimization

Correct `autocomplete` attributes satisfy **WCAG 2.2 SC 1.3.5 (Identify Input Purpose)**, unlock browser/password-manager autofill, and cut mobile checkout typing by up to `60%`. Pairing `type` with `inputmode` summons the optimal mobile virtual keyboard without triggering unwanted browser number-spinner quirks (`<input type="number">` is an anti-pattern for credit cards, postal codes, and OTPs because it strips leading zeros and allows `e`/`+`/`-` scientific notation!).

| Field Purpose | `type` | `inputmode` | Canonical `autocomplete` Token | Pattern / Notes |
| :--- | :--- | :--- | :--- | :--- |
| Full Name | `text` | `text` | `name` | Preferred over split First/Last when backend allows |
| First / Last Name | `text` | `text` | `given-name` / `family-name` | Use `spellcheck="false"` |
| Email Address | `email` | `email` | `email` | `autocapitalize="none" autocorrect="off" spellcheck="false"` |
| Phone Number | `tel` | `tel` | `tel` | Accept international `+` prefix and spaces/hyphens |
| Street Address | `text` | `text` | `street-address` (or `address-line1`) | Pair with Places/address autocomplete API + manual override |
| City / State / Postal | `text` | `text` (or `numeric` for US ZIP) | `address-level2` / `address-level1` / `postal-code` | Never force `numeric` globally—UK/CA postal codes are alphanumeric |
| Credit Card Number | `text` | `numeric` | `cc-number` | `maxlength="23"`, auto-detect network (Visa/MC/Amex) from BIN |
| Card Expiration | `text` | `numeric` | `cc-exp` | Single `MM / YY` field (`cc-exp-month` / `cc-exp-year` if split) |
| Card Security Code | `text` | `numeric` | `cc-csc` | `maxlength="4"` (Amex uses 4 digits on front) |
| MFA / SMS / Email OTP | `text` | `numeric` | `one-time-code` | Enables iOS/Android SMS autofill bar automatically |
| New Password | `password` | `text` | `new-password` | Pair with visible show/hide toggle button + live rules checklist |
| Current Password | `password` | `text` | `current-password` | Never block paste or password-manager extensions |
| Currency / Amount | `text` | `decimal` | `off` | Avoid `type="number"` scroll-wheel accidental increments |
| Search Query | `search` | `search` | `off` | Summons "Search" submit key on iOS/Android keyboards |

---

## 5. Control Selection Decision Matrix

Selecting the wrong input control increases interaction cost (extra clicks to inspect hidden options) or violates user expectations about when a setting takes effect.

| Control | Cardinality & Option Count | Immediate Effect vs. Form Submit | When to Use | When NOT to Use |
| :--- | :--- | :--- | :--- | :--- |
| **Radio Group** (`<input type="radio">`) | Mutually exclusive (`1 of N`), `2–5` options | Requires explicit form Submit | Users benefit from scanning and comparing all options simultaneously (e.g., Shipping Speed, Plan Tier) | `> 6` options (bloats vertical height) or multi-select |
| **Segmented Control** | Mutually exclusive (`1 of N`), `2–4` short options | Immediate view/mode switch (no Save button) | Switching chart timeframe (`7D / 30D / 90D`), billing cadence (`Monthly / Annual`), or layout density | Long option labels (`> 15` chars) or `> 4` options |
| **Native `<select>`** | Mutually exclusive (`1 of N`), `6–15` options | Requires form Submit | Known, predictable lists (`State`, `Card Month`, `Role`) where screen space is tight and native mobile wheel/sheet UX is desirable | `<= 5` options (hides choices behind an unnecessary click) or `> 20` options without search |
| **Searchable Combobox** | Mutually exclusive or multi-tag, `> 15` options | Requires form Submit (or live filter apply) | Country selectors (`195+` items), timezones, assignees, large taxonomies where typing beats scrolling | Small fixed sets (`<= 10` items) where native `<select>` or Radio is simpler and more accessible |
| **Checkbox Group** (`<input type="checkbox">`) | Independent (`0..N` multi-select) or single binary opt-in | Requires explicit form Submit | Selecting multiple permissions, filter facets, or accepting Terms of Service | Instant-effect system preferences (use Toggle/Switch) |
| **Toggle / Switch** (`role="switch"`) | Binary (`On / Off`) | **Takes effect immediately** (NO Save button!) | Instant workspace/device settings (`Dark Mode`, `Email Alerts`, `Auto-Renew`) with live confirmation | Inside a form that requires clicking `"Save"` at the bottom (use Checkbox instead!) |

---

## 6. Multi-Step Forms & Accessible Steppers

When a workflow requires `> 8–10` fields or distinct logical phases (Onboarding, Insurance Quote, Checkout), use a **Linear Multi-Step Stepper**:
1. **Upfront Progress & Step Count**: Display exact step count and labels (`Step 2 of 4: Delivery`) inside `<nav aria-label="Checkout progress"><ol>` with `aria-current="step"` on the active step.
2. **Lossless Backward Navigation**: Clicking `"Back"` or a completed step in the stepper MUST preserve every entered value across all steps.
3. **Auto-Save Draft State**: Persist non-sensitive draft progress in `sessionStorage` or backend draft records so accidental tab refresh never erases user work.
4. **Final Review & Edit-in-Place**: Before irreversible commitment (payment, legal filing), present a concise summary step with direct `"Edit"` links jumping back to the specific step.
5. **Focus Management on Step Transition**: When advancing to Step `N+1`, scroll to top and move keyboard focus to the new step's `<h2>` heading (`tabindex="-1"`) so screen readers announce the new step title immediately.

### Production Accessible Form Field, Error Summary & Reward-Early Hook (TypeScript / React)

```tsx
import { useState, useRef } from "react";

type Validator = (value: string) => string | null;

/**
 * Implements "Reward Early, Punish Late":
 * - Pristine field: never shows error during typing.
 * - Blur / Submit: evaluates error and marks field touched.
 * - Invalid field: validates on every keystroke so error clears the instant input becomes valid.
 */
export function useRewardEarlyField(initialValue: string, validate: Validator) {
  const [value, setValue] = useState(initialValue);
  const [touched, setTouched] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleChange = (next: string) => {
    setValue(next);
    if (touched && error !== null) {
      setError(validate(next));
    }
  };

  const handleBlur = () => {
    setTouched(true);
    setError(validate(value));
  };

  const forceValidate = () => {
    setTouched(true);
    const result = validate(value);
    setError(result);
    return result;
  };

  return { value, error, touched, handleChange, handleBlur, forceValidate };
}

export function FormErrorSummary({
  errors,
  summaryRef,
}: {
  errors: Array<{ fieldId: string; message: string }>;
  summaryRef: React.RefObject<HTMLDivElement | null>;
}) {
  if (errors.length === 0) return null;

  return (
    <div
      ref={summaryRef}
      role="alert"
      tabIndex={-1}
      aria-labelledby="error-summary-title"
      className="form-error-summary"
    >
      <h2 id="error-summary-title">
        Fix {errors.length} {errors.length === 1 ? "error" : "errors"} before continuing
      </h2>
      <ul>
        {errors.map((item) => (
          <li key={item.fieldId}>
            <a href={`#${item.fieldId}`}>{item.message}</a>
          </li>
        ))}
      </ul>
    </div>
  );
}

export function EmailField({ value, error, onChange, onBlur }: EmailFieldProps) {
  const inputId = "checkout-email";
  const hintId = "checkout-email-hint";
  const errorId = "checkout-email-error";
  const describedBy = error ? `${errorId} ${hintId}` : hintId;

  return (
    <div className="form-field" data-invalid={Boolean(error)}>
      <label htmlFor={inputId}>Email address</label>
      <p id={hintId} className="field-hint">
        We send your receipt and tracking link here.
      </p>
      <input
        id={inputId}
        name="email"
        type="email"
        inputMode="email"
        autoComplete="email"
        autoCapitalize="none"
        autoCorrect="off"
        spellCheck={false}
        required
        aria-required="true"
        aria-invalid={Boolean(error)}
        aria-describedby={describedBy}
        value={value}
        onChange={(e) => onChange(e.target.value)}
        onBlur={onBlur}
      />
      {error && (
        <p id={errorId} className="field-error" role="alert">
          {error}
        </p>
      )}
    </div>
  );
}
```

---

## 7. Anti-Patterns & Failure Modes

| Failure Mode | Observable Symptom | Root Cause | Concrete Engineering Fix |
| :--- | :--- | :--- | :--- |
| **Premature Keystroke Punishment** | Red `"Invalid email"` error flashes while user is typing the first character | Running error validation on `onChange` for pristine fields | Implement **Reward Early, Punish Late**: validate errors on `blur`/submit, then live-clear on `input` while invalid |
| **Disabled Submit Button Dead-End** | Submit button is greyed out (`disabled`) with zero explanation of which off-screen field is invalid | Disabling submit until form validity is true | Keep Submit enabled; on click, validate all fields, render a focused Error Summary Banner (`role="alert"`) with field anchor links |
| **Placeholder-Only Labels** | Labels vanish the moment the user clicks into the field; user forgets format rules | Omitting `<label>` for minimalist styling | Always render a persistent visible top-aligned `<label>` + helper text linked via `aria-describedby` |
| **`<input type="number">` for IDs/Cards** | Leading zeros stripped from ZIP codes (`02138` -> `2138`); mouse scroll wheel changes amounts silently | Using numeric spinner type for non-quantitative digit strings | Use `type="text" inputmode="numeric"` for cards, ZIPs, and OTPs, and `inputmode="decimal"` for currency |
| **Toggle Switch Inside Save-Button Form** | User flips a switch expecting instant save, navigates away, and loses the change | Using `role="switch"` for deferred form-submit data | Use a **Checkbox** whenever an explicit `"Save"` click is required; reserve Toggle Switches strictly for immediate-effect actions |
| **Strict Format Rejection** | Valid phone/card numbers rejected for containing spaces, parentheses, or hyphens | Validating raw formatted strings against rigid digit-only regex | Strip non-essential separators on parse (Postel's Law) and format gracefully without breaking paste or cursor position |
