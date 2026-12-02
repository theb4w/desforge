# Behavioral Psychology & Ethical CRO Audit Rubric

> **Artifact Type:** Executable 0–3 Scoring Rubric & Release Gate
> **Skill:** `behavioral-psychology-cro`
> **Usage:** Score every landing page, onboarding flow, pricing table, checkout funnel, or high-stakes settings workflow prior to release or A/B experimentation.

---

## 1. Scoring Scale & Release Gate Thresholds

Each criterion is scored from **0 to 3**:

| Score | Rating | Operational Meaning | Action Required |
| :-: | :--- | :--- | :--- |
| **0** | **Critical Failure / Blocker** | Active sludge, severe cognitive overload, broken ergonomics, or ethics violation. | **BLOCK RELEASE.** Immediate engineering remediation required. |
| **1** | **Substandard** | Significant friction, poor visual hierarchy, or unvalidated behavioral assumptions. | **FIX BEFORE LAUNCH** (or schedule P1 sprint remediation for legacy flows). |
| **2** | **Compliant** | Meets baseline behavioral science, cognitive ergonomics, and ethical standards. | **PASS.** Eligible for iterative A/B optimization. |
| **3** | **Exemplary** | Best-in-class clarity, effortless flow, verified TTV acceleration, and zero sludge. | **BENCHMARK.** Reuse as reference pattern across the design system. |

### Hard Release Gates (Non-Negotiable)
1. **Zero-Sludge Veto:** Any score of **0** in **Section D (Nudge vs. Sludge Litmus Test)** automatically fails the entire audit regardless of total score.
2. **Minimum Composite Score:** Target **$\ge 42 / 54$ ($\ge 78\%$)** with **zero** criteria scored at **0** before shipping to production.

---

## 2. Audit Metadata

| Field | Value |
| :--- | :--- |
| **Surface / Flow Audited** | `Enter flow name, route, or Figma frame URL` |
| **Target User Segment / JTBD** | `Enter primary persona and core job-to-be-done` |
| **Auditor / Reviewer** | `Enter reviewer name and role` |
| **Audit Date** | `YYYY-MM-DD` |
| **Baseline Conversion / TTFV** | `CR: __% | Median TTFV: __ min __ sec` |

---

## 3. Domain Scoring Matrix (18 Criteria × 0–3 = 54 Points Max)

### Section A: Pre-Attentive Saliency & Visual Attention (Max 9 pts)

| ID | Criterion | 0 (Blocker) | 1 (Substandard) | 2 (Compliant) | 3 (Exemplary) | Score |
| :--- | :--- | :--- | :--- | :--- | :--- | :-: |
| **A1** | **Primary Focal Isolation** | 3+ competing high-contrast CTAs fight for attention in one viewport. | Primary CTA shares accent hue with decorative badges or banners. | Single unmistakable primary CTA using isolated pop-out color/size. | Eye-tracking/squint test confirms immediate (< 500 ms) gaze fixation on UVP + CTA. | `__/3` |
| **A2** | **Visual Hierarchy & Scan Path** | Wall of uniform text; no scannable headings, bullets, or F/Z-pattern anchors. | Headings exist but lack clear typographic contrast or semantic grouping. | Clean 3-level typographic hierarchy guiding natural F/Z-pattern scanning. | Effortless 5-second comprehension verified; every visual cue reinforces hierarchy. | `__/3` |
| **A3** | **Motion & Peripheral Restraint** | Auto-playing carousels, pulsing badges, or kinetic banners hijack peripheral vision. | Unnecessary decorative animations compete with primary reading/input tasks. | Purposeful state-transition motion only; honors `prefers-reduced-motion`. | Zero attention hijacking; micro-motion guides spatial orientation cleanly. | `__/3` |

### Section B: Self-Determination Theory (SDT) Needs (Max 9 pts)

