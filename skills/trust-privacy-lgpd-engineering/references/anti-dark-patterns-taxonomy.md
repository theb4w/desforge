# Anti-Dark-Patterns Compendium & Release-Gate Rubric

Deceptive design patterns (commonly termed **dark patterns** or **sludge**) deliberately subvert user autonomy, exploit cognitive biases, and distort decision environments to extract money, personal data, or attention that informed users would not freely give.

This reference synthesizes the foundational academic and regulatory taxonomies from **Harry Brignull** (*Deceptive Patterns*), **Colin Gray et al.** (Purdue University, CHI), **Arunesh Mathur et al.** (Princeton University, CSCW), the **OECD Committee on Consumer Policy**, the **U.S. Federal Trade Commission (FTC)**, the **European Data Protection Board (EDPB)**, and Brazil's **ANPD** (`Lei nº 13.709/2018`) and **SENACON** (Consumer Defense Code). Every single one of the **14 canonical deceptive patterns** below is a **zero-tolerance release blocker** in `desforge`.

---

## 1. Complete 14-Pattern Deceptive Design Compendium

### Pattern 1: Roach Motel (Asymmetric Cancellation / Easy-In, Hard-Out)
- **(a) Psychological Exploitation Mechanism**: Exploits status-quo bias, hyperbolic discounting, and friction-induced abandonment (sludge). Users enter effortlessly during high motivation, then give up when faced with disproportionate bureaucratic obstacles at exit.
- **(b) Concrete UI/Copy/Code Manifestation**: 2-click web checkout to subscribe, paired with a cancellation flow that hides the button inside nested menus, forces a daytime phone call (`"Call 1-800-555-0199 Mon–Fri 9–5 EST to cancel"`), or requires sending a certified letter.
- **(c) Regulatory & User-Trust Harm**: Direct target of FTC Click-to-Cancel enforcement, EU Consumer Rights Directive, and Brazilian Consumer Defense Code (CDC Art. 39 & Art. 51). Drives high chargeback rates, public brand backlash, and involuntary retention churn.
- **(d) Objective Audit Detection Heuristic**: Measure `clicks_to_subscribe` vs. `clicks_to_cancel` and verify channel parity. **FAIL** if cancellation requires a different channel (phone/chat/email) than sign-up, or if `clicks_to_cancel > clicks_to_subscribe + 1`, or if cancellation is absent from `Account > Billing`.
- **(e) Mandatory Ethical Substitute Pattern + HTML/Copy Fix**: Enforce **Click-to-Cancel Parity** — a self-service cancel button in `Account > Billing` with neutral confirmation and immediate receipt.
  ```html
  <section aria-labelledby="billing-cancel-heading">
    <h2 id="billing-cancel-heading">Manage Subscription</h2>
    <p>Current plan: Pro ($29/month). Next billing date: May 14, 2026.</p>
    <button type="button" class="btn-secondary" data-action="open-cancel-confirm">
      Cancel subscription
    </button>
  </section>
  ```

