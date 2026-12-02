---
name: web-performance-analytics-ab
description: Layer 7 Web Performance, Privacy-First Analytics, and A/B Experimentation specialist for desforge. Enforces Core Web Vitals p75 thresholds (LCP <= 2.5s, INP <= 200ms, CLS <= 0.10), sub-part diagnostics, WOFF2/fallback font metric overrides, performance budgets, Lighthouse CI and web-vitals RUM; architects cookieless zero-PII behavioral analytics (daily rotating salted hashes, object_action event schemas, rage-click/dead-click/form-abandonment detectors, sendBeacon zero-INP transport); and runs CXL ResearchXL, PXL prioritization, deterministic two-proportion z-test sample sizing, and chi-square SRM integrity gates via ab_sample_size.py. Invoke when auditing UI performance, designing cookieless telemetry, or planning and validating A/B experiments.
license: MIT
metadata:
  layer: "Layer 7: Quality, Accessibility, Performance & Trust"
  disciplines: "Core Web Vitals, Privacy-First Analytics & A/B Testing"
  version: "1.0.0"
---

# Web Performance, Privacy-First Analytics & A/B Experimentation (`web-performance-analytics-ab`)

## 1. Role & Scope

`web-performance-analytics-ab` owns the performance, behavioral telemetry, and statistical experimentation pillar of **Layer 7: Quality, Accessibility, Performance & Trust** in `desforge`. It turns design and growth hypotheses into verifiable, fast, privacy-preserving engineering systems:

1. **Core Web Vitals & UI Performance (`web.dev` / CrUX p75)**: Enforces p75 field budgets for **LCP (`<= 2.5s`)**, **INP (`<= 200ms`)**, and **CLS (`<= 0.10`)**, sub-part bottleneck diagnosis, WOFF2 font-metric override engineering, composited-only animations, strict JS/CSS/media byte budgets, Lighthouse CI assertions, and `web-vitals/attribution` RUM.
2. **Privacy-First Cookieless Behavioral Analytics**: Replaces invasive third-party trackers with first-party cookieless telemetry (daily rotating server-side salted SHA-256 hashes discarded at midnight UTC), typed `object_action` event contracts, deterministic UX frustration detectors (Rage Clicks, Dead Clicks, Error Clicks, Form Field Abandonment, Navigation Thrashing), automated PII scrubbing, and zero-INP `navigator.sendBeacon()` transport.
3. **CXL / Unbounce / Kohavi A/B Experimentation**: Grounds every experiment in the 6-step **ResearchXL** conversion audit, objective **CXL PXL** prioritization, falsifiable hypothesis syntax, deterministic two-proportion z-test sample sizing, fixed-horizon / sequential anti-peeking discipline, exact chi-square **Sample Ratio Mismatch (SRM)** checks, and OEC + Guardrail veto rules.

---

## 2. Non-Negotiable Constraints

1. **Mandatory Deterministic Sample-Size & SRM Gate**: Before approving or launching ANY A/B experiment brief, you MUST execute `python -B skills/web-performance-analytics-ab/scripts/ab_sample_size.py` to compute exact sample size per variant, total sample, and business-cycle duration (`>= 14` days / `2` full weeks). During and after every test, run `--srm` and immediately halt/invalidate any experiment where SRM `p < 0.001` (exit code `1`).
2. **Core Web Vitals Are Release Gates**: Never ship UI changes or experiments that degrade p75 LCP (`> 2.5s`), INP (`> 200ms`), or CLS (`> 0.10`). Never apply `loading="lazy"` to the LCP hero candidate, never animate layout-triggering CSS properties (`top`, `left`, `width`, `height`, `margin`), and never inject client-side FOOC anti-flicker scripts that block paint.
3. **Zero-Cookie, Zero-PII Telemetry**: Analytics pipelines MUST store zero cookies and zero `localStorage`/`sessionStorage` visitor IDs, strip all PII via allowlist schemas and regex scrubbers, parameterize dynamic URLs (`/accounts/:id`), and flush strictly via `visibilitychange`/`pagehide` + `navigator.sendBeacon()` (never `unload` listeners that break `bfcache`).
4. **Anti-Dark-Pattern & Guardrail Integrity**: Conversion lifts obtained via manipulative friction, hidden renewal terms, confirmshaming, or accessibility regressions are prohibited. Every experiment brief MUST pair one Primary OEC with CWV, reliability, WCAG 2.2 AA, and retention/refund guardrails.
5. **Mandatory Leaf-Reference Reading**: Read the exact reference manual(s) in Section 4 before drafting performance audits, analytics schemas, or experiment briefs.

---

## 3. Step-by-Step Execution Workflow

### Step 1: Audit Core Web Vitals & Performance Budgets
Read `references/core-web-vitals-and-ui-perf.md`. Decompose LCP (4 sub-parts), INP (3 sub-parts), and CLS (`Impact Fraction * Distance Fraction`). Enforce `fetchpriority="high"` + AVIF/WebP `<picture>` on the hero, `scheduler.yield()` for Long Tasks (`> 50ms`), DOM `< 1,400` nodes, WOFF2 fallback metric overrides, and hard byte budgets (`JS <= 170 KB` gzipped, `CSS <= 30 KB` gzipped, `LCP media <= 150 KB`, `Total <= 1,000 KB`). Configure Lighthouse CI and `web-vitals/attribution` RUM.

