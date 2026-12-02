# A/B Experimentation Manual (CXL Institute, Unbounce & Kohavi)

This reference establishes the rigorous conversion research, hypothesis engineering, prioritization, statistical power calculation, and experiment validity gates for `desforge`. Grounded in **CXL Institute** (Peep Laja, Ton Wesseling, Georgi Georgiev), **Unbounce** conversion methodology, and **Kohavi, Tang & Xu** (*Trustworthy Online Controlled Experiments*), it eliminates guesswork, underpowered tests, and false-positive shipping decisions.

**Mandatory Tool Gate**: Before approving or launching ANY A/B experiment brief, run `python -B skills/web-performance-analytics-ab/scripts/ab_sample_size.py` to compute deterministic sample size, test duration, and post-launch Sample Ratio Mismatch (SRM) integrity.

---

## 1. ResearchXL 6-Step Conversion Research Framework (CXL)

Never brainstorm A/B test ideas in a vacuum. High win-rate experimentation begins with triangulated evidence across six sequential research layers:

| Step | Research Method | Concrete Investigation Activities | Primary Output Artifacts |
| :--- | :--- | :--- | :--- |
| **1. Technical Analysis** | Cross-browser, cross-device, and CWV speed audit | Compare conversion rates by browser, OS, viewport width, and device class; inspect JS console errors, broken form validation, and p75 LCP/INP/CLS regressions | Ranked bug & performance defect list (fix immediately without A/B testing!) |
| **2. Heuristic Analysis** | Structured page-by-page expert walkthrough | Evaluate every key landing and funnel screen against 5 dimensions: **Clarity** (UVP understood in 5s), **Relevancy** (message match from ad/link), **Friction** (unnecessary fields, jargon, cognitive load), **Motivation** (proof, risk reversal), and **Distraction** (competing CTAs) | Annotated screen audit with candidate problem statements |
| **3. Digital Analytics** | Cookieless funnel, segment, and drop-off analysis | Audit telemetry integrity first; locate exact funnel steps with highest absolute drop-off volume; segment by traffic source, new vs. returning, and mobile vs. desktop; inspect UX frustration telemetry (rage clicks, dead clicks, form abandonment) | Quantified leak map prioritized by recoverable volume |
| **4. Mouse Tracking & Scroll Diagnostics** | Aggregated click maps, scroll-depth curves, and form analytics | Identify where attention drops below the fold, which non-interactive elements attract dead clicks, and which specific form fields exhibit high correction loops or abandonment | Visual attention & field-friction diagnostics |
| **5. Qualitative Surveys & Polls** | On-site exit/hesitation micro-polls + post-conversion customer surveys | Ask open-ended friction questions ("What nearly stopped you from completing this step today?", "What question remained unanswered on this page?") and code responses into frequency themes | Voice-of-Customer (VoC) objection taxonomy |
| **6. User Testing** | Moderated or unmoderated task-based observation (`5–8` representative users per segment) | Assign realistic jobs-to-be-done tasks (find pricing, compare plans, complete checkout) with think-aloud protocol; observe where users hesitate, misinterpret labels, or abandon | Video/transcript evidence of mental-model mismatches |

**Engineering Rule**: Categorize every ResearchXL finding into one of four buckets:
1. **Just Do It (JDI)**: Clear technical bugs, broken links, WCAG 2.2 AA failures, or obvious CWV bottlenecks — ship directly without burning experiment traffic.
2. **Test**: High-impact UI, copy, layout, pricing presentation, or flow changes where user response is uncertain — advance to hypothesis formulation and PXL scoring.
3. **Investigate**: Ambiguous signals requiring deeper instrumentation or user interviews before designing a solution.
4. **Instrument**: Missing analytics events or broken funnel visibility — fix tracking before testing.

---

## 2. Testable Hypothesis Formulation

A valid hypothesis ties verified ResearchXL evidence to a falsifiable UI change, a defined audience segment, a single primary metric (OEC), a realistic Minimum Detectable Effect (MDE), and an explicit behavioral mechanism.

### 2.1 Canonical Hypothesis Syntax

> **Because we observed** `[quantitative + qualitative ResearchXL evidence]`,
> **we believe that** `[specific, unambiguous UI/copy/flow intervention]`
> **for** `[exact target segment & device scope]`
> **will cause** `[primary KPI / OEC]` **to improve by at least** `[MDE % relative / absolute]`
> **because** `[underlying behavioral, cognitive, or ergonomic mechanism]`.
> **We will confirm success without harming** `[guardrail metrics: CWV, error rate, refund/churn, WCAG]`.

#### Good vs. Bad Hypothesis Comparison

