# UX Writing & Microcopy Engineering (Baymard-Grounded)

> **Discipline**: Layer 1 — Identity & Principles (Forms, Labels, Helper Text, Actionable Errors, Explicit Controls, Checkout Microcopy, Empty States & Destructive Dialogs)  
> **Primary Authorities**: Baymard Institute (Large-Scale Checkout & Form UX Research, 2012–2025), Torrey Podmajersky (*Strategic Writing for UX*, 2019), Kinneret Yifrah (*Microcopy: The Complete Guide*, 2019), Caroline Jarrett & Gerry Gaffney (*Forms That Work*, 2009), W3C WAI-ARIA Authoring Practices Guide (APG) & WCAG 2.2 AA.

---

## 1. Form Labels: Explicit, Persistent & Scannable

Baymard Institute eye-tracking and large-scale usability benchmarks confirm that form labeling directly governs completion velocity and error rates.

### 1.1 Core Labeling Rules
1. **Top-Aligned Persistent `<label for="...">`**: Place labels directly above each input (`4–6 px` vertical gap) rather than to the left (which splits gaze paths on desktop and breaks on mobile viewports). Always bind programmatically via matching `for` and `id` attributes so clicking the label focuses the input and screen readers announce it reliably.
2. **Concise Concrete Nouns**: Use 1–3 clear words (`Full name`, `Work email`, `Street address`, `Card number`) rather than full questions (`What is your full name?`), which slow scanning.
3. **Mandatory vs. Optional Field Marking (Baymard Empirical Standard)**:
   - Baymard testing reveals that **only 25% of users notice an unexplained `*` asterisk**, and omitting indicators causes users to guess whether optional fields are required—triggering unnecessary abandonment or validation errors.
   - **Rule**: Explicitly mark **optional** fields with `(Optional)` inside the `<label>` when the vast majority of fields are required (e.g., `Company name (Optional)`, `Apartment, suite, or unit (Optional)`).
   - **High-Stakes / Mixed Forms**: When a form mixes required and optional fields unevenly, explicitly mark **both** required (`*` paired with a visible legend `* Required field` plus `aria-required="true"`) and optional (`(Optional)`). Never rely on color alone to indicate required status (WCAG 1.4.1).

---

## 2. Why Placeholders MUST NEVER Replace Labels (All 6 Empirical Failure Modes)

Using HTML `placeholder` attributes as a substitute for `<label>` is one of the highest-severity form defects documented by Baymard Institute and Nielsen Norman Group. It fails across **six distinct cognitive, visual, and technical dimensions**:

| # | Failure Mode | Empirical Cause & User Impact |
| :-: | :--- | :--- |
| **1** | **Short-Term Memory Loss Upon Typing** | As soon as the user focuses or types one character, the placeholder disappears. If interrupted or entering multi-part data (e.g., routing number vs. account number, street vs. unit), the user must delete their input just to remember what the field asked for. |
| **2** | **WCAG 2.2 Contrast Violations** | Browser default placeholder styling renders at ~2.5:1–3.1:1 contrast, failing WCAG 2.2 SC 1.4.3 (`>= 4.5:1` for normal text). Darkening placeholders to pass 4.5:1 triggers Failure Mode #3 (they look like prefilled values). |
| **3** | **Mistaken for Prefilled Values** | Baymard eye-tracking proves users scan forms rapidly and skip inputs containing placeholder text, assuming the field is already populated—causing avoidable form submission failures. |
| **4** | **Broken Error Diagnosis on Review** | When validation fails on a long form, filled fields hide their placeholders completely. The user sees a red border around `"4201"` with no visible label indicating whether the field expects a ZIP code, CVV, or suite number. |
| **5** | **Browser Autofill Confusion** | Browser autofill populates multiple fields simultaneously, erasing all placeholder labels at once. Users cannot verify whether autofill mapped `City` and `State` into the correct inputs before paying. |
| **6** | **Screen Reader & Floating-Label Pitfalls** | Assistive technologies treat `placeholder` inconsistently and never as a reliable accessible name (WCAG 3.3.2). Even "floating labels" frequently fail contrast when shrunk to `10–11 px`, clip localized strings (+35% expansion), and still confuse users before focus. |

**Engineering Verdict**: Always render a persistent, top-aligned `<label>`. Reserve `placeholder` strictly for optional, non-essential format examples *only* if the format is also stated persistently in helper text—or omit `placeholder` entirely (the safest Baymard default).

---

## 3. Helper Text & Persistent Format Hints

When an input has formatting constraints, character rules, or privacy sensitivity (why the field is asked), place **persistent helper text** directly between the `<label>` and `<input>` (or immediately below the `<input>`) and bind it via `aria-describedby`.

- **Show Rules Upfront, Never as a Surprise After Submit**: For passwords, display all requirements upfront (`At least 12 characters`, `At least 1 number`, `Not a commonly breached password`) and update live checkmarks as the user types.
- **Accept Flexible Input Formats Automatically**: Never reject phone numbers or credit cards because the user typed spaces or hyphens—strip formatting programmatically and show clean input masking (`MM / YY`, `0000 0000 0000 0000`).
- **Explain Sensitive Fields**: Baymard research shows adding a 1-line rationale below `Phone number` (`Used only for delivery updates from the carrier`) dramatically reduces privacy anxiety and abandonment.

