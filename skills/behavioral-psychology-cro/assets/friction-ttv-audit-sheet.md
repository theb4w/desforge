# Friction & Time-to-Value (TTV) Engineering Audit Worksheet

> **Artifact Type:** Production-Ready Funnel & Activation Diagnostic Worksheet
> **Skill:** `behavioral-psychology-cro`
> **Reference Companion:** `references/friction-engineering-cro-ttv.md`
> **Usage:** Map an end-to-end user journey step-by-step, quantify multiplicative drop-off, classify negative vs. protective friction across all four dimensions, compute TTFV baselines vs. targets, and output an actionable engineering remediation backlog.

---

## 1. Funnel Scope & Activation Milestone Contract

Define the exact journey under audit and distinguish administrative setup from genuine value realization.

| Parameter | Current Specification |
| :--- | :--- |
| **Funnel / Journey Name** | `e.g., Self-Serve Workspace Signup to First Published Report` |
| **Entry Point & Traffic Context** | `e.g., Pricing Page CTA (65% mobile / 35% desktop)` |
| **Setup Moment (Admin Gate)** | `e.g., Account authenticated + workspace initialized` |
| **Aha! Moment (Core Value Event)** | `e.g., First interactive dashboard rendered with live or sample data` |
| **Habit Moment (Retention Predictor)** | `e.g., >= 3 dashboards viewed or exported within first 7 days` |
| **Measurement Window & Sample ($N$)** | `e.g., Trailing 30 days (N = 12,400 unique entries)` |

---

## 2. Step-by-Step Multiplicative Survival & Drop-Off Ledger

Compute end-to-end conversion using $CR_{\text{total}} = \prod_{i=1}^{k} (1 - d_i)$. Estimate the marginal conversion lift of removing or streamlining a step via $\text{Relative Lift} = \frac{d_j}{1 - d_j}$.

| Step # | Step Name / Route | Entries ($n_i$) | Completed ($c_i$) | Survival ($s_i = c_i/n_i$) | Drop-Off ($d_i = 1 - s_i$) | Median Time (s) | Est. Lift if Step Removed ($\frac{d_i}{1-d_i}$) |
| :-: | :--- | :-: | :-: | :-: | :-: | :-: | :-: |
| **1** | `e.g., Landing -> Auth Trigger` | `__` | `__` | `__%` | `__%` | `__s` | `+__%` |
| **2** | `e.g., Identity / SSO / Email` | `__` | `__` | `__%` | `__%` | `__s` | `+__%` |
| **3** | `e.g., Workspace / Profile Setup` | `__` | `__` | `__%` | `__%` | `__s` | `+__%` |
| **4** | `e.g., Data / Template Selection` | `__` | `__` | `__%` | `__%` | `__s` | `+__%` |
| **5** | `e.g., First Value Action (Aha!)` | `__` | `__` | `__%` | `__%` | `__s` | `+__%` |
| **TOTAL** | **End-to-End Funnel** | **`__`** | **`__`** | **`__%`** | **`__%`** | **`__s`** | **Baseline $CR_{\text{total}}$** |

---

## 3. Four-Dimension Friction Diagnostic Matrix

Audit every funnel step across **Cognitive**, **Emotional**, **Mechanical**, and **Technical** friction, and explicitly classify each friction point as **Negative (Eliminate)** or **Protective (Preserve / Strengthen)**.

| Step # | Friction Dimension (`Cog / Emo / Mech / Tech`) | Observed Symptom & Telemetry Evidence (Refill Rate, Dwell, INP/LCP, Rage Clicks) | Classification (`Negative` vs. `Protective`) | Root Cause Hypothesis |
| :-: | :--- | :--- | :--- | :--- |
| **1** | `Technical` | `e.g., Mobile LCP = 3.8s; 14% bounce before hero CTA renders` | **Negative** | Unoptimized hero image and render-blocking webfont |
| **2** | `Mechanical` | `e.g., 28% drop-off on password + confirm-password fields; paste blocked` | **Negative** | Forced manual password creation instead of Passkey/SSO/Magic Link |
| **3** | `Emotional` | `e.g., 34% exit at phone number + credit card step; dwell > 45s` | **Negative** | Premature commitment gate before user experiences product value |
| **4** | `Cognitive` | `e.g., Blank-canvas dashboard with 0 sample records; 42% idle exit` | **Negative** | High intrinsic setup barrier; no starter template or guided action |
| **5** | `Cognitive / Protective` | `e.g., Production workspace deletion triggered by single click` | **Protective (Missing)** | System 1 slip risk; lacks Norman forcing function (typed confirmation) |

