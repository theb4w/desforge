# Playbook: Full Multi-Disciplinary UI/UX Audit

> **Scope:** Conduct an exhaustive, evidence-based audit of an existing digital product, web application, or landing page across all 25 design, creative-originality & anti-AI-slop, behavioral, accessibility, performance, analytics, and legal-trust disciplines, culminating in a P0–P3 prioritized remediation roadmap with concrete patches.
>
> **Orchestrator:** [`../SKILL.md`](../SKILL.md)

## When to Use This Playbook

Invoke this playbook when:
- Evaluating an existing web app, SaaS workflow, e-commerce checkout, or marketing landing page for conversion leaks, usability defects, accessibility compliance gaps, or visual inconsistency.
- Diagnosing generic AI design slop, copy clichés, or category-clone visual mimicry eroding brand differentiation.
- Establishing an objective pre-redesign quality baseline before committing engineering capacity.
- Auditing a product for WCAG 2.2 AA readiness, LGPD privacy-by-design compliance, and dark-pattern elimination.

## Audit Scope & Required Evidence Inputs

Before starting Phase 1, gather:
- **Target Surfaces:** Live URLs, staging build, Figma files, or repository paths covering the primary user journeys (landing, onboarding, core task flow, checkout/billing, account/settings).
- **Target Context:** Primary user personas, core Jobs-to-be-Done (JTBD), primary conversion/activation metrics, and target devices/viewports (mobile 360–390px and desktop 1280–1440px).
- **Available Telemetry (if any):** Core Web Vitals field data (CrUX / RUM), funnel drop-off rates, support tickets, or existing `axe-core`/Lighthouse exports.

## Phase-Gate Overview

| Phase | Audit Domain | Primary Skills Loaded | Deterministic Checks |
| :--- | :--- | :--- | :--- |
| **1** | Strategic Positioning & Messaging | `brand-strategy-positioning`, `content-ux-writing-copy` | UVP 5-second clarity & JTBD map |
| **2** | Behavioral Science, Cognitive Load & Friction | `behavioral-psychology-cro` | Friction taxonomy & ethical bias check |
| **3** | Visual Foundations, Semiotics & Anti-AI-Slop Originality | `visual-foundations-semiotics`, `creative-direction-anti-slop`, `brand-assets-visual-systems` | `check_color_contrast.py`, `audit_design_slop.py`, modular scale ratio |
| **4** | Interaction, Classical HCI & Mobile Ergonomics | `interaction-ergonomics-ux-laws` | Nielsen 10 + Shneiderman 8 + Bastien & Scapin 8 |
| **5** | Information Architecture, Forms & 7 Screen States | `information-architecture-patterns` | Form validation + 7-state coverage matrix |
| **6** | Integral Accessibility (WCAG 2.2 AA & APG) | `accessibility-wcag-audit` | Full POUR matrix + keyboard-only traversal |
| **7** | Web Performance, Analytics & Experimentation | `web-performance-analytics-ab` | LCP/INP/CLS + `ab_sample_size.py` |
| **8** | Trust, LGPD & Anti-Dark-Pattern Compliance | `trust-privacy-lgpd-engineering` | LGPD rights + Dark-pattern zero-tolerance audit |
| **9** | Prioritized Remediation Roadmap (P0–P3) | `design-system-orchestrator` | Severity-scored backlog + concrete patches |

---

## Phase 1: Strategic & Messaging Audit

**Skills & References:**
- [`../../brand-strategy-positioning/SKILL.md`](../../brand-strategy-positioning/SKILL.md)
  - [`../../brand-strategy-positioning/references/brand-architecture-and-principles.md`](../../brand-strategy-positioning/references/brand-architecture-and-principles.md)
  - [`../../brand-strategy-positioning/references/positioning-uvp-cxl.md`](../../brand-strategy-positioning/references/positioning-uvp-cxl.md)
  - [`../../brand-strategy-positioning/references/jobs-to-be-done-jtbd.md`](../../brand-strategy-positioning/references/jobs-to-be-done-jtbd.md)
