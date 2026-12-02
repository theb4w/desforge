# Friction Engineering, Funnel Mathematics & Time-to-Value (TTV) Architecture

> **Design System Layer:** Cross-Cutting — Behavioral Science & Ethical CRO
> **Canonical Sources:** Walter J. Doherty & Arvind J. Thadani (*The Economic Value of Rapid Response Time*, IBM, 1982); Paul M. Fitts (1954); Steven Hoober (Mobile Ergonomics / Thumb Zone); Donald A. Norman (Forcing Functions, 2013); Daniel Kahneman (System 1 / System 2, 2011); Baymard Institute Checkout & Form Usability Benchmarks; CXL Institute CRO Methodology; Wes Bush & Product-Led Growth (PLG) Activation Models; Google Core Web Vitals (LCP, INP, CLS).

---

## 1. The 4-Dimension Friction Taxonomy

**Friction** is any cognitive, emotional, mechanical, or technical resistance that slows, interrupts, or derails a user's progress toward a goal. Effective CRO engineering diagnoses friction across **four distinct dimensions** because each dimension requires a completely different fix (copywriting cannot fix a 900 ms INP lag, and faster servers cannot fix credit-card-upfront anxiety).

| Dimension | Root Mechanism | Concrete Failure Symptoms | Primary Engineering Remediation |
| :--- | :--- | :--- | :--- |
| **1. Cognitive Friction** | Mental effort required to decipher meaning, rules, or next steps | Internal jargon, ambiguous button labels (`"Continue"` vs. `"Review & Pay"`), hidden password/format rules revealed only on submit, unexpected mental models | Plain-language microcopy, inline upfront constraints, recognition-over-recall UI, visual affordances |
| **2. Emotional Friction** | Psychological risk, anxiety, or trust deficit | Credit-card-upfront fear, privacy/spam anxiety, commitment dread, buyer's remorse, opaque pricing, perceived surveillance | Value-first sandboxes, transparent pricing/cancellation guarantees, privacy microcopy (*"Used only for delivery updates"*), verified trust signals |
| **3. Mechanical / Interaction Friction** | Physical motor effort and redundant input labor | Excessive form fields, long cursor travel (Fitts's Law violations), primary CTAs outside mobile thumb zone, re-entering known data, forced signup before value | Field reduction, HTML5 `autocomplete`, Passkeys/SSO, single-column responsive forms, bottom-anchored mobile actions |
| **4. Technical / Performance Friction** | System latency, instability, or broken browser semantics | Slow LCP ($> 2.5\text{ s}$), sluggish INP ($> 200\text{ ms}$), layout shifts (CLS $> 0.1$), round-trips $> 400\text{ ms}$ (Doherty Threshold), dead/rage clicks, lost form state on refresh | Optimistic UI, skeleton streaming, debounced validation, `localStorage` draft recovery, edge caching, strict CWV budgets |

### Quantitative Ergonomic & Latency Thresholds

- **Fitts's Law (Motor Acquisition Time):** $MT = a + b \log_2\left(\frac{2D}{W}\right)$, where $D$ is distance to target and $W$ is target width. Place primary actions directly beneath the final input field (minimizing $D$) with touch targets $\ge 44 \times 44\text{ CSS px}$ (WCAG 2.2 AA minimum $24 \times 24\text{ px}$; Apple/Material ergonomic target $44$–$48\text{ px}$).
- **Doherty Threshold (400 ms):** Productivity and perceived flow collapse when system response exceeds **$400\text{ ms}$** (Doherty & Thadani, 1982). Any operation taking $> 400\text{ ms}$ requires optimistic UI, immediate tactile/visual state transition, or determinate progress feedback.
- **Core Web Vitals Release Gates:** $\text{LCP} \le 2.5\text{ s}$, $\text{INP} \le 200\text{ ms}$, $\text{CLS} \le 0.1$ at the 75th percentile (p75) on mobile hardware.

---

## 2. Negative Friction vs. Positive (Protective) Friction

Friction is **not universally bad**. Blindly removing friction from every interaction produces catastrophic user errors ("frictionless destruction"). The engineering discipline is **asymmetric friction placement**: eliminate **Negative Friction** from value-creating paths while deliberately injecting **Positive (Protective) Friction** at high-consequence, irreversible boundaries.

### Theoretical Basis: Forcing Functions & System 2 Activation

When a user operates on autopilot (**System 1**), standard `"Are you sure? [Cancel] [OK]"` modals fail because muscle memory clicks `[OK]` reflexively. **Protective Friction** deploys Donald Norman's **Forcing Functions** (interlocks, lock-ins, lockouts) to deliberately interrupt System 1 and recruit analytical **System 2** scrutiny before irreversible harm occurs.

| Workflow / Action | Classification | Engineering Directive | Concrete Pattern |
| :--- | :--- | :--- | :--- |
| **Signup / Workspace Creation** | Negative Friction | **Eliminate** | Passkey/SSO, zero-field sandbox, defer profile setup |
| **Checkout & Payment** | Negative Friction | **Eliminate** | Express wallets (Apple/Google Pay), postal-code autofill, inline validation |
| **Core Daily Value Action** | Negative Friction | **Eliminate** | Keyboard shortcuts, optimistic updates, $\le 100\text{ ms}$ UI feedback |
| **Reversible Delete / Archive** | Negative Friction | **Replace modal with Undo** | Immediate optimistic action + 10s Undo toast + `Ctrl+Z` |
| **Irreversible Workspace / DB Deletion** | **Protective Friction** | **Inject Deliberately** | Typed resource-name confirmation + explicit blast-radius list + 7-day soft-delete grace window |
| **High-Value Financial Transfer / Wire** | **Protective Friction** | **Inject Deliberately** | Step-up MFA/Passkey re-auth + recipient summary diff + cooling-off confirmation |
| **IAM / Admin Permission Escalation** | **Protective Friction** | **Inject Deliberately** | Explicit scope diff preview + re-authentication + audit log notice |
| **Privacy-Critical Visibility Change** | **Protective Friction** | **Inject Deliberately** | Clear impact preview (*"Makes 42 documents indexable by search engines"*) + active confirmation |

---

## 3. Funnel Conversion & Drop-Off Mathematics

Multi-step funnels obey **multiplicative survival**, meaning small per-step friction compounds exponentially across a journey.

### 3.1 Multiplicative Survival Formula

For a $k$-step funnel where step $i$ has drop-off rate $d_i \in [0, 1)$ and survival rate $s_i = 1 - d_i$:

$$CR_{\text{total}} = \prod_{i=1}^{k} (1 - d_i) = \prod_{i=1}^{k} s_i$$

### 3.2 Marginal Lift of Eliminating One Step

If engineering removes step $j$ (whose standalone drop-off rate was $d_j$) without shifting its friction downstream, the exact relative conversion lift is:

$$\text{Relative Lift} = \frac{CR_{\text{new}} - CR_{\text{old}}}{CR_{\text{old}}} = \frac{1}{1 - d_j} - 1 = \frac{d_j}{1 - d_j}$$

**Worked Quantitative Example:**
- Suppose a 5-step onboarding funnel has a 20% drop-off at each step ($d_i = 0.20, s_i = 0.80$).
- Baseline total conversion: $CR_{\text{old}} = 0.80^5 = 32.77\%$.
- Eliminating **one** redundant step (e.g., removing forced phone verification before first workspace value):
  - $CR_{\text{new}} = 0.80^4 = 40.96\%$ ($+8.19\text{ percentage points}$).
  - $\text{Relative Lift} = \frac{0.20}{0.80} = +25.0\%$.
- Conversely, adding an unnecessary 6th step with 20% drop-off degrades conversion to $0.80^6 = 26.21\%$ ($-20.0\%$ relative loss).

### 3.3 Field-Level Abandonment Telemetry

Page-level funnel analytics hide *which* input causes drop-off. Instrument every form at the field level with four cookieless metrics:

1. **Field Drop-Off Attribution:** Last field focused before page exit (`last_focused_field_id`).
2. **Time-to-First-Input & Dwell Latency:** Duration between field `focus` and `blur`; spikes $> 2\times$ median indicate **Cognitive** or **Emotional Friction** (e.g., searching for a tax ID or hesitating at a phone field).
3. **Refill / Correction Rate:** Percentage of sessions where a user edits a field $\ge 2$ times or triggers client-side validation error (indicates **Cognitive** or **Mechanical Friction**).
4. **Rage-Click / Dead-Click Density:** $\ge 3$ clicks within $500\text{ ms}$ on a $30\text{ px}$ radius (indicates **Technical Friction** or broken affordances).

---

## 4. Time-to-Value (TTV) Engineering

**Time-to-Value (TTV)** measures the elapsed clock time — and interaction steps — between a user's first entry and their first tangible realization of the product's promise. Shorter TTV directly compresses CAC payback and increases Day-7 / Day-30 retention.

### 4.1 The Three-Tier TTV Hierarchy

| Metric | Definition | Target Engineering Window | Example (Design / Analytics SaaS) |
| :--- | :--- | :--- | :--- |
| **TTFV (Time to First Value / Aha! Moment)** | First undeniable experience of the core value proposition | **$< 3\text{ minutes}$** (ideally $< 60\text{ s}$ in self-serve PLG) | Importing sample data and seeing an automated anomaly insight render live |
| **TTBV (Time to Basic Value)** | Completing the core workflow with the user's *own* real data | **$< 1$ session / $< 24\text{ hours}$** | Connecting live Stripe/GA4 source and publishing first real dashboard |
| **TTEV (Time to Exceeding Value)** | Recurring, compounding workflow value (habit + team adoption) | **Day 7 – Day 30** | Automated weekly executive digests + 3+ teammates collaborating |

### 4.2 Activation Milestone Architecture

Never confuse administrative completion (**Setup Moment**) with value realization (**Aha! Moment**). Map every product to three verifiable behavioral gates:

```text
[Entry / Landing]
       │  (Value-First Sandbox / Passkey Auth)
       ▼
[1. Setup Moment]  ──► Minimum viable configuration (e.g., workspace created, 1 data source or template loaded)
       │  (Pre-populated templates, zero blank canvas)
       ▼
[2. Aha! Moment]   ──► First core value event (e.g., first report exported, first API call returns 200 OK)
       │  (Contextual prompts, implementation intentions)
       ▼
[3. Habit Moment]  ──► Repeat value cadence predicting long-term retention (e.g., >= 3 value actions in 7 days)
```

### 4.3 High-Leverage TTV Acceleration Patterns

1. **Value-First / Sandbox-Before-Signup:** Let users interact with a live, stateful sandbox (edit a diagram, run a query, test a calculator) *before* asking for an email. Persist their sandbox state seamlessly into their account when they choose to save or export.
2. **Reverse-Trial Architecture:** Grant immediate access to full Pro capabilities for 14 days with **zero credit card upfront**, then gracefully downgrade to the Free tier upon expiration (eliminating **Emotional Friction** while anchoring real value).
3. **Pre-Populated Templates & Interactive Empty States:** Never drop a new user onto a blank dashboard (`"No projects yet"`). Populate starter workspaces with domain-matched sample projects that can be explored immediately and cleared in 1 click.
4. **Passwordless / Passkeys (WebAuthn) & OAuth SSO:** Eliminate password creation, complexity rules, and email-verification context switches from the critical path.
5. **Progressive Profiling:** Collect only the 1–2 fields strictly required to deliver the **Aha! Moment** (e.g., email/SSO). Defer team size, role, billing address, and phone number until the exact contextual moment those attributes unlock a user benefit.

---

## 5. Concrete Engineering Blueprints

### 5.1 Progressive Profiling State Machine with Draft Recovery & Optimistic Handoff

```tsx
// GOOD: Value-First Progressive Profiling with localStorage recovery,
// HTML5 autocomplete tokens, and zero-latency optimistic handoff.
import { useEffect, useState } from 'react';

type ActivationStage = 'sandbox' | 'save_identity' | 'contextual_team_invite' | 'activated';

interface DraftState {
  stage: ActivationStage;
  sandboxTemplateId: string;
  email: string;
  workspaceName: string;
}

const STORAGE_KEY = 'desforge_activation_draft_v1';

export function useProgressiveActivation(defaultTemplateId: string) {
  const [draft, setDraft] = useState<DraftState>(() => {
    try {
      const saved = localStorage.getItem(STORAGE_KEY);
      if (saved) return JSON.parse(saved) as DraftState;
    } catch {
      // Ignore storage quota or private-mode access errors
    }
    return {
      stage: 'sandbox',
      sandboxTemplateId: defaultTemplateId,
      email: '',
      workspaceName: '',
    };
  });

  useEffect(() => {
    try {
      localStorage.setItem(STORAGE_KEY, JSON.stringify(draft));
    } catch {
      // Non-fatal persistence failure
    }
  }, [draft]);

  const advanceToSave = () => setDraft((prev) => ({ ...prev, stage: 'save_identity' }));

  const commitIdentityOptimistically = async (email: string) => {
    const previous = draft;
    // Optimistic transition (< 100ms perceived latency)
    setDraft((prev) => ({ ...prev, email, stage: 'activated' }));
    try {
      await fetch('/api/v1/auth/magic-link', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email, templateId: previous.sandboxTemplateId }),
      });
      localStorage.removeItem(STORAGE_KEY);
    } catch {
      // Non-destructive rollback preserving user input
      setDraft(previous);
    }
  };

  return { draft, advanceToSave, commitIdentityOptimistically };
}
```

### 5.2 Cookieless Field-Level Friction & TTFV Telemetry Schema

```ts
// Cookieless behavioral telemetry contract (zero PII, strict consent-free aggregate metrics)
export interface FrictionTelemetryEvent {
  eventType: 'step_entered' | 'step_completed' | 'field_hesitation' | 'field_refill' | 'aha_reached';
  funnelId: string;
  stepIndex: number;
  fieldId?: string;
  dwellMs?: number;
  refillCount?: number;
  elapsedSinceEntryMs: number;
  performanceBucket: {
    lcpMs: number;
    inpMs: number;
    cls: number;
  };
}
```

### 5.3 Anti-Pattern (Bad): Forced 10-Field Registration Wall Before Value

```tsx
// BAD: High Mechanical + Emotional Friction — forces full profile, phone number,
// and credit card before the user ever sees the product (catastrophic TTFV).
export function HighFrictionSignupWallBad() {
  return (
    <form>
      <h2>Create Your Account to View Demo</h2>
      <input name="firstName" required />
      <input name="lastName" required />
      <input name="company" required />
      <input name="jobTitle" required />
      <input name="companySize" required />
      <input name="phone" required />
      <input name="email" type="email" required />
      <input name="password" type="password" required />
      <input name="confirmPassword" type="password" required />
      <input name="creditCard" required />
      <button type="submit">Start 7-Day Trial</button>
    </form>
  );
}
```

---

## 6. Anti-Patterns & Failure Modes

1. **Frictionless Destruction (Missing Protective Friction):** Placing `"Delete Workspace"` next to `"Rename"` with zero confirmation or recovery window, or allowing 1-click irreversible financial transfers. *Mitigation:* Enforce the Negative vs. Protective Friction decision matrix; require System 2 forcing functions for irreversible boundaries.
2. **Premature Credit-Card Gate:** Demanding payment credentials before the user has reached their **Aha! Moment** in self-serve SaaS, triggering severe **Emotional Friction** and collapsing top-of-funnel volume. *Mitigation:* Adopt Reverse-Trial or Value-First sandbox patterns.
3. **Blank-Canvas Empty States:** Landing new users on empty tables (`"0 items found"`) with no starter template or guided first action, stalling TTFV indefinitely. *Mitigation:* Ship pre-populated interactive templates and 1-click sample datasets.
4. **Vanity Activation Metrics:** Counting `"Account Created"` or `"Email Verified"` (Setup Moment) as activation instead of measuring the behavioral **Aha! Moment** correlated with Day-30 retention. *Mitigation:* Anchor telemetry and CRO experiments to verified Aha! and Habit milestones.
5. **Broken State Recovery & Autofill Sabotage:** Disabling paste (`onPaste={(e) => e.preventDefault()}`) on confirmation/OTP fields, omitting `autocomplete` tokens (`given-name`, `email`, `postal-code`, `one-time-code`), or wiping all form inputs on a single server validation error. *Mitigation:* Always allow paste, implement standard HTML5 `autocomplete` attributes, and preserve form state across validation failures and reloads.