---

## 4. Protective Friction Verification Checklist (High-Consequence Boundaries)

Verify that irreversible or high-risk actions inside or adjacent to this flow deliberately activate System 2 scrutiny:

| High-Consequence Action | Present in Flow? (`Y/N`) | Current Guardrail | Required Protective Pattern | Status (`PASS / FAIL`) |
| :--- | :-: | :--- | :--- | :-: |
| Irreversible data / workspace deletion | `__` | `e.g., Generic OK modal` | Typed resource-name confirmation + blast-radius list + grace window | `__` |
| Financial transfer / plan charge commit | `__` | `e.g., Instant charge` | Explicit total/proration preview + step-up auth for high-value wires | `__` |
| IAM / role / public-visibility escalation | `__` | `e.g., Unconfirmed toggle` | Impact diff (*"Exposes N records publicly"*) + active confirmation | `__` |
| Reversible delete / archive / bulk edit | `__` | `e.g., Blocking modal` | **Convert to Negative-Friction Fix:** Optimistic update + 10s Undo toast | `__` |

---

## 5. Time-to-Value (TTV) Baseline vs. Engineering Target

| TTV Tier | Behavioral Definition | Current Median (p50) | Current Tail (p90) | Target Median (p50) | Primary Acceleration Lever |
| :--- | :--- | :-: | :-: | :-: | :--- |
| **TTFV (First Value / Aha!)** | `Time from entry to Aha! event` | `__m __s` | `__m __s` | **`< 3m 00s`** | Value-first sandbox, Passkey/SSO, pre-populated starter template |
| **TTBV (Basic Value)** | `Time to complete workflow with own data` | `__h __m` | `__h __m` | **`< 24h`** | 1-click OAuth data connectors, progressive profiling |
| **TTEV (Exceeding Value)** | `Time to recurring habit / team adoption` | `__ days` | `__ days` | **`<= 14 days`** | Contextual team-invite triggers, scheduled digest reminders |

---

## 6. Prioritized UI & Engineering Remediation Backlog

Translate every confirmed **Negative Friction** defect and missing **Protective Friction** guardrail into a concrete engineering specification ready for sprint execution and A/B testing.

| Priority | Step # | Target Friction Type | Concrete UI / Code / Architecture Fix | Telemetry & Acceptance Criteria | Owner |
| :-: | :-: | :--- | :--- | :--- | :--- |
| **P0** | `__` | `Emotional / Mechanical` | Move profile + billing fields out of signup into progressive profiling; enable Reverse-Trial (no card upfront). | Step survival $+15\%$ relative; zero PII collected before Aha! | `FE / Auth` |
| **P0** | `__` | `Cognitive` | Replace blank empty state with 1-click interactive starter template + persistent `"Clear sample data"` action. | Median TTFV reduced by $\ge 40\%$; Aha! rate $\ge 60\%$ of signups. | `Product / FE` |
| **P1** | `__` | `Technical` | Preload hero LCP asset, enforce `INP <= 200ms`, add `localStorage` draft recovery and HTML5 `autocomplete` tokens. | Mobile p75 `LCP <= 2.5s`, `INP <= 200ms`, `CLS <= 0.1`; 0 lost drafts. | `Web Perf` |
| **P1** | `__` | `Mechanical` | Replace blocking confirmation modals on reversible actions with optimistic UI + 10s `Undo` toast (`Ctrl+Z`). | Task completion time $-30\%$; accidental-action recovery $\ge 98\%$. | `Design Sys` |
| **P2** | `__` | `Protective` | Add typed-name forcing function + explicit blast-radius summary to irreversible workspace deletion. | Zero accidental irreversible deletions; passes System 2 audit. | `FE / Sec` |

---

## 7. Experimentation & Verification Sign-Off

- **Statistical Powering:** Before running an A/B test on any P0/P1 remediation, compute exact sample size and duration using `skills/web-performance-analytics-ab/scripts/ab_sample_size.py`.
- **Ethics Gate:** Confirm all remediations pass the 5-point **Nudge vs. Sludge Litmus Test** in `assets/behavioral-audit-rubric.md`.
- **Accessibility Gate:** Verify keyboard navigation, `aria-invalid` / `aria-describedby` inline error binding, and $\ge 44 \times 44\text{ px}$ mobile touch targets on all modified steps.