- [`../../content-ux-writing-copy/SKILL.md`](../../content-ux-writing-copy/SKILL.md)
  - [`../../content-ux-writing-copy/references/brand-voice-and-tone.md`](../../content-ux-writing-copy/references/brand-voice-and-tone.md)
  - [`../../content-ux-writing-copy/references/direct-response-copywriting.md`](../../content-ux-writing-copy/references/direct-response-copywriting.md)
  - [`../../content-ux-writing-copy/references/ux-writing-microcopy-baymard.md`](../../content-ux-writing-copy/references/ux-writing-microcopy-baymard.md)
  - [`../../content-ux-writing-copy/references/visual-storytelling-product-evidence.md`](../../content-ux-writing-copy/references/visual-storytelling-product-evidence.md)

### Audit Criteria
1. **Brand Architecture & Principle Alignment:** Verify whether the product's visual and verbal presentation consistently reflects its brand promise, archetype, and design principles across every surface.
2. **CXL Value Proposition (UVP) 5-Second Test:** Inspect the above-the-fold hero. Can a first-time visitor answer within 5 seconds: *What is it? Who is it for? What measurable outcome does it deliver? Why is it different?* Flag vague slogans and jargon-heavy headlines.
3. **JTBD Alignment:** Map primary screens and navigation labels against functional, emotional, and social Jobs-to-be-Done. Identify features organized around internal org charts rather than user outcomes.
4. **Voice, Tone & Baymard Microcopy Audit:**
   - Check voice consistency and contextual tone shifts (e.g., celebratory on onboarding completion, calm and helpful on billing errors).
   - Inspect CTA labels (specific value-oriented verbs vs. generic `"Submit"` / `"Click here"`), form microcopy, and product evidence ("show, don't tell" real UI artifacts vs. generic stock photography).

---

## Phase 2: Behavioral Science, Cognitive Load & Friction Audit

**Skills & References:**
- [`../../behavioral-psychology-cro/SKILL.md`](../../behavioral-psychology-cro/SKILL.md)
  - [`../../behavioral-psychology-cro/references/neuromarketing-preattentive.md`](../../behavioral-psychology-cro/references/neuromarketing-preattentive.md)
  - [`../../behavioral-psychology-cro/references/consumer-psychology-sdt.md`](../../behavioral-psychology-cro/references/consumer-psychology-sdt.md)
  - [`../../behavioral-psychology-cro/references/cognitive-biases-compendium.md`](../../behavioral-psychology-cro/references/cognitive-biases-compendium.md)
  - [`../../behavioral-psychology-cro/references/behavioral-economics-nudge.md`](../../behavioral-psychology-cro/references/behavioral-economics-nudge.md)
  - [`../../behavioral-psychology-cro/references/cognitive-load-decision-fatigue.md`](../../behavioral-psychology-cro/references/cognitive-load-decision-fatigue.md)
  - [`../../behavioral-psychology-cro/references/friction-engineering-cro-ttv.md`](../../behavioral-psychology-cro/references/friction-engineering-cro-ttv.md)

### Audit Criteria
1. **Pre-Attentive Visual Hierarchy:** Inspect whether color, size, luminance contrast, and spatial isolation direct attention to the single primary action per viewport without competing focal points.
2. **Self-Determination Theory (SDT) Check:**
   - *Autonomy:* Do users feel in control of choices, pacing, and data sharing?
   - *Competence:* Does the UI provide progressive mastery, clear feedback, and error recovery?
   - *Relatedness:* Does social proof and human-centered copy build authentic connection?
3. **Cognitive Load & Decision Fatigue:**
   - Separate **intrinsic load** (inherent task complexity) from **extraneous load** (clutter, inconsistent controls, dense walls of text).
   - Check chunking (3–5 items per group), progressive disclosure of advanced settings, and choice overload in pricing tables or multi-option pickers.
4. **Friction Engineering & Time-to-Value (TTV) Taxonomy:**
   Classify every obstacle in onboarding and conversion flows across the 5 friction dimensions: *Cognitive*, *Emotional*, *Physical/Interaction*, *Temporal*, and *Technical*. Identify premature registration walls or unnecessary fields delaying the user's first "aha" moment.
5. **Ethical Bias & Nudge vs. Sludge Check:**
   Verify that framing, defaults, anchoring, and social proof serve the user's stated goal (ethical nudge) and flag any manipulative friction or deceptive urgency (sludge) for P0 escalation in Phase 8.

---

