# Playbook: High-Converting Landing Page & CRO Architecture

**Playbook ID**: `landing-page-cro-architecture`  
**Orchestrator Entry**: `../SKILL.md`  
**Objective**: Architect, write, design, engineer, and experimentally validate a high-converting, ethical, WCAG 2.2 AA accessible, Core-Web-Vitals-fast landing page grounded in CXL conversion methodology, behavioral science, and LGPD privacy-by-design.

---

## Phase 0: Conversion Intake & Hypothesis Charter

Lock the conversion parameters in `docs/cro/landing-page-charter.md` before designing or writing copy:

- **Primary Conversion Goal (Macro)**: Exact action (e.g., trial signup, demo booking, checkout initiation, lead magnet download) and current baseline conversion rate (or category benchmark if greenfield).
- **Secondary Conversion Goal (Micro)**: Lower-commitment path for high-anxiety visitors (e.g., interactive product tour, pricing calculator, documentation preview).
- **Traffic Acquisition Context**: Traffic temperature (cold paid search, warm retargeting, referral, organic), exact ad/referrer headline for message-match continuity, and mobile-vs-desktop traffic split.
- **Experimentation Parameters**: Monthly eligible unique visitors, Minimum Detectable Effect (MDE), statistical significance (`alpha = 0.05`), and statistical power (`1 - beta = 0.80`).
- **Hard Guardrails**: Zero dark patterns, WCAG 2.2 AA compliance, `LCP <= 2.5s`, `INP <= 200ms`, `CLS <= 0.1`, and LGPD-compliant consent.

**Exit Criteria**: Approved `docs/cro/landing-page-charter.md` with explicit macro/micro goals and traffic message-match inputs.

---

## Phase 1: Positioning, CXL UVP & JTBD Switch Forces

- **Specialist Skill**: `../../brand-strategy-positioning/SKILL.md`
- **Mandatory References to Read First**:
  - `../../brand-strategy-positioning/references/positioning-uvp-cxl.md`
  - `../../brand-strategy-positioning/references/jobs-to-be-done-jtbd.md`
  - `../../brand-strategy-positioning/references/brand-architecture-and-principles.md`
- **Artifacts Produced**:
  - `docs/cro/uvp-and-jtbd-brief.md`:
    - **CXL Value Proposition Triad**: Specific target audience, concrete outcome delivered, and verifiable differentiator vs. status quo / alternatives.
    - **5-Second Clarity Test Criteria**: What a first-time visitor must be able to answer within 5 seconds above the fold (What is it? Who is it for? What do I get? What do I do next?).
    - **JTBD Four-Forces Map**: Push of current pain, Pull of new solution, Anxiety of switching (mapped directly to objection-handling sections), and Habit of present behavior.
- **Verification Gate**: Audit the UVP draft against CXL clarity rules—reject vague superlatives ("best-in-class", "next-generation", "revolutionary") in favor of measurable, concrete outcomes.
- **Exit Criteria**: Falsifiable UVP and complete JTBD objection map ready to drive creative direction, behavioral architecture, and copywriting.

---

## Phase 1.5 (Mandatory Anti-Slop & Reference Direction Gate): Brand Immersion, Cross-Domain Reference Deconstruction & Original Creative Territory

Copywriting (Phase 3) and Visual Hierarchy (Phase 4) are strictly blocked until this gate passes. Never default a landing page to generic LLM SaaS tropes (centered hero + indigo/violet mesh glow + decorative glassmorphism + 3-column icon cards + unmotivated bento grids + synthetic AI buzzwords).

- **Specialist Skill**: `../../creative-direction-anti-slop/SKILL.md`
- **Mandatory References to Read First**:
  - `../../creative-direction-anti-slop/references/brand-immersion-and-cultural-study.md`
  - `../../creative-direction-anti-slop/references/reference-research-and-deconstruction.md`
  - `../../creative-direction-anti-slop/references/concept-derivation-and-originality.md`
  - `../../creative-direction-anti-slop/references/ai-slop-taxonomy-and-kill-list.md`
- **Canonical Templates**:
  - `../../creative-direction-anti-slop/assets/brand-immersion-dossier.md`
  - `../../creative-direction-anti-slop/assets/reference-deconstruction-board.md`
  - `../../creative-direction-anti-slop/assets/creative-direction-territories.md`