---

## 4. Actionable Error Messages: The 3-Part Formula & Timing

### 4.1 The 3-Part Actionable Error Formula

Every field-level or system-level error message MUST answer three questions in plain language:
1. **What happened**: Name the specific field or action that could not complete.
2. **Why it failed**: State the exact rule or condition violated (never blame the user).
3. **Exact step to fix**: Tell the user precisely what to change or try next.

| Bad Error (Blaming / Vague / Raw Code) | Good Error (3-Part Actionable Formula) |
| :--- | :--- |
| `Invalid input.` | `Enter a valid email address with an "@" symbol, such as alex@company.com.` |
| `You entered an invalid card expiration date!` | `Card expiration date is in the past. Check the MM / YY date on your card and try again.` |
| `Error 422: UNPROCESSABLE_ENTITY (err_quota_exceeded)` | `This CSV exceeds the 25 MB upload limit. Split the file into smaller batches or import via CLI.` |
| `Password invalid.` | `Password needs at least 12 characters and 1 number (currently 9 characters).` |

### 4.2 Validation Timing: "Reward Early, Punish Late"

Empirical form research (Luke Wroblewski; Baymard Institute) establishes the **reward early, punish late** rule:
- **Never punish prematurely**: Do NOT show red error messages while the user is still typing their first attempt in a field (`onChange` before first blur). Premature errors ("Invalid email" after typing `a`) induce anxiety and distraction.
- **Validate on blur (`onBlur`) or on submit**: Show inline errors only after the user leaves an incomplete/invalid field or submits the form.
- **Reward immediately on correction**: Once a field is in an error state, switch to live `onChange` validation so the error clears the instant the user fixes the input.

### 4.3 Long Forms: Inline Binding + Top Error Summary

For forms with `>= 4` fields, combine:
1. **Inline Field-Level Binding**: Set `aria-invalid="true"` on the input, bind the inline error element via `aria-describedby`, and use an icon + color + text (never color alone).
2. **Top Error Summary Banner**: On failed submission, render a focusable summary box (`role="alert"` or programmatic `.focus()` on a `tabindex="-1"` heading) listing each error as an anchor link (`<a href="#card-exp">Expiration date: Enter a future MM / YY date</a>`) that jumps focus directly to the broken input.

---

## 5. Explicit Action Buttons & Links (`[Specific Verb] + [Specific Object]`)

Ambiguous labels (`OK`, `Submit`, `Yes`, `No`, `Continue`, `Click here`, `Learn more`) force users to re-read surrounding paragraphs to predict what clicking will do—and fail WCAG 2.4.4 (Link Purpose in Context) for screen-reader users navigating by link list.

| Ambiguous Control (Forbidden) | Explicit `[Verb] + [Object]` Replacement | Why It Works |
| :--- | :--- | :--- |
| `Submit` | `Create account` / `Place order — $49.00` | Sets exact expectation of consequence and cost. |
| `OK` / `Yes` (in modal) | `Delete 3 files` / `Discard unsaved changes` | Prevents accidental destructive clicks by naming the action. |
| `Cancel` (beside "Cancel subscription?") | `Keep my subscription` vs. `Cancel subscription` | Eliminates the notorious "Cancel to cancel?" double-negative trap. |
| `Click here` / `Learn more` | `Read WCAG 2.2 contrast guide` / `Compare plan limits` | Meaningful out of context for both scanners and screen readers. |

---

## 6. Baymard Checkout & Transactional Microcopy

Baymard Institute's benchmark across 70+ major e-commerce checkouts identifies specific microcopy patterns that measurably reduce cart abandonment:

1. **CVV / Security Code Explanation**: Label clearly as `Security code (CVV)` and provide an inline or click-to-toggle visual hint (`3 digits on back of card; 4 digits on front for Amex`) so users never hesitate over unfamiliar acronyms.
2. **Security Reassurance Near Card Fields**: Baymard's perceived-security research proves users evaluate payment safety *visually at the exact moment they see the card inputs*. Group card inputs inside a subtly distinct container with calm, factual microcopy (`Encrypted with TLS 1.3 · Card details are processed directly by Stripe and never stored on our servers`) and a crisp padlock icon.
3. **Upfront Shipping, Tax & Total Transparency**: Never surprise users with shipping fees at step 4. Show estimated shipping and tax early, or state plainly (`Shipping and tax calculated after entering your postal code`).
4. **Billing Address Default (`Same as shipping address`)**: Check `Use shipping address as billing address` by default and collapse billing fields until unchecked—cutting visible form fields by up to 40%.
5. **Unobtrusive Collapsed Promo-Code Link**: An open empty `Promo code` input box triggers "coupon hunting" abandonment (users leave checkout to search Google for codes). Collapse it behind a plain text link: `Have a promo or gift code?`.
6. **Guest Checkout Framing**: Never force account creation before payment. Lead with `Continue as guest` as an equal-prominence primary path, and offer 1-click post-purchase account creation (`Save your details for faster checkout next time — just add a password`).