## Phase 3: Visual Foundations, Semiotics & Anti-AI-Slop Originality Audit

**Skills & References:**
- [`../../visual-foundations-semiotics/SKILL.md`](../../visual-foundations-semiotics/SKILL.md)
  - [`../../visual-foundations-semiotics/references/visual-language-fundamentals.md`](../../visual-foundations-semiotics/references/visual-language-fundamentals.md)
  - [`../../visual-foundations-semiotics/references/visual-semiotics-gestalt.md`](../../visual-foundations-semiotics/references/visual-semiotics-gestalt.md)
  - [`../../visual-foundations-semiotics/references/editorial-typography-modular-scale.md`](../../visual-foundations-semiotics/references/editorial-typography-modular-scale.md)
  - [`../../visual-foundations-semiotics/references/color-theory-functional-contrast.md`](../../visual-foundations-semiotics/references/color-theory-functional-contrast.md)
  - [`../../visual-foundations-semiotics/references/grids-proportion-negative-space.md`](../../visual-foundations-semiotics/references/grids-proportion-negative-space.md)
  - [`../../visual-foundations-semiotics/references/elevation-borders-opacity-depth.md`](../../visual-foundations-semiotics/references/elevation-borders-opacity-depth.md)
- [`../../creative-direction-anti-slop/SKILL.md`](../../creative-direction-anti-slop/SKILL.md)
  - [`../../creative-direction-anti-slop/references/ai-slop-taxonomy-and-kill-list.md`](../../creative-direction-anti-slop/references/ai-slop-taxonomy-and-kill-list.md)
  - [`../../creative-direction-anti-slop/references/brand-immersion-and-cultural-study.md`](../../creative-direction-anti-slop/references/brand-immersion-and-cultural-study.md)
- [`../../brand-assets-visual-systems/SKILL.md`](../../brand-assets-visual-systems/SKILL.md)
  - [`../../brand-assets-visual-systems/references/iconography-and-svg-engineering.md`](../../brand-assets-visual-systems/references/iconography-and-svg-engineering.md)

**Verification Scripts:**
- `../../visual-foundations-semiotics/scripts/check_color_contrast.py`
- `../../creative-direction-anti-slop/scripts/audit_design_slop.py`

### Audit Criteria
1. **Gestalt & Visual Semiotics Audit:**
   Inspect for broken proximity (labels closer to the wrong input than their own), ambiguous common region, inconsistent similarity (clickable links styled identically to static text), and unclear figure-ground separation.
2. **Editorial Typography & Modular Scale:**
   - Measure type hierarchy: verify consistent modular scale ratio, body size ($\ge 16\text{px}$ default on web), optimal measure (`45–75ch` for body copy), line-height (`1.45–1.6` body, `1.1–1.25` display), and tabular numerals (`font-variant-numeric: tabular-nums`) in data tables and pricing.
   - Flag orphan font sizes (more than 2–3 unmapped one-off sizes) and excessive typeface proliferation.
3. **Color System & Deterministic Contrast Audit:**
   - Run `python -B skills/visual-foundations-semiotics/scripts/check_color_contrast.py` across all audited text/surface, button, badge, input-border, and focus-ring color pairs in both Light and Dark modes.
   - Verify semantic color discipline (success/warning/danger/info never colliding with primary brand CTA) and confirm color is never the sole indicator of state (WCAG 1.4.1).
4. **Grid, Negative Space & Eye-Tracking Rhythm:**
   Check 4px/8px baseline rhythm, column alignment across breakpoints, breathing room around focal actions, and scanning flow (F-pattern for dense lists/dashboards, Z-pattern for hero/marketing sections).
5. **Elevation, Borders & Icon Consistency:**
   Audit shadow consistency (single light-source model), concentric border radii, and SVG iconography (uniform stroke weight, optical grid alignment, crisp pixel rendering).