| ID | Criterion | 0 (Blocker) | 1 (Substandard) | 2 (Compliant) | 3 (Exemplary) | Score |
| :--- | :--- | :--- | :--- | :--- | :--- | :-: |
| **B1** | **Autonomy Support** | Coercive gating, forced upsells, or zero escape/skip paths during non-critical steps. | Users can skip/opt out, but controls are buried or confusingly labeled. | Clear voluntary control, transparent choices, and non-punitive skip/exit options. | User actively tailors workflow at their own pace; full agency with zero guilt copy. | `__/3` |
| **B2** | **Competence Support** | Cryptic errors, blank-canvas paralysis, or unguided complex setup causing failure. | Basic documentation exists externally, but inline UI leaves users guessing. | Inline guidance, forgiving inputs, and immediate constructive feedback loops. | Scaffolded templates and progressive feedback build immediate user mastery. | `__/3` |
| **B3** | **Relatedness & Authentic Social Proof** | Fabricated reviews, fake live-viewer counters, or robotic, hostile system tone. | Generic unverified testimonials or mismatched brand voice. | Human, respectful microcopy paired with verifiable, context-relevant social proof. | Domain-specific peer evidence and collaborative features foster genuine trust. | `__/3` |

### Section C: Ethical Cognitive Bias Governance (Max 9 pts)

| ID | Criterion | 0 (Blocker) | 1 (Substandard) | 2 (Compliant) | 3 (Exemplary) | Score |
| :--- | :--- | :--- | :--- | :--- | :--- | :-: |
| **C1** | **Framing & Anchoring Honesty** | Fake crossed-out "original" prices, bogus countdown timers, or deceptive decoy tiers. | Vague savings claims (`"Save big!"`) without verifiable unit math. | Transparent unit pricing, factual annual-vs-monthly math, honest tier anchoring. | RECAP-grade cost clarity with interactive real-usage mapping and zero gimmicks. | `__/3` |
| **C2** | **Loss Aversion & Risk Reversal** | Fear-mongering copy or hidden cancellation penalties weaponizing loss aversion. | Risk-reversal terms (trial end, refund window) buried in legal footnotes. | Clear upfront risk-reversal (no-card trial, plain-language refund/cancel policy). | Proactive renewal reminders and frictionless self-serve downgrade eliminate regret. | `__/3` |
| **C3** | **Choice Architecture Structure (NUDGES)** | Unstructured list of > 7 unfilterable options with abstract vendor jargon. | Basic comparison table present, but technical specs lack human-outcome mapping. | Options structured via EBA filters or $\le 4$ tiers with clear human-outcome mappings. | Diff-only comparison mode, contextual recommendation rationale, and Undo-over-Confirm. | `__/3` |

### Section D: Nudge vs. Sludge 5-Point Litmus Test — HARD GATE (Max 9 pts)

| ID | Criterion | 0 (BLOCKER / SLUDGE) | 1 (Substandard) | 2 (Compliant) | 3 (Exemplary) | Score |
| :--- | :--- | :--- | :--- | :--- | :--- | :-: |
| **D1** | **Transparency & Welfare Alignment** | Covert framing, drip pricing, or pattern designed against user's stated interest. | Pricing or terms partially obscured until late in the checkout flow. | All costs, renewals, and data uses disclosed clearly before commitment. | Passes Rawlsian publicity test; proactively surfaces cost-saving alternatives. | `__/3` |
| **D2** | **Click-Parity & Reversibility** | Roach motel: canceling/downgrading requires more steps or a different channel (phone). | Cancellation is online but gated behind 3+ dark retention/guilt screens. | Self-serve opt-out/cancel matches signup click depth ($\le$ enrollment effort). | 1-click cancel/downgrade with clean data export and zero confirmshaming. | `__/3` |
| **D3** | **Informed Consent & Ethical Defaults** | Pre-checked paid add-ons, pre-checked marketing, or asymmetric cookie Accept/Reject. | Consent options exist, but "Reject" has weaker visual contrast or extra clicks. | Strict opt-in for billing/marketing/tracking; equal visual prominence for Accept/Reject. | Unbundled granular preferences, beneficial safety defaults, full LGPD/GDPR parity. | `__/3` |

### Section E: Cognitive Load & Progressive Disclosure (Max 9 pts)

