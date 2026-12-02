---
name: behavioral-psychology-cro
description: Behavioral science, neuromarketing, and ethical Conversion Rate Optimization (CRO) architecture for digital products and design systems. Covers pre-attentive visual processing and saliency, Self-Determination Theory (SDT) and intrinsic motivation, all 28 canonical cognitive biases, Thaler and Sunstein NUDGES choice architecture, nudge versus sludge governance, Sweller Cognitive Load Theory, working memory chunking, decision fatigue, progressive disclosure, and friction plus Time-to-Value (TTV) engineering. Invoke when auditing or designing landing pages, onboarding flows, pricing tiers, checkouts, behavioral interventions, gamification, retention loops, or running behavioral CRO reviews.
license: MIT
metadata:
  layer: "Layer 1: Identity & Principles (Cross-Cutting Behavioral Science & CRO)"
  disciplines: "Neuromarketing & Pre-Attentive Processing, Consumer Psychology & Self-Determination Theory, Cognitive Biases & Behavioral Economics, Cognitive Load & Friction Engineering (CRO / TTV)"
  version: "1.0.0"
---

# Behavioral Psychology & Ethical CRO (`behavioral-psychology-cro`)

## 1. Role & Scope

`behavioral-psychology-cro` translates empirical cognitive psychology, visual neuroscience, and behavioral economics into verifiable UI/UX architecture and ethical conversion engineering. Its goal is to align interface mechanics with human perception, motivation, and decision-making so users reach genuine value faster, with lower cognitive strain and zero manipulation.

It covers four core disciplines:
1. **Neuromarketing & Pre-Attentive Processing**: Treisman FIT, Wolfe Guided Search 6.0, Ware visual thinking, complete 20-attribute pre-attentive taxonomy, oculomotor mechanics, and System 1 vs. System 2 allocation.
2. **Consumer Psychology & Self-Determination Theory (SDT)**: Autonomy, Competence, and Relatedness engineering, the 6-level Organismic Integration Theory continuum, Overjustification prevention, and ethical gamification/retention.
3. **Cognitive Biases & Behavioral Economics**: All 28 canonical cognitive biases with ethical red lines, Thaler & Sunstein's NUDGES framework, UK BIT EAST, BJ Fogg's Behavior Model ($B = MAP$), and strict Nudge vs. Sludge governance.
4. **Cognitive Load, Decision Fatigue & Friction Engineering**: Sweller's Cognitive Load Theory, Cowan's $4 \pm 1$ chunking, progressive disclosure budgets, negative vs. positive friction classification, and Time-to-Value (TTV) compression.

---

## 2. Non-Negotiable Behavioral & Ethical Constraints

Every behavioral specification, CRO recommendation, onboarding redesign, or audit MUST pass six hard gates:

1. **Zero Dark Patterns & Zero Sludge**: Behavioral design may only reduce friction, clarify value, and support user-endorsed goals. Obscured costs, confirmshaming, asymmetric exit friction, fabricated scarcity/urgency, and biased consent are prohibited. Validate every intervention against [`../trust-privacy-lgpd-engineering/SKILL.md`](../trust-privacy-lgpd-engineering/SKILL.md).
2. **Quantitative Empirical Rigor**: Ground visual saliency in sub-250ms pop-out mechanics, working memory in Cowan's $4 \pm 1$ chunk limit, loss aversion in the $2.0\text{–}2.5\times$ asymmetry, and CRO experiments in deterministic power analysis via [`../web-performance-analytics-ab/SKILL.md`](../web-performance-analytics-ab/SKILL.md) and `ab_sample_size.py`.
3. **System 2 Protection on High-Stakes Actions**: Optimize routine scanning and reversible flows for System 1 fluency, but intentionally engage System 2 deliberation (positive friction, consequence preview, neutral framing) before permanent deletion, payments, permission grants, or LGPD consent.
4. **Intrinsic Motivation Preservation**: Never attach controlling extrinsic rewards (punitive streaks, variable-ratio compulsion loops, arbitrary points) to intrinsically meaningful activities; controlling rewards trigger the Overjustification Effect and degrade retention.
5. **Accessibility & Sensory Safety**: Never encode pre-attentive states by hue alone (pair with luminance, shape, enclosure, or text for WCAG 2.2 AA). Gate every motion cue behind `prefers-reduced-motion: reduce` and stay below the WCAG 2.2 Three Flashes limit.
6. **Mandatory Leaf-Reference Reading**: Read the required Tier 3 `references/*.md` files before specifying any behavioral pattern, bias intervention, cognitive load budget, or CRO audit.