- **Artifacts Produced**:
  - `docs/creative-direction/brand-immersion-dossier.md`: Brand cultural study, category landing-page visual saturation audit across 5–8 competitors, explicit **Category Ban List** (banning saturated competitor tropes and AI Slop Kill List patterns), and core generative creative tension.
  - `docs/creative-direction/reference-deconstruction-board.md`: 6–10 high-craft references (`>= 50%` non-SaaS from editorial print, architecture, industrial design, signage, cinema, or packaging) deconstructed across all 6 structural axes with explicit Extract vs. Discard rules.
  - `docs/creative-direction/creative-direction-territories.md`: 3 orthogonal landing-page Creative Territories diverging on `>= 4` structural axes, critique matrix, locked Creative Thesis with "Never Do" guardrails, anti-copy-slop lexical ban list, and Concept-to-Token Lineage constraining Phase 3 and Phase 4.
- **Deterministic Verification Gate**:
  ```bash
  python -B skills/creative-direction-anti-slop/scripts/audit_design_slop.py --check-lineage docs/creative-direction/
  ```
- **Exit Criteria**: `audit_design_slop.py --check-lineage docs/creative-direction/` exits `0`; landing-page structure, palette, typography, visual evidence, and verbal register are bound to a researched Creative Thesis free of Category Ban List and AI Slop Kill List clichés.

---

## Phase 2: Behavioral Science, Pre-Attentive Saliency & Friction Engineering

- **Specialist Skill**: `../../behavioral-psychology-cro/SKILL.md`
- **Mandatory References to Read First**:
  - `../../behavioral-psychology-cro/references/neuromarketing-preattentive.md`
  - `../../behavioral-psychology-cro/references/consumer-psychology-sdt.md`
  - `../../behavioral-psychology-cro/references/cognitive-biases-compendium.md`
  - `../../behavioral-psychology-cro/references/behavioral-economics-nudge.md`
  - `../../behavioral-psychology-cro/references/cognitive-load-decision-fatigue.md`
  - `../../behavioral-psychology-cro/references/friction-engineering-cro-ttv.md`
- **Artifacts Produced**:
  - `docs/cro/behavioral-architecture.md`:
    - **Pre-Attentive Saliency Plan**: Single dominant focal point above the fold (headline + primary CTA + product evidence), directional cues (gaze/layout flow pointing toward CTA, never competing with it), and visual isolation of primary actions.
    - **Self-Determination Theory (SDT) Alignment**: Autonomy (clear opt-in, transparent pricing, no forced gates), Competence (interactive clarity and fast Time-to-Value), and Relatedness (authentic, role-matched customer proof).
    - **Cognitive Load & Choice Architecture**: Hick's Law constraint (maximum 3 pricing tiers with a transparent recommended default, single primary CTA per viewport), progressive disclosure for technical specs, and friction audit classifying every user step as *eliminable friction* vs. *productive trust-building friction*.
    - **Ethical Nudge Register**: Every behavioral lever used (authentic social proof, anchoring with real comparison, loss-aversion framing grounded in real cost of inaction, Zeigarnik progress indicators) documented with its ethical boundary proving it is a nudge, never sludge.
- **Verification Gate**: Cross-check every behavioral lever against `../../trust-privacy-lgpd-engineering/references/anti-dark-patterns-taxonomy.md` to confirm zero manipulative scarcity, fake countdowns, or deceptive anchoring.
- **Exit Criteria**: Section-by-section behavioral blueprint mapping each viewport to a specific cognitive goal and friction-reduction tactic.

---

## Phase 3: Direct-Response Copywriting, Microcopy & Visual Storytelling

- **Specialist Skill**: `../../content-ux-writing-copy/SKILL.md`
- **Mandatory References to Read First**:
  - `../../content-ux-writing-copy/references/brand-voice-and-tone.md`
  - `../../content-ux-writing-copy/references/direct-response-copywriting.md`
  - `../../content-ux-writing-copy/references/ux-writing-microcopy-baymard.md`
  - `../../content-ux-writing-copy/references/visual-storytelling-product-evidence.md`