6. **AI Design Slop, Copy Cliché & Brand Originality Audit:**
   - Run `python -B skills/creative-direction-anti-slop/scripts/audit_design_slop.py <audited-paths>` across tokens, CSS stylesheets, component templates, and copy decks.
   - Evaluate every surface against the AI Slop Kill List: unmotivated Inter/Space Grotesk + indigo/violet gradient stacks, gratuitous dark-mode neon or mesh glows, decorative glassmorphism impairing contrast, cookie-cutter 3-column icon-card or bento grids unrelated to content architecture, emoji-bullet lists, and synthetic LLM buzzwords ("elevate", "unleash", "supercharge", "delve", "seamless", "game-changer").
   - Benchmark visual differentiation against 5 direct category competitors: flag derivative clone templates and unmotivated generic defaults as P1/P2 findings, routing systemic brand-homogenization remediations through [`brand-research-to-creative-direction.md`](brand-research-to-creative-direction.md).

---

## Phase 4: Interaction, Classical HCI & Mobile Ergonomics Audit

**Skills & References:**
- [`../../interaction-ergonomics-ux-laws/SKILL.md`](../../interaction-ergonomics-ux-laws/SKILL.md)
  - [`../../interaction-ergonomics-ux-laws/references/laws-of-ux-complete.md`](../../interaction-ergonomics-ux-laws/references/laws-of-ux-complete.md)
  - [`../../interaction-ergonomics-ux-laws/references/classical-hci-heuristics.md`](../../interaction-ergonomics-ux-laws/references/classical-hci-heuristics.md)
  - [`../../interaction-ergonomics-ux-laws/references/ixd-microinteractions-motion.md`](../../interaction-ergonomics-ux-laws/references/ixd-microinteractions-motion.md)
  - [`../../interaction-ergonomics-ux-laws/references/digital-ergonomics-mobile-first.md`](../../interaction-ergonomics-ux-laws/references/digital-ergonomics-mobile-first.md)

### Audit Criteria
1. **Laws of UX & Norman's Action Cycle:**
   - Evaluate Fitts's Law (target size & distance), Hick's Law (choice count), Jakob's Law (adherence to familiar platform conventions), Doherty Threshold (`< 400ms` perceived response), and Tesler's Law (conservation of complexity).
   - Check Norman's **Gulf of Execution** (clear signifiers, affordances, constraints, and natural mapping) and **Gulf of Evaluation** (immediate, unambiguous system feedback).
2. **Classical HCI Multi-Framework Heuristic Evaluation:**
   Score the product systematically across three established heuristic sets:
   - **Nielsen's 10 Usability Heuristics:** Visibility of system status, match with real world, user control & freedom (undo/redo/cancel), consistency & standards, error prevention, recognition rather than recall, flexibility & efficiency, aesthetic & minimalist design, error recovery, help & documentation.
   - **Shneiderman's 8 Golden Rules:** Strive for consistency, cater to universal usability, offer informative feedback, design dialogs to yield closure, prevent errors, permit easy reversal of actions, support internal locus of control, reduce short-term memory load.
   - **Bastien & Scapin's 8 Ergonomic Criteria:** Guidance (prompting, grouping, immediate feedback, legibility), Workload (brevity, information density), Explicit Control, Adaptability, Error Management, Consistency, Significance of Codes, Compatibility.
3. **Mobile-First Ergonomics (Hoober Thumb-Zone & Target Sizes):**
   - Verify primary navigation and frequent actions sit within natural thumb reach on mobile viewports (`360–430px`), with destructive actions separated from frequent triggers.
   - Measure interactive targets: flag any target `< 24x24px` (WCAG 2.5.8 failure) or mobile touch target `< 44x44px` with `< 8px` inter-target spacing.
   - Check hover-dependent interactions on touch devices (no critical information trapped behind `:hover`-only tooltips).
4. **Motion & Vestibular Safety:**
   Verify animations use GPU-composited properties, stay within ergonomic duration bounds (`100–300ms`), and honor `@media (prefers-reduced-motion: reduce)`.

---

## Phase 5: Information Architecture, Forms & Screen States Audit

**Skills & References:**
- [`../../information-architecture-patterns/SKILL.md`](../../information-architecture-patterns/SKILL.md)
  - [`../../information-architecture-patterns/references/information-architecture-mental-models.md`](../../information-architecture-patterns/references/information-architecture-mental-models.md)
  - [`../../information-architecture-patterns/references/navigation-and-layout-patterns.md`](../../information-architecture-patterns/references/navigation-and-layout-patterns.md)
  - [`../../information-architecture-patterns/references/forms-and-validation-patterns.md`](../../information-architecture-patterns/references/forms-and-validation-patterns.md)
  - [`../../information-architecture-patterns/references/screen-states-and-core-flows.md`](../../information-architecture-patterns/references/screen-states-and-core-flows.md)