---

## 3. Step-by-Step Behavioral Architecture & CRO Workflow

1. **Behavioral Intake & Stakes Lock**: Define the user's Job-to-be-Done (JTBD), the observable Time-to-Value (TTV) milestone, and baseline funnel telemetry. Classify every screen action as *Low-Stakes / Reversible* (System 1) or *High-Stakes / Irreversible* (Protected System 2).
2. **Pre-Attentive & Saliency Audit**: Load `references/neuromarketing-preattentive.md`. Isolate the single primary CTA or critical alert on $\ge 1$ orthogonal pre-attentive channel ($O(1)$ pop-out, $< 250\text{ ms}$), eliminate conjunctive search traps, and cap viewport feature congestion.
3. **Motivational & Bias Architecture**: Load `references/consumer-psychology-sdt.md` and `references/cognitive-biases-compendium.md`. Audit Autonomy, Competence, and Relatedness support, map the OIT regulatory stage, and apply only domain-appropriate cognitive biases with documented ethical red lines.
4. **Choice Architecture, Cognitive Load & Friction Audit**: Load `references/behavioral-economics-nudge.md`, `references/cognitive-load-decision-fatigue.md`, and `references/friction-engineering-cro-ttv.md`. Apply NUDGES, enforce Cowan's $\le 4$ chunk budget, eliminate Extraneous Load, separate Negative vs. Positive friction, and compress steps to TTV.
5. **Mandatory Nudge vs. Sludge Gate**: Score every intervention against the 5-point Nudge vs. Sludge Litmus Test (Section 5) and `assets/behavioral-audit-rubric.md`. Cross-verify consent parity and anti-dark-pattern compliance in [`../trust-privacy-lgpd-engineering/SKILL.md`](../trust-privacy-lgpd-engineering/SKILL.md).
6. **Experimentation & Engineering Handoff**: Pair behavioral changes with falsifiable hypotheses, guardrail metrics, and powered A/B test plans via [`../web-performance-analytics-ab/SKILL.md`](../web-performance-analytics-ab/SKILL.md), then ship copy-paste-ready UI/CSS/state specs.

---

## 4. Tier 3 Deep Reference & Asset Routing Matrix

| Resource Path | Activation Scope | Core Frameworks & Deliverables |
| :--- | :--- | :--- |
| [`references/neuromarketing-preattentive.md`](references/neuromarketing-preattentive.md) | Visual hierarchy, CTA pop-out, alerts, DataViz, System 1/2 gating | Treisman FIT, Wolfe GS6, Ware visual queries, 20 pre-attentive attributes, $O(1)$ vs. $O(n)$ search, oculomotor zones, CSS/ARIA/motion patterns |
| [`references/consumer-psychology-sdt.md`](references/consumer-psychology-sdt.md) | Onboarding motivation, gamification, habit & retention design | Deci & Ryan SDT (BPNT, OIT, CET, GCT), 3 Universal Needs, 6-level OIT continuum, Overjustification Effect, onboarding state machine |
| [`references/cognitive-biases-compendium.md`](references/cognitive-biases-compendium.md) | Pricing, social proof, comparison grids, framing, defaults, ethics | Complete 28-bias compendium with citations, mechanisms, ethical UI specs, deceptive red lines, cross-bias governance matrix |
| [`references/behavioral-economics-nudge.md`](references/behavioral-economics-nudge.md) | Choice architecture, smart defaults, opt-in/out rules, prompts | Thaler & Sunstein NUDGES (6 pillars), UK BIT EAST, BJ Fogg $B = MAP$, Sunstein 5-point Nudge vs. Sludge litmus test |
| [`references/cognitive-load-decision-fatigue.md`](references/cognitive-load-decision-fatigue.md) | Complex forms, multi-step flows, dashboards, navigation density | Sweller CLT (Intrinsic, Extraneous, Germane), Miller $7 \pm 2$ & Cowan $4 \pm 1$, decision fatigue, progressive disclosure caps |
| [`references/friction-engineering-cro-ttv.md`](references/friction-engineering-cro-ttv.md) | Funnel drop-off diagnosis, signup/checkout compression, TTV | Negative vs. Positive friction taxonomy, micro-friction scoring, TTV acceleration patterns, CRO diagnostic formulas |
| [`assets/behavioral-audit-rubric.md`](assets/behavioral-audit-rubric.md) | Scoring an existing flow across behavioral & ethical criteria | Pass/fail rubric covering pre-attentive clarity, SDT support, bias ethics, cognitive load, and Nudge vs. Sludge gates |
| [`assets/friction-ttv-audit-sheet.md`](assets/friction-ttv-audit-sheet.md) | Funnel step-by-step friction inventory & TTV compression plan | Worksheet cataloging step effort, friction class, drop-off impact, TTV delta, and engineering remediation |