- **Artifacts Produced**:
  - `docs/cro/copy-deck.md`: Complete, production-ready copy for every section following a coherent persuasion arc (PAS or AIDA):
    1. **Hero Section**: Message-matched H1 (<= 12 words), clarifying subheadline (1–2 sentences), value-oriented primary CTA verb (e.g., "Start free 14-day audit" rather than "Submit"), and anxiety-reducing click-trigger microcopy ("No credit card required · Cancel in 1 click").
    2. **Proof Bar**: Verifiable customer logos, specific metric callouts with methodology/timeframe, and third-party ratings.
    3. **Problem / Agitation / Solution Blocks**: Concrete JTBD pain statements paired with exact product workflows.
    4. **Visual Storytelling ("Show, Don't Tell")**: Annotated UI screenshots, interactive mini-demos, or before/after workflow diagrams proving capability instead of generic stock photography.
    5. **Objection-Handling & FAQ**: Direct answers to top JTBD anxieties (security, migration effort, pricing transparency, cancellation).
    6. **Final CTA Band**: Restated outcome + primary action + micro-commitment fallback.
  - `docs/cro/microcopy-and-errors.md`: Baymard-aligned form labels, privacy reassurance copy adjacent to email/phone inputs, and actionable inline validation messages.
- **Verification Gate**: Verify reading-level clarity (scannable subheadings, `<= 3` lines per paragraph, active voice), message match against traffic source, zero unsubstantiated claims, and zero AI copy-slop buzzwords from `../../creative-direction-anti-slop/references/ai-slop-taxonomy-and-kill-list.md` via:
  ```bash
  python -B skills/creative-direction-anti-slop/scripts/audit_design_slop.py docs/cro/
  ```
- **Exit Criteria**: Finalized copy deck and visual-evidence storyboard with zero dummy copy and zero AI copy-slop findings.

---

## Phase 4: Visual Hierarchy, Modular Typography, Color Contrast & Tokens

### 4A. Visual Foundations & Hierarchy
- **Specialist Skill**: `../../visual-foundations-semiotics/SKILL.md`
- **Mandatory References to Read First**:
  - `../../visual-foundations-semiotics/references/visual-language-fundamentals.md`
  - `../../visual-foundations-semiotics/references/visual-semiotics-gestalt.md`
  - `../../visual-foundations-semiotics/references/editorial-typography-modular-scale.md`
  - `../../visual-foundations-semiotics/references/color-theory-functional-contrast.md`
  - `../../visual-foundations-semiotics/references/grids-proportion-negative-space.md`
  - `../../visual-foundations-semiotics/references/elevation-borders-opacity-depth.md`

### 4B. Tokenized Styling & Brand Media
- **Specialist Skills**: `../../design-tokens-architecture/SKILL.md`, `../../brand-assets-visual-systems/SKILL.md`
- **Mandatory References to Read First**:
  - `../../design-tokens-architecture/references/w3c-dtcg-specification.md`
  - `../../design-tokens-architecture/references/three-tier-token-taxonomy.md`
  - `../../brand-assets-visual-systems/references/iconography-and-svg-engineering.md`
  - `../../brand-assets-visual-systems/references/photography-direction-and-art.md`

- **Upstream Creative Lineage Requirement**: Every OKLCH hue, neutral undertone, font pairing, modular ratio, section grid, surface depth, and imagery choice MUST trace directly to the locked Creative Thesis and Concept-to-Token Lineage in `docs/creative-direction/creative-direction-territories.md`.
- **Artifacts Produced**:
  - `tokens/landing.tokens.json` & `src/styles/tokens.css`: W3C DTCG semantic tokens defining surface hierarchy, high-salience CTA accent color (reserved exclusively for primary conversion actions), fluid `clamp()` typography scale, and section rhythm spacing.
  - `docs/cro/visual-hierarchy-spec.md`: F-pattern / Z-pattern scanning grid mapping, Gestalt proximity/figure-ground grouping per section, and responsive image art-direction specs (`AVIF`/`WebP`, explicit `width`/`height` attributes to guarantee zero CLS).