### Audit Criteria
1. **Mental Models & Navigation Architecture:**
   - Verify navigation depth (avoid burying high-frequency tasks $> 3$ levels deep), clear current-location indicators (`aria-current="page"`, breadcrumbs), persistent search/filtering where catalog size demands it, and responsive navigation parity between desktop and mobile.
2. **Forms, Validation & Autofill Audit:**
   - Single-column layout for linear forms; visible persistent labels above inputs (never placeholder-only labels).
   - Proper HTML `type`, `inputmode`, and `autocomplete` attributes (`email`, `tel`, `numeric`, `current-password`, `one-time-code`, `cc-number`) for mobile keyboards and password managers.
   - **Reward Early, Punish Late Validation:** Validate on blur or submit (not prematurely on the first keystroke), clear errors immediately as the user corrects them, and provide an accessible error summary with anchor links for multi-field form failures.
   - Explicit marking of optional vs. required fields without visual noise.
3. **7-Screen-State Completeness Matrix:**
   Audit every core view against all 7 canonical screen states and log missing or broken implementations:
   1. **Ideal:** Populated with realistic, varied data lengths (including long strings and edge-case counts).
   2. **Empty (First-Run & Zero-Search-Results):** Explains value and offers a single clear primary action or filter-reset CTA.
   3. **Loading:** Structural skeletons matching final geometry (zero CLS) or determinate progress indicators for long tasks.
   4. **Partial:** Graceful handling when only a subset of fields, widgets, or permissions is populated.
   5. **Error (Inline, Section & Full-Page):** Clear diagnostic copy, preserved user input (zero data loss), and actionable retry/support path.
   6. **Offline / Degraded Network:** Explicit connectivity banner, queued/preserved drafts, and safe retry without silent failure.
   7. **Permission-Denied / Plan-Gated:** Transparent explanation of why access is restricted and a non-deceptive path to request access or upgrade.

---

## Phase 6: Integral Accessibility Audit (WCAG 2.2 AA & WAI-ARIA APG)

**Skills & References:**
- [`../../accessibility-wcag-audit/SKILL.md`](../../accessibility-wcag-audit/SKILL.md)
  - [`../../accessibility-wcag-audit/references/wcag-2-2-complete-aa.md`](../../accessibility-wcag-audit/references/wcag-2-2-complete-aa.md)
  - [`../../accessibility-wcag-audit/references/wai-aria-and-keyboard-patterns.md`](../../accessibility-wcag-audit/references/wai-aria-and-keyboard-patterns.md)

### Audit Criteria
1. **Full WCAG 2.2 Level A & AA POUR Matrix:**
   - **Perceivable:** Text alternatives (`alt`, decorative `alt=""`), captions/transcripts for media, semantic landmarks (`<header>`, `<nav>`, `<main>`, `<footer>`) and strict heading hierarchy (`h1`–`h6` without skipped levels), contrast ($\ge 4.5:1$ text / $\ge 3:1$ UI), text resize (`200%`), reflow (`320px` CSS width without 2D scroll), text spacing override resilience.
   - **Operable:** Full keyboard operability, zero keyboard traps, skip-to-main-content link, visible focus indicator (WCAG 2.4.11 Focus Not Obscured & 2.4.7 Focus Visible), dragging alternatives (WCAG 2.5.7), target size $\ge 24\times24\text{px}$ (WCAG 2.5.8), pause/stop/hide for moving content.
   - **Understandable:** Valid `lang` attribute, predictable focus/input behavior (no unexpected context changes), error identification and suggestions, redundant entry elimination (WCAG 3.3.7), accessible authentication without cognitive function tests or paste blocking (WCAG 3.3.8).
   - **Robust:** Valid ARIA roles/states/properties, unique IDs, status messages announced via live regions without stealing focus (WCAG 4.1.3).
2. **Keyboard-Only End-to-End Traversal:**
   Disconnect the pointer and execute every primary user journey using only `Tab`, `Shift+Tab`, `Enter`, `Space`, `Escape`, and `Arrow` keys. Log every unreachable control, broken modal focus trap, or lost focus restoration.