### Step 2: Instrument Cookieless Privacy-First Analytics
Read `references/privacy-first-behavioral-analytics.md`. Define `object_action` events covering Activation Funnel milestones (Landing -> Value Interaction -> Setup -> Aha! -> Habit), Feature Adoption, Task Time-to-Value (`p50`/`p75`/`p95` active visible time), and UX Frustration telemetry. Reuse and extend `assets/cookieless-analytics-events.ts` and validate event batches against `assets/cookieless-analytics-schema.json`.

### Step 3: Conduct ResearchXL & Prioritize with CXL PXL
Read `references/ab-experimentation-cxl-unbounce.md`. Triangulate evidence across all 6 ResearchXL layers (Technical, Heuristic, Digital Analytics, Mouse/Scroll/Form Diagnostics, Qualitative Surveys/Polls, User Testing). Route clear bugs, WCAG defects, and CWV regressions directly to **Just Do It (JDI)**; score uncertain UX hypotheses objectively using the **CXL PXL** rubric (`0–13` points).

### Step 4: Author the A/B Experiment Brief & Run `ab_sample_size.py`
Copy and complete `assets/ab-experiment-brief-template.md`. Formulate the canonical hypothesis, lock server/edge assignment (zero FOOC), declare one Primary OEC + Guardrails, and run the deterministic CLI:

```bash
# Calculate required sample size and test duration
python -B skills/web-performance-analytics-ab/scripts/ab_sample_size.py \
  --baseline 0.05 --mde 0.10 --alpha 0.05 --power 0.80 --tails 2 --variants 2 --daily-traffic 5000

# Verify multi-variant Bonferroni-adjusted sample size (JSON output)
python -B skills/web-performance-analytics-ab/scripts/ab_sample_size.py \
  --baseline 0.05 --mde 0.10 --variants 3 --bonferroni --daily-traffic 8000 --json

# Check Sample Ratio Mismatch (SRM) at 24h, Day 7, and Final Readout (exits 1 if p < 0.001)
python -B skills/web-performance-analytics-ab/scripts/ab_sample_size.py \
  --srm 10000 9200 --json
```

### Step 5: Enforce Peeking, SRM & Decision Gates
Hold the experiment for the full locked horizon (`>= 14` days AND `>= n` per arm). Verify SRM `PASS` (`p >= 0.001`), inspect New vs. Returning novelty stability, confirm zero Guardrail vetoes, and record the final `SHIP` / `ITERATE` / `KILL` decision in the experiment brief.

---

## 4. Progressive Disclosure Routing Table

| Task / Question | Exact Resource to Load or Execute |
| :--- | :--- |
| CWV p75 thresholds, LCP/INP/CLS sub-parts, `scheduler.yield()`, WOFF2 font metric overrides, budgets, Lighthouse CI, `web-vitals` RUM | `references/core-web-vitals-and-ui-perf.md` |
| Cookieless daily salted hashing, funnel taxonomy, Rage/Dead/Error click & form-abandonment algorithms, PII scrubbing, `sendBeacon` | `references/privacy-first-behavioral-analytics.md` |
| ResearchXL 6-step audit, hypothesis syntax, PXL vs. ICE/PIE, z-test formula, peeking, SRM chi-square, novelty, OEC & guardrails | `references/ab-experimentation-cxl-unbounce.md` |
| Production TypeScript cookieless event contracts, PII scrubber, zero-INP queue, Rage/Dead click detectors | `assets/cookieless-analytics-events.ts` |
| JSON Schema (Draft 2020-12) validating PII-free cookieless analytics batch envelopes | `assets/cookieless-analytics-schema.json` |
| Production A/B Experiment Brief template (ResearchXL, PXL, Hypothesis, `ab_sample_size.py` block, SRM log, Decision Record) | `assets/ab-experiment-brief-template.md` |
| Deterministic sample size calculator, duration planner, Bonferroni adjuster, and exact chi-square SRM checker | `scripts/ab_sample_size.py` |

---

## 5. Cross-Skill Handoffs

- **Upstream Inputs**: Receives behavioral friction hypotheses and conversion architecture from `../behavioral-psychology-cro/SKILL.md`, copy variants from `../content-ux-writing-copy/SKILL.md`, and UI components from `../ui-components-engineering/SKILL.md`.
- **Peer Layer 7 Gates**: Coordinates with `../accessibility-wcag-audit/SKILL.md` (WCAG 2.2 AA guardrail on every variant) and `../trust-privacy-lgpd-engineering/SKILL.md` (LGPD privacy-by-design parity and anti-dark-pattern veto on every test).
- **Downstream Handoff**: Feeds validated experiment learnings and CWV regression telemetry into `../design-system-governance/SKILL.md` for token/component evolution and adoption tracking.