- **BAD (Vague, untestable, no evidence, no MDE)**:
  > "Making the pricing page cleaner and changing the CTA button to green will increase conversions because users like modern designs."
- **GOOD (Evidence-backed, falsifiable, bounded)**:
  > "Because cookieless form analytics show 38% of mobile pricing visitors abandon on the billing-cycle toggle and exit-poll respondents cite uncertainty about annual cancellation terms (24 of 61 responses), we believe that displaying plain-language monthly/annual price parity with an inline cancellation guarantee directly beneath the primary CTA for mobile pricing visitors will increase trial-start conversion by at least +12% relative (`4.20% -> 4.70%`) because reducing perceived commitment risk lowers decision friction. Guardrails: p75 INP `<= 200ms`, CLS `<= 0.10`, 14-day trial-to-paid retention non-inferior."

---

## 3. Prioritization Frameworks: CXL PXL vs. ICE vs. PIE

Subjective scoring models (**ICE**: Impact, Confidence, Ease; **PIE**: Potential, Importance, Ease) suffer from cognitive bias—loudest opinions inflate "Impact" and "Confidence" to 9/10. **CXL PXL** replaces arbitrary 1–10 guesses with objective binary and weighted rubric criteria anchored in research evidence.

### 3.1 Framework Comparison

| Framework | Scoring Inputs | Scale | Strengths | Primary Weakness |
| :--- | :--- | :--- | :--- | :--- |
| **CXL PXL** (Recommended Default) | Binary/weighted objective rubric (above fold, noticeable in `< 5s`, backed by user testing/analytics/qualitative, adds/removes element, high-traffic page, ease of build) | `0–13` weighted points | Eliminates HiPPO opinion bias; forces ResearchXL evidence before high priority | Requires completed ResearchXL audit |
| **ICE** (Sean Ellis) | Impact (`1–10`) + Confidence (`1–10`) + Ease (`1–10`) averaged | `1–10` | Fast triage for early-stage teams | Confidence and Impact are highly subjective |
| **PIE** (WiderFunnel) | Potential (`1–10`) + Importance (`1–10`) + Ease (`1–10`) averaged | `1–10` | Highlights high-traffic pages via Importance | Still vulnerable to uncalibrated scoring |

### 3.2 Objective CXL PXL Scoring Rubric

| Criterion | Question (Objective Yes/No) | Points if Yes | Points if No |
| :--- | :--- | :---: | :---: |
| **Above the fold** | Is the change visible above the fold on desktop and mobile? | `1` | `0` |
| **Noticeable within 5 seconds** | Does a first-time viewer immediately notice the change within 5 seconds? | `2` | `0` |
| **Adds or removes an element** | Does the variant structurally add a needed trust/value element or remove friction (rather than merely tweaking color)? | `2` | `0` |
| **Designed to increase user motivation** | Does it directly strengthen UVP clarity, social proof, or risk reversal? | `1` | `0` |
| **Runs on high-traffic page(s)** | Does the target route receive sufficient traffic to reach required sample size within `14–42` days? | `1` | `0` |
| **Addresses issue discovered via User Testing** | Backed by direct behavioral observation in user testing? | `1` | `0` |
| **Addresses issue discovered via Qualitative Feedback** | Backed by surveys, exit polls, or support transcripts? | `1` | `0` |
| **Addresses issue discovered via Digital Analytics** | Backed by funnel drop-off, segment gap, or frustration telemetry? | `1` | `0` |
| **Addresses issue discovered via Mouse/Form Tracking** | Backed by scroll, dead-click, or form-abandonment data? | `1` | `0` |
| **Ease of implementation** | `2` = `< 4` engineering hours; `1` = `4–16` hours; `0` = `> 16` hours | `0 / 1 / 2` | `0` |

---

## 4. Statistical Foundations & Sample Size Mathematics

### 4.1 Exact Two-Proportion Z-Test Sample Size Formula

For a binary conversion metric with baseline conversion rate $p_1 \in (0, 1)$, target variant conversion rate $p_2 = p_1(1 + \delta_{\text{rel}})$ (or $p_2 = p_1 + \delta_{\text{abs}}$), pooled proportion $\bar{p} = \frac{p_1 + p_2}{2}$, significance level $\alpha$, and statistical power $1 - \beta$, the required sample size **per variant** $n$ is:

$$n = \left\lceil \frac{\left(Z_{1 - \alpha/t}\sqrt{2\bar{p}(1-\bar{p})} + Z_{1 - \beta}\sqrt{p_1(1-p_1) + p_2(1-p_2)}\right)^2}{(p_2 - p_1)^2} \right\rceil$$

