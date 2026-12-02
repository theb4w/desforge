# A/B Experiment Brief — `exp-<slug>`

> Fill every section before engineering implementation. An experiment MUST NOT launch until `scripts/ab_sample_size.py` has been executed, Guardrail Metrics are locked, and Anti-Dark-Pattern / WCAG 2.2 AA compliance is confirmed.

## 1. Experiment Metadata

| Field | Value |
| :--- | :--- |
| **Experiment ID** | `exp-<area>-<short-slug>` |
| **Owner (Product / Design / Eng)** | `<Role / Team Names>` |
| **Target Route(s) & Segment** | `<e.g. /pricing, mobile + desktop organic & paid visitors>` |
| **Assignment Mechanism** | `Edge / Server-side deterministic bucketing (zero client FOOC)` |
| **Traffic Allocation** | `50% Control / 50% Variant A (locked for full horizon)` |
| **Planned Window** | `YYYY-MM-DD to YYYY-MM-DD (>= 14 full days / >= 2 business cycles)` |

---

## 2. ResearchXL Evidence Summary

Summarize verified findings across the relevant ResearchXL pillars (cite exact metric dates and sample sizes):

1. **Technical & CWV Check**: Confirm zero cross-browser bugs and baseline p75 LCP/INP/CLS health on target route.
2. **Heuristic Audit**: Specific clarity, relevancy, friction, motivation, or distraction defect observed.
3. **Digital Analytics (Cookieless)**: Exact funnel step drop-off rate, segment delta, or frustration telemetry (`rage_click`, `dead_click`, `form_field_abandoned`).
4. **Qualitative / User Testing Evidence**: Direct Voice-of-Customer survey counts or observed task failures.

---

## 3. CXL PXL Prioritization Score

| PXL Criterion | Result (`Yes`/`No`) | Points |
| :--- | :---: | :---: |
| Above the fold (`+1`) | `Yes / No` | `0 or 1` |
| Noticeable within 5 seconds (`+2`) | `Yes / No` | `0 or 2` |
| Adds or removes a structural element (`+2`) | `Yes / No` | `0 or 2` |
| Designed to increase user motivation (`+1`) | `Yes / No` | `0 or 1` |
| Runs on high-traffic route (`+1`) | `Yes / No` | `0 or 1` |
| Backed by User Testing (`+1`) | `Yes / No` | `0 or 1` |
| Backed by Qualitative Feedback (`+1`) | `Yes / No` | `0 or 1` |
| Backed by Digital Analytics (`+1`) | `Yes / No` | `0 or 1` |
| Backed by Mouse / Form Diagnostics (`+1`) | `Yes / No` | `0 or 1` |
| Ease of Implementation (`<4h = 2`, `4–16h = 1`, `>16h = 0`) | `<hours>` | `0 / 1 / 2` |
| **Total PXL Score** | — | **`/ 13`** |

---

## 4. Formal Testable Hypothesis

> **Because we observed** `<ResearchXL quantitative + qualitative evidence>`,
> **we believe that** `<exact UI, copy, layout, or flow change>`
> **for** `<exact audience segment>`
> **will cause** `<single Primary OEC metric>` **to improve by at least** `<MDE relative % / absolute pp>`
> **because** `<explicit behavioral or ergonomic mechanism>`.
> **We will confirm success without harming** `<CWV, error rate, retention/refund, WCAG 2.2 AA guardrails>`.

---

## 5. Control vs. Variant Specification

| Dimension | Control (`control`) | Variant (`variant_a`) |
| :--- | :--- | :--- |
| **Visual / Copy Spec** | `<Current production implementation>` | `<Exact delta: copy, component, token, layout>` |
| **Accessibility Check** | Baseline WCAG 2.2 AA | Verified contrast (`check_color_contrast.py`), keyboard focus order, ARIA labels |
| **Anti-Dark-Pattern Check** | Compliant | Zero confirmshaming, zero hidden fees, zero fake urgency, equal Accept/Reject parity |
| **Telemetry Exposure Trigger** | `experiment_exposed` fired server/edge on eligible render | `experiment_exposed` fired at identical lifecycle point as Control |

---

## 6. Deterministic Sample Size & Duration (`ab_sample_size.py`)

Paste the verbatim command and output from `python -B skills/web-performance-analytics-ab/scripts/ab_sample_size.py`:

```bash
python -B skills/web-performance-analytics-ab/scripts/ab_sample_size.py \
  --baseline <p1> --mde <relative_mde> --alpha 0.05 --power 0.80 --tails 2 --variants 2 --daily-traffic <daily_n>
```

```json
{
  "baseline_rate": 0.05,
  "target_rate": 0.055,
  "sample_size_per_variant": 31234,
  "total_sample_size": 62468,
  "estimated_days": 13,
  "recommended_min_days": 14
}
```

- **Peeking Policy**: Fixed-horizon pre-commitment. Final p-value evaluated ONCE after reaching BOTH `>= sample_size_per_variant` per arm AND `>= 14` full days.

---

## 7. Primary OEC & Guardrail Metrics

| Tier | Metric | Baseline | Veto / Success Threshold |
| :--- | :--- | :---: | :--- |
| **Primary OEC** | `<e.g. trial_started conversion rate>` | `<p1>` | Two-tailed `p < alpha_adj` AND positive lift `>= practical threshold` |
| **CWV Guardrail — LCP** | p75 LCP on target route | `<ms>` | Must remain `<= 2500ms` and delta `<= +100ms` |
| **CWV Guardrail — INP** | p75 INP on target route | `<ms>` | Must remain `<= 200ms` and delta `<= +25ms` |
| **CWV Guardrail — CLS** | p75 CLS on target route | `<score>` | Must remain `<= 0.10` and delta `<= +0.02` |
| **Reliability Guardrail** | Client JS error / API 5xx rate | `<rate>` | Zero statistically significant regression |
| **Retention / Ethics Guardrail** | 14-day cancellation / refund / support rate | `<rate>` | Non-inferior to Control |

---

## 8. Sample Ratio Mismatch (SRM) Verification Log

Run `python -B skills/web-performance-analytics-ab/scripts/ab_sample_size.py --srm <control_n> <variant_n>` at 24 hours, Day 7, and Final Readout. Halt immediately if `p < 0.001`.

| Checkpoint | Control `n` | Variant `n` | Chi-Square ($\chi^2$) | p-value | SRM Status (`PASS` / `FAIL`) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **24-Hour Smoke Check** | — | — | — | — | `PASS / FAIL` |
| **Day 7 Midpoint Check** | — | — | — | — | `PASS / FAIL` |
| **Final Horizon Readout** | — | — | — | — | `PASS / FAIL` |

---

## 9. Final Readout & Ship / Iterate / Kill Decision Record

- **Observed Control Rate**: `<c_conv / c_n = p_c>`
- **Observed Variant Rate**: `<v_conv / v_n = p_v>`
- **Observed Relative Lift & 95% CI**: `<+X.X% [CI_low, CI_high]>`
- **Two-Tailed p-value**: `<p>`
- **Guardrails Passed**: `Yes / No`
- **New vs. Returning Novelty Check**: `<Consistent / Divergent>`
- **Decision**: `SHIP` | `ITERATE` | `KILL`
- **Documented Learning (Archived in Knowledge Base)**: `<1–3 concise sentences capturing what we learned about user behavior regardless of win/loss>`