3. **WAI-ARIA APG & Screen Reader Verification:**
   Verify custom widgets (`combobox`, `tabs`, `accordion`, `dialog`, `menu`, `toast`, `table`) against WAI-ARIA APG contracts and test spoken output in at least one desktop or mobile screen reader (NVDA, VoiceOver, or TalkBack).

---

## Phase 7: Web Performance, Cookieless Analytics & Experimentation Readiness Audit

**Skills & References:**
- [`../../web-performance-analytics-ab/SKILL.md`](../../web-performance-analytics-ab/SKILL.md)
  - [`../../web-performance-analytics-ab/references/core-web-vitals-and-ui-perf.md`](../../web-performance-analytics-ab/references/core-web-vitals-and-ui-perf.md)
  - [`../../web-performance-analytics-ab/references/privacy-first-behavioral-analytics.md`](../../web-performance-analytics-ab/references/privacy-first-behavioral-analytics.md)
  - [`../../web-performance-analytics-ab/references/ab-experimentation-cxl-unbounce.md`](../../web-performance-analytics-ab/references/ab-experimentation-cxl-unbounce.md)

**Verification Script:**
- `../../web-performance-analytics-ab/scripts/ab_sample_size.py`

### Audit Criteria
1. **Core Web Vitals & UI Rendering Performance:**
   Benchmark against Google's "Good" thresholds at the 75th percentile (mobile and desktop):
   - **LCP (Largest Contentful Paint) $\le 2.5\text{s}$:** Check hero image `fetchpriority="high"`, preloaded critical fonts (`font-display: swap` or `optional`), AVIF/WebP formats, and render-blocking CSS/JS.
   - **INP (Interaction to Next Paint) $\le 200\text{ms}$:** Identify main-thread long tasks (`> 50ms`), heavy synchronous hydration, unthrottled scroll/resize listeners, and non-virtualized large lists.
   - **CLS (Cumulative Layout Shift) $\le 0.1$:** Flag images/embeds missing explicit `width`/`height` or `aspect-ratio`, late-injected banners pushing content down, and webfont fallback metric mismatches.
2. **Privacy-First Behavioral Analytics Audit:**
   - Identify blind spots in the product funnel (missing activation, error, or drop-off events).
   - Verify telemetry minimizes PII, supports cookieless/first-party event collection where appropriate, and respects user consent state before firing non-essential trackers.
3. **Experimentation Readiness & Hypothesis Backlog:**
   - Translate top conversion and UX findings into falsifiable A/B test hypotheses (`Because we observed [evidence], changing [element] for [segment] will improve [primary metric] without degrading [guardrail metric]`).
   - Prioritize hypotheses using **PXL** or **ICE** scoring.
   - Run `python ../../web-performance-analytics-ab/scripts/ab_sample_size.py` for each top hypothesis (specifying baseline conversion rate, minimum detectable effect, $\alpha = 0.05$, power $1-\beta = 0.80$) to determine required sample size and realistic test duration—flagging underpowered tests that should be shipped as direct UX fixes instead of A/B experiments.

---

## Phase 8: Trust, LGPD & Anti-Dark-Pattern Compliance Audit

**Skills & References:**
- [`../../trust-privacy-lgpd-engineering/SKILL.md`](../../trust-privacy-lgpd-engineering/SKILL.md)
  - [`../../trust-privacy-lgpd-engineering/references/trust-and-perceived-security.md`](../../trust-privacy-lgpd-engineering/references/trust-and-perceived-security.md)
  - [`../../trust-privacy-lgpd-engineering/references/lgpd-privacy-by-design-ui.md`](../../trust-privacy-lgpd-engineering/references/lgpd-privacy-by-design-ui.md)
  - [`../../trust-privacy-lgpd-engineering/references/anti-dark-patterns-taxonomy.md`](../../trust-privacy-lgpd-engineering/references/anti-dark-patterns-taxonomy.md)

### Audit Criteria
1. **Stanford Web Credibility & Perceived Security:**
   - Verify transparent pricing (total cost upfront, no surprise checkout fees), authentic verifiable social proof, clear company identity/contact details, and calm security reassurance at high-stakes moments (payments, authentication, data deletion).