Where:
- $t = 2$ for a **two-tailed test** (mandatory default to detect both positive lifts and regressions), so $Z_{1-\alpha/2} = \Phi^{-1}(0.975) \approx 1.959964$ at $\alpha = 0.05$.
- $Z_{1-\beta} = \Phi^{-1}(0.80) \approx 0.841621$ at $80\%$ power, or $\Phi^{-1}(0.90) \approx 1.281552$ at $90\%$ power.
- Total required sample across $k$ equal-split arms is $N_{\text{total}} = k \cdot n$.

### 4.2 Normative Parameter Standards

| Parameter | Normative Default | High-Stakes / Revenue-Critical | Engineering Rationale |
| :--- | :--- | :--- | :--- |
| **Significance Level ($\alpha$)** | `0.05` (95% confidence) | `0.01` (99% confidence) | Controls Type I false-positive rate (shipping a neutral or harmful variant) |
| **Test Tails** | **Two-tailed** (`tails = 2`) | **Two-tailed** (`tails = 2`) | Never use one-tailed tests to cut sample size; regressions must be detectable |
| **Statistical Power ($1 - \beta$)** | `0.80` (80% minimum) | `0.90` (90%) | Controls Type II false-negative rate (missing real improvements) |
| **Minimum Detectable Effect (MDE)** | Realistic `5%–15%` relative lift | Calibrated to historical win distribution | Detecting a `1%` relative lift on a `5%` baseline requires `> 3,000,000` users per arm; set MDE to the smallest lift worth engineering cost |
| **Minimum Duration** | **`>= 14` full days (2 complete 7-day business cycles)** | `>= 14–28` full days | Smooths weekday vs. weekend purchasing behavior, payroll cycles, and initial novelty noise |
| **Maximum Duration** | `<= 42–56` days (`6–8` weeks) | `<= 56` days | Beyond 6–8 weeks, browser state resets, seasonality shifts, and marketing mix changes corrupt attribution |

### 4.3 Deterministic Calculation via `scripts/ab_sample_size.py`

Never estimate sample sizes mentally or rely on inconsistent web widgets. Execute the bundled Python CLI:

```bash
# Standard 2-arm test: 5% baseline, +10% relative MDE (5.0% -> 5.5%), 5,000 daily eligible visitors
python -B skills/web-performance-analytics-ab/scripts/ab_sample_size.py \
  --baseline 0.05 --mde 0.10 --daily-traffic 5000

# Multi-variant test (Control + 2 Variants = 3 arms) with Bonferroni correction
python -B skills/web-performance-analytics-ab/scripts/ab_sample_size.py \
  --baseline 0.04 --mde 0.12 --variants 3 --bonferroni --daily-traffic 8000 --json

# Post-launch Sample Ratio Mismatch (SRM) integrity check
python -B skills/web-performance-analytics-ab/scripts/ab_sample_size.py \
  --srm 10000 9200 --json
```

---

## 5. Experiment Integrity & Validity Threats

### 5.1 Peeking / Optional Stopping Problem

Checking the p-value daily and stopping the moment $p < 0.05$ destroys statistical validity. Under a true null hypothesis ($p_1 = p_2$), peeking 10 times during a fixed-horizon test inflates the false-positive rate from `5%` to **`19%–30%+`**.

**Approved Countermeasures**:
1. **Fixed-Horizon Pre-Commitment (Default)**: Lock sample size $n$ and duration (`>= 14` days) before launch via `ab_sample_size.py`. Inspect only health/SRM/guardrail monitors mid-test; compute the final hypothesis test **once** when both sample size and 2-cycle duration gates are met.
2. **Group Sequential Alpha Spending**: If interim stopping is operationally required, pre-specify exact interim look checkpoints using **O'Brien-Fleming** or **Lan-DeMets** alpha-spending boundaries (requiring extreme early thresholds like $p < 0.0005$ at 25% sample).
3. **Always-Valid Sequential Testing**: Use mixture Sequential Probability Ratio Tests (mSPRT) with always-valid confidence sequences if continuous monitoring is built into the experimentation platform.

### 5.2 Sample Ratio Mismatch (SRM) — Chi-Square Goodness-of-Fit Gate

SRM occurs when observed traffic allocation deviates significantly from the configured split (for example, configured `50/50` observes `10,000` vs. `9,200`). **An experiment with SRM is invalid and MUST be halted and invalidated—never analyzed or shipped.**

$$\chi^2 = \sum_{i=1}^{k} \frac{(O_i - E_i)^2}{E_i}, \quad \text{df} = k - 1$$