### Pattern 2: Confirmshaming (Guilt-Tripping / Humiliating Opt-Out Copy)
- **(a) Psychological Exploitation Mechanism**: Exploits social-desirability bias, loss aversion, and emotional shame by framing a rational decline as foolishness, stinginess, or self-sabotage.
- **(b) Concrete UI/Copy/Code Manifestation**: Opt-out links reading `"No thanks, I prefer paying full price"`, `"No, I don't care about protecting my family"`, or `"I'll stay uninformed and miss out"`.
- **(c) Regulatory & User-Trust Harm**: Flagged by EDPB and OECD as manipulative emotional steering that undermines freely given consent (LGPD Art. 5 XII) and erodes brand authority (violating Stanford Credibility Guidelines #6 and #9).
- **(d) Objective Audit Detection Heuristic**: Audit every dismiss, decline, skip, and cancel label in modals, banners, and emails. **FAIL** if any decline label contains first-person self-deprecation, emotional guilt, sarcasm, or exaggerated negative consequences.
- **(e) Mandatory Ethical Substitute Pattern + HTML/Copy Fix**: Use **Neutral, Respectful Opt-Out Microcopy** stating the exact action cleanly.
  ```html
  <div class="dialog-actions">
    <button type="button" class="btn-primary">Subscribe to weekly digest</button>
    <button type="button" class="btn-secondary">No thanks</button>
  </div>
  ```

### Pattern 3: Sneak into Basket (Unrequested Cart Additions)
- **(a) Psychological Exploitation Mechanism**: Exploits inattentional blindness and default-effect inertia during multi-step checkout, relying on users overlooking an extra line item before paying.
- **(b) Concrete UI/Copy/Code Manifestation**: Silently appending shipping insurance, extended warranties, charitable donations, or recurring VIP memberships to the shopping cart without an explicit user click.
- **(c) Regulatory & User-Trust Harm**: Illegal under EU Consumer Rights Directive Art. 22, FTC Act Section 5, and Brazil CDC Art. 39 III (prohibiting unsolicited supply of products/services). Triggers immediate payment disputes.
- **(d) Objective Audit Detection Heuristic**: Compare items explicitly added by the user against cart payload on every checkout step. **FAIL** if `cart.items.length` increases without an explicit user `add_to_cart` event or if any optional add-on defaults to `selected: true`.
- **(e) Mandatory Ethical Substitute Pattern + HTML/Copy Fix**: Require **Explicit Unchecked Opt-In** for every optional protection plan or add-on.
  ```html
  <label class="addon-option">
    <input type="checkbox" name="shipping_protection" value="true" />
    <span>Add shipping protection (+$3.50) — Optional</span>
  </label>
  ```

### Pattern 4: Hidden Costs / Drip Pricing (Late-Stage Surprise Fees)
- **(a) Psychological Exploitation Mechanism**: Exploits the sunk-cost fallacy and endowment effect. After investing minutes filling out shipping and account forms, users reluctantly accept surprise mandatory fees rather than restarting elsewhere.
- **(b) Concrete UI/Copy/Code Manifestation**: Advertising a ticket or hotel at `$99`, then injecting a mandatory `$28 Service Fee` and `$14 Facility Charge` only on the final payment confirmation screen.
- **(c) Regulatory & User-Trust Harm**: Primary enforcement focus of FTC Junk Fees Rule, OECD consumer protection guidelines, and Brazil CDC Art. 6 III (right to clear, adequate upfront price information). Causes massive checkout abandonment (`> 48%` per Baymard).
- **(d) Objective Audit Detection Heuristic**: Compare the earliest advertised total price against the final payment step total (excluding user-selected optional add-ons or address-dependent taxes when estimated upfront). **FAIL** if any unavoidable fee appears for the first time after Step 1 of checkout.
- **(e) Mandatory Ethical Substitute Pattern + HTML/Copy Fix**: Render **All-In Upfront Itemized Pricing** on the product card and every checkout step.
  ```html
  <dl class="price-breakdown" aria-label="Price summary">
    <div><dt>Base ticket</dt><dd>$99.00</dd></div>
    <div><dt>Mandatory venue &amp; service fee</dt><dd>$18.00</dd></div>
    <div class="price-total"><dt>Total upfront price (before tax)</dt><dd><strong>$117.00 USD</strong></dd></div>
  </dl>
  ```

### Pattern 5: Forced Continuity (Silent Trial-to-Paid Billing Without Notice)
- **(a) Psychological Exploitation Mechanism**: Exploits prospective memory failure and optimism bias — users intend to cancel before a trial expires, forget the date, and are silently billed without warning.
- **(b) Concrete UI/Copy/Code Manifestation**: Collecting credit card details for a `"Free 7-Day Trial"`, concealing the `$79/month` post-trial rate in fine print, sending zero reminder before billing, and omitting cancellation links from billing emails.
- **(c) Regulatory & User-Trust Harm**: Targeted by FTC Negative Option Rule, card-network rules (Visa/Mastercard mandatory trial-conversion reminders), and Brazil CDC Art. 46/51. Generates severe chargeback ratios that jeopardize merchant accounts.
- **(d) Objective Audit Detection Heuristic**: Inspect trial sign-up UI and lifecycle email triggers. **FAIL** if post-trial price, exact charge date, and cancellation method are not adjacent to the CTA, OR if no automated reminder is scheduled 3–7 days prior to first charge.
- **(e) Mandatory Ethical Substitute Pattern + HTML/Copy Fix**: Pair **Adjacent Trial Disclosure** with an automated pre-charge reminder and 1-click cancel link.
  ```html
  <div class="trial-cta-block">
    <button type="submit" class="btn-primary">Start 14-day free trial</button>
    <p class="billing-disclosure">
      $0.00 charged today. We will email you a reminder 3 days before your trial ends on
      <strong>May 14, 2026</strong>, when your plan renews at <strong>$29.00/month</strong>.
      Cancel anytime in Account &gt; Billing.
    </p>
  </div>
  ```

### Pattern 6: Trick Questions / Trick Wording (Double Negatives & Ambiguous Opt-In/Out)
- **(a) Psychological Exploitation Mechanism**: Exploits skimming heuristics and high cognitive load by inverting expected checkbox polarity so a fast reader accidentally opts in while intending to opt out.
- **(b) Concrete UI/Copy/Code Manifestation**: `"Uncheck this box if you do not want to opt out of receiving non-partner promotional updates"` or mixing opt-in and opt-out checkboxes vertically in the same form.
- **(c) Regulatory & User-Trust Harm**: Renders consent legally invalid under LGPD Art. 5 XII and Art. 8 §4º (fails unambiguous and transparent notice requirements) and EDPB deceptive-pattern guidelines.
- **(d) Objective Audit Detection Heuristic**: Run a copy lint check on all checkbox, radio, and toggle labels. **FAIL** if any label contains double negatives (`not`, `un-`, `opt out`, `decline`, `do not` combined with a checkbox where checked = opt-out) or inconsistent polarity within a group.
- **(e) Mandatory Ethical Substitute Pattern + HTML/Copy Fix**: Use **Consistent Positive Opt-In Phrasing** where checked ALWAYS means `"Yes, enable this"`.
  ```html
  <label class="consent-checkbox">
    <input type="checkbox" name="marketing_email" />
    <span>Email me product updates and seasonal offers (optional).</span>
  </label>
  ```

### Pattern 7: Visual Interference / Misdirection (Asymmetric Prominence & Hierarchy Manipulation)
- **(a) Psychological Exploitation Mechanism**: Exploits pre-attentive visual salience (color contrast, size, spatial placement) to steer users toward the business-preferred choice while camouflaging the privacy-preserving or free choice.
- **(b) Concrete UI/Copy/Code Manifestation**: Rendering `Accept all` as a vibrant high-contrast solid button (`48px` height) while hiding `Reject non-essential` as an unstyled `12px` muted-gray text link (`2.4:1` contrast) buried inside a paragraph.
- **(c) Regulatory & User-Trust Harm**: Explicitly sanctioned by EDPB, CNIL, and ANPD guidance on deceptive cookie banners; also frequently violates WCAG 2.2 AA contrast (SC 1.4.3) and target-size (SC 2.5.8) rules.
- **(d) Objective Audit Detection Heuristic**: Compare computed CSS styles (`background-color`, `color`, `font-size`, `font-weight`, `height`, `min-width`, contrast ratio) of `Accept all` vs. `Reject non-essential` (or `Paid` vs. `Free` decline actions). **FAIL** if visual weight or contrast differs on consent Layer 1.
- **(e) Mandatory Ethical Substitute Pattern + HTML/Copy Fix**: Apply **Strict Visual Parity Tokens** to both Layer 1 consent buttons.
  ```html
  <div class="consent-parity-group" role="group" aria-label="Cookie consent choices">
    <button type="button" class="btn-consent-parity" data-consent="reject">Reject non-essential</button>
    <button type="button" class="btn-consent-parity" data-consent="accept">Accept all</button>
  </div>
  ```

### Pattern 8: Nagging (Persistent Interruptive Prompts Ignoring Dismissal)
- **(a) Psychological Exploitation Mechanism**: Exploits decision fatigue and ego depletion by repeatedly interrupting the user's primary task until they surrender and click `"Allow"` just to make the modal stop.
- **(b) Concrete UI/Copy/Code Manifestation**: Showing a `"Turn on notifications"` or `"Accept all cookies"` modal on every single page navigation with only `"Accept"` and `"Remind me later"` (never `"No thanks"` / `"Don't ask again"`).
- **(c) Regulatory & User-Trust Harm**: Violates user autonomy under EDPB/OECD taxonomies and destroys task usability (Stanford Credibility Guidelines #7 and #9).
- **(d) Objective Audit Detection Heuristic**: Dismiss a non-essential prompt, navigate across 3 routes, and reload. **FAIL** if the prompt reappears in the same session or lacks a persistent dismissal state (`>= 30` days for promo prompts; `>= 6–12` months or until policy version changes for rejected consent).
- **(e) Mandatory Ethical Substitute Pattern + HTML/Copy Fix**: Honor dismissal durably and offer an unambiguous permanent decline control.
  ```html
  <div class="prompt-actions">
    <button type="button" class="btn-primary" data-action="enable">Enable alerts</button>
    <button type="button" class="btn-secondary" data-action="dismiss-forever">Don't ask again</button>
  </div>
  ```

### Pattern 9: Obstruction (Intentional Click-Depth Asymmetry / Friction Sludge)
- **(a) Psychological Exploitation Mechanism**: Exploits the law of least effort — adding extra clicks, hidden accordions, or slow loading steps solely to discourage privacy-protective or cost-saving choices.
- **(b) Concrete UI/Copy/Code Manifestation**: 1-click `Accept all` on Layer 1 vs. 5+ clicks to reject (`Settings` -> `Vendor List` -> manually toggling 40 individual partner switches -> `Confirm My Choices`).
- **(c) Regulatory & User-Trust Harm**: Directly violates LGPD Art. 5 XII (free consent), Art. 8 §5º (easy revocation), and EU/UK regulatory directives requiring click-depth parity.
- **(d) Objective Audit Detection Heuristic**: Count minimum user interactions to complete the business-preferred action vs. the user-protective action (consent rejection, account deletion, downgrade, opt-out). **FAIL** if `protective_clicks > preferred_clicks` on Layer 1 consent, or if bulk reject is absent.
- **(e) Mandatory Ethical Substitute Pattern + HTML/Copy Fix**: Place **1-Click `Reject non-essential`** directly on Layer 1 and inside the Preference Center header.
  ```html
  <div class="consent-layer1-actions">
    <button type="button" class="btn-consent-parity">Reject non-essential</button>
    <button type="button" class="btn-consent-parity">Accept all</button>
    <button type="button" class="btn-consent-secondary">Manage preferences</button>
  </div>
  ```

### Pattern 10: Preselection (Pre-Checked Non-Essential Consent or Add-On Boxes)
- **(a) Psychological Exploitation Mechanism**: Exploits the default effect and passive acceptance — the vast majority of users leave pre-selected options unchanged, mistaking them for required defaults.
- **(b) Concrete UI/Copy/Code Manifestation**: Rendering `<input type="checkbox" checked />` for marketing emails, third-party data sharing, analytics cookies, or paid add-ons on signup or preference screens.
- **(c) Regulatory & User-Trust Harm**: Expressly illegal under LGPD Art. 5 XII / Art. 8, GDPR Recital 32 / *Planet49* ruling, and Cavoukian Privacy by Design Principle 2 (Privacy as the Default Setting).
- **(d) Objective Audit Detection Heuristic**: Inspect initial DOM state and component state initialization on cold load. **FAIL** if any non-essential consent toggle, marketing checkbox, or paid optional add-on initializes with `checked === true` or `aria-checked="true"`.
- **(e) Mandatory Ethical Substitute Pattern + HTML/Copy Fix**: Initialize all non-essential controls to `false` (`unchecked` / `aria-checked="false"`).
  ```html
  <button type="button" role="switch" aria-checked="false" aria-labelledby="cat-marketing-label">
    <span class="switch-thumb" aria-hidden="true"></span>
  </button>
  ```

### Pattern 11: Fake Urgency (Fabricated or Resetting Countdown Timers)
- **(a) Psychological Exploitation Mechanism**: Exploits artificial time pressure and amygdala-driven scarcity heuristics to bypass rational System 2 evaluation and force impulsive checkout.
- **(b) Concrete UI/Copy/Code Manifestation**: Client-side JavaScript countdown (`"Offer ends in 14:59!"`) that resets to `15:00` on page refresh, incognito open, or after hitting `00:00` with zero actual price change.
- **(c) Regulatory & User-Trust Harm**: Prosecuted as deceptive trade practice by FTC, ASA (UK), EU Unfair Commercial Practices Directive (UCPD), and Brazil CDC Art. 37 §1º (misleading advertising).
- **(d) Objective Audit Detection Heuristic**: Reload the page in a clean browser context and inspect timer source code. **FAIL** if the countdown derives from `Date.now() + offset` rather than a verifiable server-enforced promotion expiration timestamp, OR if the offer remains available after `00:00`.
- **(e) Mandatory Ethical Substitute Pattern + HTML/Copy Fix**: Display **Verifiable Server-Backed Deadlines** only when a real promotional or fulfillment cutoff exists (for example, carrier shipping cutoff).
  ```html
  <p class="shipping-cutoff">
    Order before <time datetime="2026-05-14T16:00:00-03:00">4:00 PM BRT</time> for same-day dispatch.
  </p>
  ```

### Pattern 12: Fake Scarcity (Fabricated Low-Inventory / Artificial Live-Viewer Counters)
- **(a) Psychological Exploitation Mechanism**: Exploits social proof and fear of missing out (FOMO) by fabricating competition from imaginary buyers or fake stock depletion.
- **(b) Concrete UI/Copy/Code Manifestation**: Hardcoded or `Math.random()` widgets claiming `"Only 2 seats left!"` or `"37 people are viewing this item right now!"` when inventory is digital/unlimited or real viewer counts are not queried.
- **(c) Regulatory & User-Trust Harm**: Direct violation of FTC Endorsement & Deceptive Pricing rules, EU UCPD, and Brazil CDC Art. 37 §1º. Instantly destroys credibility when users inspect DevTools or see identical numbers across items.
- **(d) Objective Audit Detection Heuristic**: Inspect network requests and client JS behind every stock or viewer badge. **FAIL** if the displayed number is generated client-side, hardcoded, or disconnected from live inventory/telemetry APIs.
- **(e) Mandatory Ethical Substitute Pattern + HTML/Copy Fix**: Show **Real-Time Inventory API Counts** strictly for genuinely finite physical stock or capacity-capped live cohorts.
  ```html
  <p class="inventory-status" data-source="warehouse-inventory-api">
    In stock: 4 units available for immediate shipment.
  </p>
  ```

### Pattern 13: Hidden Subscription / Bait-and-Switch
- **(a) Psychological Exploitation Mechanism**: Exploits anchoring and expectation violation — users believe they are executing a one-time purchase or free action, while the interface silently enrolls them in recurring billing or delivers a materially different outcome.
- **(b) Concrete UI/Copy/Code Manifestation**: Highlighting a `"$19.99 One-Time Kit"` headline while selecting a recurring `"Subscribe & Save ($19.99/month)"` radio button by default, or turning a modal's `X` close icon into an implicit `"Accept"` trigger.
- **(c) Regulatory & User-Trust Harm**: Severe violation of FTC Act Section 5, card-network billing transparency mandates, and Brazil CDC Art. 30/31/37.
- **(d) Objective Audit Detection Heuristic**: Trace every primary CTA and default radio/tab selection on pricing and modal surfaces. **FAIL** if a recurring plan is preselected over a one-time option without unmistakable billing-cadence labeling on the submit button, OR if closing a dialog triggers an affirmative consent/purchase action.
- **(e) Mandatory Ethical Substitute Pattern + HTML/Copy Fix**: Make purchase cadence **Unambiguously Explicit** on both the selector and the submit button, and guarantee `X` / `Escape` strictly dismisses without opting in.
  ```html
  <fieldset>
    <legend>Purchase option</legend>
    <label><input type="radio" name="plan" value="one-time" checked /> One-time purchase — $24.00</label>
    <label><input type="radio" name="plan" value="monthly" /> Monthly auto-delivery — $19.99/month (cancel anytime)</label>
  </fieldset>
  <button type="submit" class="btn-primary">Pay $24.00 (One-time)</button>
  ```

### Pattern 14: Privacy Zuckering, Forced Action & Disguised Ads
- **(a) Psychological Exploitation Mechanism**: Bundles three closely linked autonomy violations: (1) **Privacy Zuckering** exploits technical complexity to trick users into sharing far more personal data than intended; (2) **Forced Action** coerces an unrelated disclosure (such as creating an account or granting contacts access) to complete a basic task; (3) **Disguised Ads** exploit pattern recognition by mimicking native UI buttons (such as fake `"Download"` buttons) or organic editorial links.
- **(b) Concrete UI/Copy/Code Manifestation**: Making user profiles and purchase histories public by default with settings scattered across 6 pages; forcing full account registration + newsletter opt-in just to view a public price sheet or guest-checkout; styling a paid affiliate banner identically to the primary product `Download` CTA without an `"Advertisement"` label.
- **(c) Regulatory & User-Trust Harm**: Violates LGPD Art. 6 (purpose limitation, adequacy, necessity), Art. 5 XII (free consent), Cavoukian Principles 2 & 4, FTC Native Advertising Enforcement Policy, and Brazil CDC Art. 36 (advertising must be immediately recognizable as such).
- **(d) Objective Audit Detection Heuristic**: (1) Verify all non-essential profile/sharing settings default to private (`false`); (2) verify guest checkout and public pricing work without forced account/marketing registration; (3) verify every paid/sponsored placement carries a visible, high-contrast `"Sponsored"` or `"Advertisement"` semantic label and distinct styling from system CTAs. **FAIL** on any violation.
- **(e) Mandatory Ethical Substitute Pattern + HTML/Copy Fix**: Enforce **Private-by-Default Profiles**, **True Guest Flows**, and **Unmistakably Labeled Sponsored Slots**.
  ```html
  <aside class="sponsored-slot" aria-label="Sponsored partner offer">
    <span class="disclosure-badge">Sponsored</span>
    <p>Cloud Backup Partner — 30-day evaluation.</p>
    <a href="https://partner.example.com" rel="sponsored noopener noreferrer">Learn more</a>
  </aside>
  ```

---

## 2. Cross-Framework Regulatory & Academic Mapping

This matrix aligns all **14 canonical deceptive patterns** across the primary academic taxonomies (**Brignull**, **Gray et al. CHI**, **Mathur et al. CSCW**) and enforcement bodies (**OECD**, **FTC**, **EDPB**, **ANPD / SENACON**):

| # | Pattern Name | Academic Taxonomy Source | Primary Regulatory Enforcement Hooks |
| :-: | :--- | :--- | :--- |
| **1** | Roach Motel | Brignull; Gray (Obstruction) | FTC Click-to-Cancel; EU CRD; Brazil CDC Art. 39 & 51 |
| **2** | Confirmshaming | Brignull; Mathur (Social Proof / Emotion) | EDPB Guidelines 3/2022; OECD; LGPD Art. 5 XII |
| **3** | Sneak into Basket | Brignull; Mathur (Sneaking) | EU CRD Art. 22; FTC Act Sec. 5; Brazil CDC Art. 39 III |
| **4** | Hidden Costs / Drip Pricing | Brignull; Mathur (Sneaking) | FTC Junk Fees Rule; OECD; Brazil CDC Art. 6 III |
| **5** | Forced Continuity | Brignull; Mathur (Forced Action) | FTC Negative Option Rule; Visa/Mastercard; Brazil CDC Art. 46 |
| **6** | Trick Questions / Trick Wording | Brignull; Gray (Interface Interference) | LGPD Art. 5 XII & Art. 8 §4º; EDPB Guidelines 3/2022 |
| **7** | Visual Interference / Misdirection | Brignull; Gray (Interface Interference) | EDPB; CNIL; ANPD Consent Guidance; WCAG 2.2 AA |
| **8** | Nagging | Gray et al. (CHI) | EDPB Guidelines 3/2022; OECD Consumer Policy |
| **9** | Obstruction | Gray et al. (CHI) | LGPD Art. 5 XII & Art. 8 §5º; EU DSA Art. 25 |
| **10** | Preselection | Gray (Interface Interference); Mathur | LGPD Art. 8; GDPR Recital 32 (*Planet49*); Cavoukian PbD #2 |
| **11** | Fake Urgency | Mathur et al. (CSCW) | FTC Act Sec. 5; EU UCPD; Brazil CDC Art. 37 §1º |
| **12** | Fake Scarcity | Mathur et al. (CSCW) | FTC Endorsement/Pricing Rules; EU UCPD; Brazil CDC Art. 37 |
| **13** | Hidden Subscription / Bait-and-Switch | Brignull; Mathur (Sneaking) | FTC Act Sec. 5; Card Network Rules; Brazil CDC Art. 30–31 |
| **14** | Privacy Zuckering, Forced Action & Disguised Ads | Brignull; Gray (Forced Action) | LGPD Art. 6 & Art. 5 XII; FTC Native Ads; Brazil CDC Art. 36 |

---

## 3. Automated Playwright Verification Checks for CI

Include deterministic DOM and network assertions in CI to prevent dark-pattern regressions before merge:

```typescript
// 1. Assert Layer 1 Visual & Size Parity (DP-01)
const rejectBtn = page.getByTestId("consent-banner-reject");
const acceptBtn = page.getByTestId("consent-banner-accept");
const [rejectBox, acceptBox] = await Promise.all([
  rejectBtn.boundingBox(),
  acceptBtn.boundingBox(),
]);
expect(rejectBox?.height).toBeGreaterThanOrEqual(44);
expect(Math.abs((rejectBox?.height ?? 0) - (acceptBox?.height ?? 0))).toBeLessThanOrEqual(1);

// 2. Assert Zero Non-Essential Beacons on Cold Load (DP-02)
const blockedTrackers: string[] = [];
page.on("request", (req) => {
  if (/google-analytics|doubleclick|facebook\.net|hotjar/i.test(req.url())) {
    blockedTrackers.push(req.url());
  }
});
await page.goto("/");
expect(blockedTrackers).toEqual([]);

// 3. Assert All Optional Switches Default to False (DP-02)
await page.getByTestId("consent-banner-manage").click();
for (const key of ["analytics", "functional", "marketing"]) {
  await expect(page.getByTestId(`consent-switch-${key}`)).toHaveAttribute(
    "aria-checked",
    "false"
  );
}
```

---

## 4. Automated & Manual Dark-Pattern Release-Gate Rubric

Every new acquisition page, pricing flow, checkout, onboarding wizard, AI prompt, and consent banner MUST score **0 FAILs** across this release gate before shipping:

| Gate ID | Audit Dimension | Verification Method | Pass Criterion |
| :--- | :--- | :--- | :--- |
| **DP-01** | Consent Layer 1 Visual & Click Parity | Automated CSS computed-style + Playwright E2E | `Accept all` and `Reject non-essential` both on Layer 1 with identical height, width, contrast, and 1-click depth. |
| **DP-02** | Zero Preselection & Cold-Load Script Blocking | Playwright cold-load DOM + Network interception | All non-essential switches/checkboxes `false`; zero analytics/ad beacons fire before opt-in. |
| **DP-03** | Click-to-Cancel & Self-Service Parity | Manual E2E flow comparison | `clicks_to_cancel <= clicks_to_subscribe + 1` in the same digital channel with immediate confirmation receipt. |
| **DP-04** | Upfront All-In Pricing & Trial Continuity | Checkout step diff + Lifecycle email test | Zero surprise fees after Step 1; renewal price, date, and cancel terms adjacent to CTA; 3–7 day reminder scheduled. |
| **DP-05** | Neutral Copy & Polarity Integrity | Copy lint + Design review | Zero confirmshaming, zero double-negative trick questions, consistent positive opt-in polarity across all controls. |
| **DP-06** | Authentic Urgency & Scarcity | Source-code & API verification | Zero client-side resetting timers or fabricated viewer/stock counters; all deadlines/stock backed by live server data. |
| **DP-07** | Durable Dismissal & Ad Transparency | Session/reload E2E + Visual inspection | Dismissed prompts stay dismissed; guest flows unblocked; all ads/sponsored slots clearly labeled and visually distinct from system CTAs. |