| ID | Criterion | 0 (Blocker) | 1 (Substandard) | 2 (Compliant) | 3 (Exemplary) | Score |
| :--- | :--- | :--- | :--- | :--- | :--- | :-: |
| **E1** | **Extraneous Load & Split-Attention** | Dense clutter, top-only error banners separated from inputs, placeholder-as-label. | Persistent labels exist, but layout clutter and redundant prose slow comprehension. | Inline errors (`aria-describedby`), persistent labels, clean visual grouping. | Zero split-attention or redundancy; every pixel serves intrinsic task or germane schema. | `__/3` |
| **E2** | **Working Memory Chunking (Cowan $4 \pm 1$)** | Flat ungrouped forms (> 8 fields) or cards stuffed with 7+ competing data points. | Some grouping applied, but menus/cards still exceed 5–6 dense elements. | Forms chunked into `<fieldset>` groups of 3–4 fields; cards capped at $\le 4$ metrics. | Formatted numeric chunking (`4-4-4-4`), concise nav ($\le 6$), effortless recognition. | `__/3` |
| **E3** | **Progressive Disclosure & Decision Fatigue** | All power-user flags exposed upfront OR critical controls buried $> 3$ levels deep. | Multi-step wizard lacks persistent context summary, forcing recall across steps. | 80/20 visibility split; disclosure capped at $\le 2$ levels; 1 primary decision per step. | Telemetry-verified 80/20 split, persistent summary rail, auto-saved resumable state. | `__/3` |

### Section F: Friction Engineering & Time-to-Value (Max 9 pts)

| ID | Criterion | 0 (Blocker) | 1 (Substandard) | 2 (Compliant) | 3 (Exemplary) | Score |
| :--- | :--- | :--- | :--- | :--- | :--- | :-: |
| **F1** | **Negative Friction Elimination** | Forced 8+ field signup/credit-card wall, broken autofill, or paste disabled. | Excess optional fields on critical path; slow validation ($> 400\text{ ms}$) with no feedback. | Minimal critical fields, HTML5 `autocomplete`, Passkey/SSO, CWV within budget. | Optimistic UI ($< 100\text{ ms}$), `localStorage` draft recovery, sub-400 ms Doherty compliance. | `__/3` |
| **F2** | **Protective Friction at Irreversible Boundaries** | 1-click irreversible delete/transfer with zero forcing function or recovery window. | Generic `"Are you sure? [OK]"` modal vulnerable to System 1 reflex clicks. | Typed confirmation or step-up auth + explicit blast-radius preview for destructive ops. | Norman forcing functions on destructive ops + Undo-over-Confirm on reversible ops. | `__/3` |
| **F3** | **TTV & Activation Architecture** | Blank-canvas empty state; user cannot reach Aha! moment within 10+ minutes. | Setup checklist exists, but requires manual data entry before seeing any value. | Pre-populated templates and clear Setup $\rightarrow$ Aha! path (< 3 min TTFV). | Value-first sandbox or Reverse-Trial; verified Aha! telemetry (< 60 s TTFV). | `__/3` |

---

## 4. Score Summary & Remediation Triggers

| Section | Max Score | Actual Score | Blockers (0s) | Required Remediation Trigger |
| :--- | :-: | :-: | :-: | :--- |
| **A. Pre-Attentive Saliency** | 9 | `__` | `__` | Any score $\le 1$: Redesign visual hierarchy and isolate single primary CTA. |
| **B. SDT Psychological Needs** | 9 | `__` | `__` | Any score $\le 1$: Rewrite coercive/robotic copy; add inline competence scaffolding. |
| **C. Ethical Bias Governance** | 9 | `__` | `__` | Any score $\le 1$: Remove deceptive anchoring/scarcity; add RECAP/outcome mappings. |
| **D. Nudge vs. Sludge (HARD GATE)** | 9 | `__` | `__` | **Any 0 = IMMEDIATE RELEASE BLOCK.** Enforce click-parity and strict opt-in consent. |
| **E. Cognitive Load & Disclosure** | 9 | `__` | `__` | Any score $\le 1$: Apply Cowan $4 \pm 1$ chunking, inline errors, and 80/20 disclosure. |
| **F. Friction & TTV Engineering** | 9 | `__` | `__` | Any score $\le 1$: Complete `friction-ttv-audit-sheet.md` and deploy TTV acceleration. |
| **TOTAL** | **54** | **`__`** | **`__`** | **Release Gate:** Total $\ge 42/54$ AND **0** Blockers across all sections. |