- **Decision Threshold**: Flag SRM whenever $p < 0.001$ (for 2 arms at `df = 1`, $\chi^2 > 10.8276$).
- **Common SRM Root Causes**:
  1. Client-side redirect flicker causing users to bounce before Variant exposure fires.
  2. Asymmetric bot/crawler filtering across arms.
  3. Variant JavaScript error breaking telemetry beacon transmission in one arm.
  4. Faulty randomization hashing (for example, reusing a correlated hash salt from an overlapping experiment).

### 5.3 Additional Validity Threats & Controls

| Threat | Mechanism | Mandatory Engineering Control |
| :--- | :--- | :--- |
| **Multiple Comparisons Inflation** | Testing $m$ variants or slicing $m$ post-hoc segments inflates family-wise error rate to $1 - (1 - \alpha)^m$ (`18.5%` at $m=4$) | Apply **Bonferroni correction** ($\alpha_{\text{adj}} = \alpha / m$) for multiple variants (`--bonferroni` flag in `ab_sample_size.py`) or **Benjamini-Hochberg FDR** for exploratory secondary metrics |
| **Novelty & Primacy Effects** | Returning users initially click a new layout out of curiosity (novelty) or resist unfamiliar navigation (primacy), reversing the apparent winner after week 1 | Run for `>= 2` full weeks and segment results by **New vs. Returning** users in post-test diagnostics |
| **Simpson's Paradox** | Changing traffic allocation mid-test across heterogeneous segments (e.g., ramping variant from `20%` to `50%` during a promo spike) reverses the aggregated winner | Never change traffic allocation weights mid-experiment; if ramping from 10% -> 50%, discard the ramp-up period and restart the fixed-horizon clock |
| **Flicker / FOOC (Flash of Original Content)** | Client-side DOM mutation scripts repaint the hero 300ms after first paint, degrading LCP, generating CLS, and biasing user perception | Execute experiment bucketing **server-side or at CDN Edge** before HTML streaming; forbid render-blocking anti-flicker hiding snippets that stall LCP |

---

## 6. OEC (Overall Evaluation Criterion) & Guardrail Metrics

Every experiment brief MUST declare exactly **one Primary OEC** (deciding ship/kill) and a fixed suite of **Guardrail Metrics** (non-inferiority safety checks that veto shipping even if OEC wins):

| Metric Tier | Metric Examples | Release Decision Rule |
| :--- | :--- | :--- |
| **Primary OEC** (Exactly 1) | Completed checkout rate, activated workspace rate, revenue per visitor (RPV) | Must achieve statistical significance ($p < \alpha_{\text{adj}}$) with lift meeting practical significance threshold |
| **Performance Guardrails** | p75 LCP (`<= 2.5s`), p75 INP (`<= 200ms`), p75 CLS (`<= 0.10`) | Veto ship if Variant degrades any CWV p75 across a rating boundary or by `> 100ms` LCP / `> 25ms` INP / `> 0.02` CLS |
| **Reliability Guardrails** | Client JS error rate, API `5xx` rate, checkout failure rate | Veto ship on any statistically significant increase |
| **Business & Ethical Guardrails** | 14-day refund/cancellation rate, support ticket rate, WCAG 2.2 AA `axe-core` violations, anti-dark-pattern audit | Veto ship if short-term conversion lift is offset by higher churn, support load, or manipulative friction |

---

## 7. Anti-Patterns & Failure Modes

| Failure Mode | Symptom | Root Cause | Concrete Remediation |
| :--- | :--- | :--- | :--- |
| **Shipping Underpowered Noise** | "Winning" variants fail to lift revenue in production | Running tests on low-traffic pages for 5 days with 200 conversions per arm | Run `ab_sample_size.py` upfront; if duration exceeds `56` days, test higher-leverage changes (larger MDE) or rely on qualitative UX research + JDI fixes |
| **Stopping Early on First Green `p < 0.05`** | 30%+ false-positive ship rate and flat YoY growth | Daily peeking without alpha spending | Enforce fixed-horizon lock (`>= 14` days AND `>= n` per arm) in the experiment brief before launch |
| **Ignoring SRM** | Implausible `+28%` conversion lift from a minor copy change | Broken tracking or redirect latency dropping 8% of Variant visitors | Run `ab_sample_size.py --srm` at 24h, day 7, and final readout; halt immediately if `p < 0.001` |
| **Testing Dark Patterns for Short-Term Lift** | Signup rate rises `+9%`, but 30-day churn spikes `+18%` and trust erodes | Pre-checked add-ons, hidden renewal terms, or fake countdown timers | Enforce anti-dark-pattern compliance and 14/30-day retention guardrails on every experiment |
| **Testing Broken Basics** | Wasting 3 weeks of traffic validating a bug fix | Putting clear accessibility defects or slow LCP heroes into A/B tests | Classify technical bugs, WCAG failures, and obvious CWV regressions as **Just Do It (JDI)** |