---

## 7. Tooltips, Empty States & Destructive Confirmations

### 7.1 Tooltips & Contextual Disclosures
- **Never Hide Essential Instructions in Hover Tooltips**: Keyboard users, mobile touch users, and rapid scanners miss hover-only tips. Keep mandatory format rules in persistent helper text.
- **Use Tooltips Only for Supplemental Definitions**: Trigger via an accessible `<button type="button" aria-describedby="tip-id">` with a clear icon/label, dismissible with `Escape`, and hoverable/focusable per WCAG 1.4.13 (Content on Hover or Focus).

### 7.2 Empty States (3-Part Structure)
Never ship a blank table or bare `"No items found."` message. Every empty state MUST include:
1. **Context / Purpose**: What will appear here once populated (`No API keys created yet`).
2. **Concrete Benefit**: Why creating one matters (`Authenticate backend requests with scoped read/write permissions`).
3. **Single Clear Primary CTA**: Exact verb + object (`Create API key`), plus an optional secondary link (`Read authentication quickstart`) or `Load sample dataset` for onboarding sandboxes.

### 7.3 Destructive Confirmation Dialogs
Reserve confirmation modals strictly for irreversible or high-blast-radius actions (for reversible actions like archiving, execute immediately with an `Undo` toast instead).
- **Headline**: State the exact action and object count (`Permanently delete "prod-cluster-us-east"?`).
- **Body**: State the exact downstream consequence and irreversibility (`All 14 tables and automated backups will be erased immediately. This cannot be undone.`).
- **High-Blast-Radius Friction**: For workspace/database deletion, require typing the exact resource slug (`Type prod-cluster-us-east to confirm`).
- **Buttons**: Pair a visually distinct destructive verb (`Delete cluster`) with a calm, neutral escape verb (`Keep cluster`)—zero confirmshaming.

---

## 8. Production HTML / ARIA / React Microcopy Pattern

```tsx
// Accessible, Baymard-compliant form field with persistent label, helper text,
// and 3-part inline error bound via aria-describedby + aria-invalid.
interface EmailFieldProps {
  id?: string;
  value: string;
  error?: string;
  onChange: (value: string) => void;
  onBlur: () => void;
}

export function WorkEmailField({
  id = "work-email",
  value,
  error,
  onChange,
  onBlur,
}: EmailFieldProps) {
  const helperId = `${id}-helper`;
  const errorId = `${id}-error`;
  const describedBy = error ? `${errorId} ${helperId}` : helperId;

  return (
    <div className="field-group">
      <label htmlFor={id} className="field-label">
        Work email
      </label>

      <p id={helperId} className="field-helper">
        We send deployment alerts and invoices to this address.
      </p>

      <input
        id={id}
        name="email"
        type="email"
        autoComplete="email"
        inputMode="email"
        required
        aria-required="true"
        aria-invalid={error ? "true" : "false"}
        aria-describedby={describedBy}
        value={value}
        onChange={(e) => onChange(e.target.value)}
        onBlur={onBlur}
      />

      {error && (
        <p id={errorId} role="alert" className="field-error">
          {error}
          {/* Example error string:
             "Work email needs an '@' symbol and domain, such as alex@company.com." */}
        </p>
      )}
    </div>
  );
}
```

---

## 9. Anti-Patterns & Failure Modes

| Anti-Pattern | UX / Accessibility Defect | Remediation |
| :--- | :--- | :--- |
| **Placeholder-Only Inputs** | Fails short-term memory, WCAG 1.4.3 contrast, autofill verification, and error diagnosis. | Render persistent top-aligned `<label for="...">` + `aria-describedby` helper text. |
| **User-Blaming Errors** ("You failed to enter a valid ZIP code") | Triggers defensiveness and cognitive friction; violates respectful brand tone. | Use neutral, blameless 3-part errors ("Enter a 5-digit US ZIP code, such as 94107."). |
| **Double-Negative Cancel Dialogs** ("Cancel order?" -> `[Cancel]` `[OK]`) | Causes high-severity accidental actions because users cannot tell which button aborts the modal. | Use explicit opposite verbs: `[Keep order]` and `[Cancel order]`. |
| **Confirmshaming Decline Copy** ("No thanks, I hate saving money") | Violates anti-dark-pattern mandate; damages brand credibility. | Use neutral, respectful dismissal copy ("Continue without discount" / "Not now"). |
| **Disabled Submit Buttons With Zero Explanation** | Leaves users stranded guessing which field is incomplete; fails keyboard/screen-reader discoverability. | Keep submit enabled and run accessible validation with a focusable top error summary + inline field errors. |
| **Prominent Open Promo-Code Box in Checkout** | Drives 8–15% checkout abandonment as buyers leave to hunt for coupon codes (Baymard). | Collapse behind an unobtrusive `Have a promo code?` disclosure link. |