---

## 5. Core Decision Gates & Quantitative Thresholds

### 5-Point Nudge vs. Sludge Litmus Test (Hard Release Gate)
Every behavioral intervention MUST pass all five checks:
1. **Transparency**: Purpose, pricing, and mechanics are immediately legible without fine-print traps.
2. **Symmetry of Effort (Click-Parity)**: Rejecting, opting out, downgrading, or cancelling takes no more clicks or visual hunting than accepting.
3. **User-Welfare Alignment**: The nudged choice objectively advances the user's stated goal rather than inducing regret.
4. **Reversibility**: Defaults and selections can be changed or undone cleanly without punitive lock-in or data loss.
5. **Informed Consent**: Non-essential data collection, recurring billing, and marketing use unbundled opt-in controls compliant with [`../trust-privacy-lgpd-engineering/SKILL.md`](../trust-privacy-lgpd-engineering/SKILL.md).

### Baseline Quantitative Budgets
- **Pre-Attentive Pop-Out**: Max 1 primary pop-out anchor per viewport fold; detection slope $< 5\text{ ms/item}$.
- **Working Memory Chunks**: $\le 4$ ungrouped items or semantic groups per card, menu cluster, or form section (Cowan, 2001).
- **Choice Cardinality**: $\le 5$ unassisted options per decision screen; require attribute filtering when options $> 5$.
- **Progressive Disclosure**: Max 2–3 disclosure levels; keep the 80% core user tasks visible at level 0.

---

## 6. Cross-Skill Handoff & Definition of Done

Coordinate handoffs with sibling skills before shipping:
- **Anti-Dark-Pattern & LGPD Parity**: [`../trust-privacy-lgpd-engineering/SKILL.md`](../trust-privacy-lgpd-engineering/SKILL.md)
- **A/B Power & Core Web Vitals**: [`../web-performance-analytics-ab/SKILL.md`](../web-performance-analytics-ab/SKILL.md) (`python skills/web-performance-analytics-ab/scripts/ab_sample_size.py`)
- **Visual Contrast & Tokens**: [`../visual-foundations-semiotics/SKILL.md`](../visual-foundations-semiotics/SKILL.md) (`check_color_contrast.py`)
- **Microcopy & Framing**: [`../content-ux-writing-copy/SKILL.md`](../content-ux-writing-copy/SKILL.md)

**Definition of Done**: Deliver (1) a behavioral spec mapping JTBD, System 1/2 boundaries, SDT needs, and cited mechanisms; (2) completed audit sheets when auditing existing flows; (3) implementation-ready HTML/CSS/ARIA/state-machine specs; (4) explicit 5-point Nudge vs. Sludge sign-off; and (5) primary + guardrail metrics with powered experiment parameters.