2. **LGPD Privacy-by-Design UI Audit (Brazilian General Data Protection Law — Law No. 13,709/2018):**
   - **Consent Mechanics:** Consent must be free, informed, unambiguous, and granular (Art. 7 & Art. 8). Zero pre-checked non-essential checkboxes; symmetric visual prominence for "Accept" and "Reject" cookie/tracking controls.
   - **Data Minimization & Purpose Transparency:** Just-in-time explanations for sensitive fields; never collect data unnecessary for the stated purpose.
   - **Data-Subject Rights (Art. 18):** Verify accessible self-service or clearly routed UI flows for data access, correction, portability, consent revocation, and account/data deletion.
3. **Zero-Tolerance Anti-Dark-Pattern Sweep:**
   Inspect all flows against the full dark-pattern taxonomy and flag **every** instance as **P0 Critical**:
   - *Roach Motel* (easy signup, obstructed cancellation).
   - *Confirmshaming* (guilt-tripping opt-out copy).
   - *Sneak into Basket* / *Hidden Costs* / *Drip Pricing*.
   - *Forced Continuity* (silent auto-renewal without clear advance notice and 1-click cancellation).
   - *Fake Urgency / Fake Scarcity / Fabricated Social Proof*.
   - *Misdirection / Visual Interference* (asymmetric button styling pushing privacy-invasive defaults).
   - *Trick Questions* (double-negative consent toggles) and *Nagging* (repeatedly blocking dismissed prompts).

---

## Phase 9: Prioritized Remediation Roadmap & Verification Re-Run

### Severity Scoring Rubric (P0–P3)

Assign every audit finding a unique ID (`AUD-001`), discipline tag, evidence reference (URL/component/screenshot/code line), and severity tier:

| Severity | Definition | SLA / Action |
| :--- | :--- | :--- |
| **P0 — Critical** | Legal/LGPD violation, active dark pattern, WCAG 2.2 Level A/AA blocker preventing task completion, severe data-loss bug, or broken primary conversion flow. | Immediate remediation; blocks release. |
| **P1 — High** | Major usability/heuristic failure, WCAG AA contrast/focus/reflow violation, Core Web Vitals "Poor" metric, missing error/empty screen state, systemic AI-slop template mimicry degrading brand trust, or severe UVP/friction leak. | Next sprint priority. |
| **P2 — Medium** | Visual hierarchy or Gestalt inconsistency, isolated AI visual/copy slop clichés, typography scale drift, suboptimal mobile touch ergonomics (`24–43px`), or secondary microcopy friction. | Planned backlog / design system alignment. |
| **P3 — Low** | Polish improvements, micro-interaction refinement, non-blocking token cleanup, or exploratory A/B test candidates. | Opportunistic / quarterly craft pass. |

### Concrete Remediation Output Format

For each P0 and P1 finding, deliver an actionable patch specification—never vague commentary:
1. **Finding Summary & Evidence:** Exact surface, selector/component, and violated standard (e.g., `WCAG 2.2 1.4.3`, `Nielsen #5`, `LGPD Art. 8`, `AI Slop Kill List`, `CLS = 0.24`).
2. **Concrete Patch:** Exact W3C DTCG token change, CSS/React diff, ARIA attribute fix, or rewritten microcopy (Before vs. After).
3. **Verification Method:** Exact automated command (`check_color_contrast.py`, `audit_design_slop.py`, `axe-core`, Lighthouse trace, `ab_sample_size.py`) or manual test script to confirm closure.

### Final Audit Sign-Off Checklist
- [ ] All 9 phases evaluated across desktop and mobile viewports with evidence attached.
- [ ] Deterministic contrast check (`check_color_contrast.py`) executed on all primary surfaces and states.
- [ ] Deterministic anti-AI-slop & brand originality scan (`audit_design_slop.py`) executed across tokens, CSS, templates, and copy decks.
- [ ] All 7 screen states audited for every core workflow.
- [ ] Full WCAG 2.2 AA POUR matrix and keyboard-only traversal completed.
- [ ] Core Web Vitals (LCP/INP/CLS) diagnosed and top A/B hypotheses power-checked with `ab_sample_size.py`.
- [ ] LGPD privacy-by-design and zero-tolerance dark-pattern sweep completed.
- [ ] P0–P3 roadmap delivered with concrete code/token/copy patches and post-fix verification criteria.