- **Deterministic Verification Gate**:
  1. Generate fluid typography ramp:
     ```bash
     python -B skills/visual-foundations-semiotics/scripts/generate_type_scale.py --base 16 --ratio 1.25 --format all
     ```
  2. Validate W3C DTCG token structure:
     ```bash
     python -B skills/design-tokens-architecture/scripts/validate_dtcg_tokens.py tokens/landing.tokens.json
     ```
  3. Verify WCAG 2.2 AA contrast for every text, CTA button, badge, and link pairing:
     ```bash
     python -B skills/visual-foundations-semiotics/scripts/check_color_contrast.py --palette tokens/landing-contrast-pairs.json
     ```
  4. Audit tokens, styles, and copy against the AI Design & Copy Slop Kill List:
     ```bash
     python -B skills/creative-direction-anti-slop/scripts/audit_design_slop.py tokens/ src/ docs/cro/
     ```
- **Exit Criteria**: All 4 scripts exit `0`; primary CTA accent achieves `>= 4.5:1` text contrast (or `>= 3:1` large bold text), stands visually isolated from decorative elements, and contains zero AI visual or layout slop patterns.

---

## Phase 5: Interaction Ergonomics, Responsive Layout & Low-Friction Forms

### 5A. Interaction Ergonomics & UX Laws
- **Specialist Skill**: `../../interaction-ergonomics-ux-laws/SKILL.md`
- **Mandatory References to Read First**:
  - `../../interaction-ergonomics-ux-laws/references/laws-of-ux-complete.md`
  - `../../interaction-ergonomics-ux-laws/references/ixd-microinteractions-motion.md`
  - `../../interaction-ergonomics-ux-laws/references/digital-ergonomics-mobile-first.md`

### 5B. Layout Patterns, Forms & Component Engineering
- **Specialist Skills**: `../../information-architecture-patterns/SKILL.md`, `../../ui-components-engineering/SKILL.md`
- **Mandatory References to Read First**:
  - `../../information-architecture-patterns/references/navigation-and-layout-patterns.md`
  - `../../information-architecture-patterns/references/forms-and-validation-patterns.md`
  - `../../information-architecture-patterns/references/screen-states-and-core-flows.md`
  - `../../ui-components-engineering/references/states-variants-and-api-design.md`

- **Artifacts Produced**:
  - `src/pages/LandingPage.tsx` (or semantic HTML/CSS/TS equivalent):
    - Streamlined header navigation (minimal escape hatches; sticky mobile CTA within natural thumb zone with >= 48px touch height).
    - Single-column conversion form with minimum viable fields (eliminate non-essential inputs), explicit `<label>` elements, proper `inputmode` and `autocomplete` attributes, inline validation on blur/change, and deterministic `loading`, `error`, and `success` states.
    - Subtle, purposeful scroll/interaction microinteractions respecting `@media (prefers-reduced-motion: reduce)`.
- **Verification Gate**: Verify mobile viewport (`375px`–`430px`) ergonomics: zero horizontal overflow, >= 44x44px touch targets with >= 8px spacing, and hero H1 + primary CTA visible above the fold on standard mobile and desktop viewports.
- **Exit Criteria**: Complete, token-driven landing page implementation with full interactive states and low-friction form architecture.

---

## Phase 6: WCAG 2.2 AA Accessibility, Trust Signals & LGPD Compliance Gate

### 6A. Accessibility Audit & Keyboard Verification
- **Specialist Skill**: `../../accessibility-wcag-audit/SKILL.md`
- **Mandatory References to Read First**:
  - `../../accessibility-wcag-audit/references/wcag-2-2-complete-aa.md`
  - `../../accessibility-wcag-audit/references/wai-aria-and-keyboard-patterns.md`

### 6B. Trust, Perceived Security, LGPD & Anti-Dark-Patterns
- **Specialist Skill**: `../../trust-privacy-lgpd-engineering/SKILL.md`
- **Mandatory References to Read First**:
  - `../../trust-privacy-lgpd-engineering/references/trust-and-perceived-security.md`
  - `../../trust-privacy-lgpd-engineering/references/lgpd-privacy-by-design-ui.md`
  - `../../trust-privacy-lgpd-engineering/references/anti-dark-patterns-taxonomy.md`

- **Artifacts Produced**:
  - `docs/cro/accessibility-and-trust-signoff.md`:
    - **WCAG 2.2 AA Checklist**: Valid heading outline (`h1` -> `h2` -> `h3` without skipped levels), landmark regions, skip link, visible `focus-visible` indicator (>= 3:1 contrast, never obscured by sticky header per 2.4.11), accessible accordion/tab/modal keyboard contracts, and `alt` text for every product screenshot.
    - **Trust & Perceived Security Layer**: Authentic security/compliance badges placed contextually near conversion forms, transparent pricing/cancellation terms, real company identity/contact footer, and zero fake urgency.
    - **LGPD Consent Implementation**: Non-blocking, symmetric cookie/consent banner with equal visual prominence for "Accept" and "Reject non-essential", zero pre-checked marketing consent boxes, and direct link to plain-language privacy notice.
- **Verification Gate**: Run automated `axe-core` audit (zero critical/serious violations) and complete manual keyboard-only traversal from page top through form submission.
- **Exit Criteria**: Signed-off WCAG 2.2 AA, LGPD Privacy-by-Design, and Anti-Dark-Pattern compliance report with zero blocking defects.

---

## Phase 7: Core Web Vitals, Privacy-First Analytics & A/B Experimentation Plan

- **Specialist Skill**: `../../web-performance-analytics-ab/SKILL.md`
- **Mandatory References to Read First**:
  - `../../web-performance-analytics-ab/references/core-web-vitals-and-ui-perf.md`
  - `../../web-performance-analytics-ab/references/privacy-first-behavioral-analytics.md`
  - `../../web-performance-analytics-ab/references/ab-experimentation-cxl-unbounce.md`
- **Artifacts Produced**:
  - `docs/cro/cwv-optimization-checklist.md`:
    - **LCP <= 2.5s**: Preload hero image (`fetchpriority="high"`), inline critical above-the-fold CSS, self-host and subset WOFF2 fonts, eliminate render-blocking third-party scripts.
    - **INP <= 200ms**: Defer non-critical JS, avoid long main-thread tasks during form input and accordion toggles.
    - **CLS <= 0.1**: Explicit `width`/`height` or `aspect-ratio` on all media, reserved height for dynamic proof/consent slots, font fallback metrics (`size-adjust`).
  - `docs/cro/analytics-event-spec.json`: Cookieless, PII-free funnel telemetry events (`page_view`, `hero_cta_click`, `pricing_tier_select`, `form_start`, `form_field_error`, `form_submit_success`, `micro_conversion_click`) with scroll-depth and Time-to-Value markers.
  - `docs/cro/ab-experiment-brief.md`: Structured CXL/Unbounce hypothesis ("Because [evidence], changing [element] for [segment] will increase [metric] by [MDE]"), primary + guardrail metrics (conversion rate vs. bounce rate, form error rate, LCP), SRM (Sample Ratio Mismatch) monitoring rule, and strict no-peeking fixed-horizon stopping rule.
- **Deterministic Verification Gate**:
  Compute statistically valid sample size and minimum experiment duration:
  ```bash
  python skills/web-performance-analytics-ab/scripts/ab_sample_size.py \
    --baseline-rate 0.04 \
    --mde 0.15 \
    --alpha 0.05 \
    --power 0.80 \
    --daily-visitors 1500
  ```
  *(Substitute exact charter values from Phase 0; ensure minimum runtime covers at least 2 full weekly business cycles, i.e., >= 14 days.)*
- **Final Handoff Exit Criteria**:
  - Creative direction lineage and final anti-AI-slop scan pass cleanly (`python -B skills/creative-direction-anti-slop/scripts/audit_design_slop.py --check-lineage docs/creative-direction/` and `python -B skills/creative-direction-anti-slop/scripts/audit_design_slop.py tokens/ src/ docs/cro/` both exit `0`).
  - Landing page code passes WCAG 2.2 AA, contrast script, DTCG token validator, and CWV budgets (`LCP <= 2.5s`, `INP <= 200ms`, `CLS <= 0.1`).
  - Zero dark patterns and full LGPD consent symmetry verified.
  - Cookieless analytics schema and statistically powered `ab_sample_size.py` experiment brief delivered in the Engineering Handoff Package.
