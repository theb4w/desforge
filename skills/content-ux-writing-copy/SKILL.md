---
name: content-ux-writing-copy
description: Layer 1 specialist for Brand Voice & Tone, Direct-Response Copywriting, Baymard-grounded UX Writing & Microcopy, and Visual Storytelling (Show, Don't Tell). Engineers measurable voice-and-tone systems (NN/g 4 dimensions, 9 emotional product states, Flesch-Kincaid readability, ICU MessageFormat i18n), ethical conversion copy (Schwartz awareness/sophistication stages, PAS, AIDA, FAB, BAB, 4Ps, PASTOR, Paivio Dual Coding concreteness), high-clarity UI microcopy (form labels, non-placeholder rules, 3-part actionable errors, explicit verb+object CTAs, Baymard checkout reassurance, empty states, destructive confirmations), and verifiable product-evidence visual narratives. Invoke when defining brand voice guidelines, writing landing page or onboarding copy, auditing form labels and error states, designing checkout microcopy, localizing UI strings, or replacing vague marketing claims with interactive product proof.
license: MIT
metadata:
  layer: "Layer 1: Identity & Principles"
  disciplines: "Brand Voice & Tone, Direct-Response Copywriting & Visual Storytelling, UX Writing & Microcopy (Baymard)"
  version: "1.0.0"
---

# Content, UX Writing & Direct-Response Copy (`content-ux-writing-copy`)

## 1. Role & Scope

`content-ux-writing-copy` owns the verbal and product-evidence layer of a digital interface (Layer 1: Identity & Principles). Words are interface components: every headline, `<label>`, helper hint, validation error, empty state, button verb, checkout reassurance line, and annotated product screenshot directly governs cognitive load, task completion, accessibility, and ethical conversion.

This skill translates brand positioning and user jobs (JTBD) into verifiable, production-ready copy specifications, HTML/ARIA microcopy bindings, localization-safe message catalogs, and visual-evidence storyboards across four disciplines:

1. **Brand Voice & Tone Engineering**: Constant brand voice calibration, NN/g four-dimension sliders, nine-state emotional tone adaptation, plain-language readability formulas, and internationalization (i18n) string engineering.
2. **Direct-Response & Conversion Copywriting**: Awareness- and sophistication-matched messaging (Schwartz), six canonical persuasion frameworks (PAS, AIDA, FAB, BAB, 4Ps, PASTOR), concrete dual-coded language (Paivio), headline architecture, and click-trigger CTA systems.
3. **UX Writing & Microcopy (Baymard-Grounded)**: Form labeling, helper text, three-part actionable errors, explicit verb-plus-object controls, checkout trust microcopy, empty states, and destructive confirmation dialogs bound to semantic HTML and WAI-ARIA.
4. **Visual Storytelling & Product Evidence**: Replacing unverified adjectives with observable artifacts—live interactive sandboxes, annotated UI callouts, honest before/after deltas, and accessible, CLS-safe media specifications.

---

## 2. Non-Negotiable Constraints

Every copy specification, content audit, or UI string table produced under this skill MUST enforce these hard rules:

1. **Placeholders Never Replace Labels**: Every form input MUST have a persistent, visible, top-aligned `<label for="...">`. Placeholders are forbidden as the sole field identifier or format instruction because they fail short-term memory, WCAG contrast, error review, autofill, and assistive-technology contracts.
2. **Zero Confirmshaming & Zero Dark-Pattern Copy**: Decline options, cancellation flows, and consent controls MUST use neutral, respectful language (e.g., "Keep free plan", "Reject non-essential cookies")—never guilt-tripping ("No thanks, I prefer losing money"), trick double-negatives, fake scarcity, or fabricated countdowns.
3. **Quantitative Specificity Over Hollow Adjectives**: Replace vague modifiers ("blazing fast", "enterprise-grade", "seamless", "thousands of users") with verifiable figures, concrete mechanisms, or observable artifacts ("42.3 ms p95 query latency", "SOC 2 Type II audited", "14,200 engineering teams").
4. **Three-Part Actionable Errors With Zero User-Blaming**: Every validation or system error MUST state (a) what happened, (b) why it failed, and (c) the exact corrective action—without blaming the user ("You entered an invalid...") and without leaking raw HTTP status codes or stack traces.
5. **Explicit `[Verb] + [Object]` Controls**: Buttons and links MUST name the exact outcome ("Delete 3 invoices", "Save shipping address", "Export CSV")—never ambiguous generics ("OK", "Submit", "Yes", "Click here", "Learn more").
6. **Accessible & Localization-Safe String Engineering**: Helper and error strings MUST bind programmatically via `aria-describedby` and `aria-invalid="true"`. UI strings MUST avoid string concatenation, use ICU MessageFormat for plurals/variables, and budget +30–40% horizontal expansion for European locales.
7. **Show, Don't Tell Visual Integrity**: Product claims MUST pair with crisp high-DPI product evidence, interactive previews, or methodology-backed benchmarks—capped at `<= 3` callouts per viewport frame, with honest zero-baseline chart axes, descriptive `alt` text, and `prefers-reduced-motion` static fallbacks.
8. **Anti-Copy-Slop Verification Gate**: Every copy deck, microcopy matrix, and style guide MUST reject LLM copy clichés documented in `../creative-direction-anti-slop/references/ai-slop-taxonomy-and-kill-list.md` (hollow hype verbs such as "elevate", "unleash", "supercharge", "revolutionize", "delve", "unlock the power of", synthetic "Not just X — it's Y" tropes, and emoji-bullet padding) and pass deterministic verification via `../creative-direction-anti-slop/scripts/audit_design_slop.py` with exit code `0`.

---

## 3. Step-by-Step Workflow

Execute every content, UX writing, or conversion copy task through six deterministic phases:

### Step 1: Lock Audience, Awareness & Product Context
Capture the upstream inputs before writing a single word:
- **Upstream Brand & Creative Direction Inputs**: Target segment, Unique Value Proposition (UVP), primary Jobs-to-be-Done (JTBD), and competitive alternatives from `../brand-strategy-positioning/SKILL.md`, plus the locked Creative Thesis, verbal posture, and lexical Category Ban List from `../creative-direction-anti-slop/SKILL.md` when available.
- **Market Awareness & Sophistication**: Classify the reader's Eugene Schwartz awareness stage (Unaware through Most Aware) and market sophistication level (1 through 5).
- **Surface & Emotional State**: Identify whether the target surface is acquisition (landing page, pricing), activation (onboarding, empty state), transactional (forms, checkout, billing), or high-stakes (error recovery, destructive confirmation, privacy consent).
- **Locale & Reading Level Targets**: Set target Flesch-Kincaid Grade Level (Grade 6–8 for consumer UI; Grade 8–10 for developer/technical UI) and target localization languages.

### Step 2: Load Mandatory Tier 3 References
Read only the reference manuals required for the active surface using the Reference Routing Matrix in Section 4. Never rely on ad-hoc intuition for Baymard form rules, NN/g tone calibration, Schwartz frameworks, or i18n rules.

### Step 3: Calibrate Voice, Tone & Lexical Guardrails
- Define or verify the 4 NN/g tone sliders (1–5 scale) and the "We are X, never Y" voice attributes chart.
- Map each target screen or component to its exact row in the 9-State Emotional Tone Matrix so celebratory, neutral, transactional, and error states shift tone intentionally without breaking brand voice.

### Step 4: Author Structured Copy & Microcopy With Engineering Bindings
- **Acquisition / Landing Surfaces**: Select the awareness-matched framework (PAS, AIDA, FAB, BAB, 4Ps, or PASTOR), draft concrete dual-coded headlines/subheadlines, pair every primary CTA with click-trigger reassurance microcopy, and pair every major claim with a visual-evidence block.
- **Product UI & Forms**: Author the complete Microcopy Matrix—explicit `<label>`, persistent `aria-describedby` helper hints, three-part inline errors + summary anchor copy, empty states, loading messages, tooltips, and destructive dialog copy—with exact HTML/ARIA attributes and ICU MessageFormat keys.

### Step 5: Audit Readability, Concreteness, Anti-Copy-Slop, Ethics & Localization
Run every drafted string through a five-point verification checklist:
1. **Readability & Front-Loading**: Verify Flesch-Kincaid Grade Level, active voice, parallel grammar, and front-loaded keywords within the first 2 words (~11 characters).
2. **Concreteness Audit**: Flag and replace every abstract corporate buzzword with a concrete mechanism, metric, or visual proof artifact.
3. **Deterministic Anti-Copy-Slop Gate**: Cross-check all copy against `../creative-direction-anti-slop/references/ai-slop-taxonomy-and-kill-list.md` and run `python -B skills/creative-direction-anti-slop/scripts/audit_design_slop.py <copy-deck-path>`—eliminating every flagged LLM buzzword or cliché structure until exit code `0` is achieved.
4. **Anti-Dark-Pattern & Baymard Audit**: Verify zero confirmshaming, zero placeholder-only inputs, zero user-blaming errors, and full Baymard checkout clarity.
5. **i18n Stress Check**: Confirm zero concatenated fragments, valid ICU MessageFormat syntax, and layout tolerance for +35% string expansion.

### Step 6: Package Engineering Handoff Artifacts
Deliver structured, copy-paste-ready specifications using the templates in `assets/`: Content Style Guide, UI Microcopy Matrix (with ARIA/i18n bindings), and Section-by-Section Landing Page Copy Deck with Visual Evidence Specs.

---

## 4. Reference & Asset Routing Matrix

Load the exact Tier 3 file matching the active sub-task:

| Task / Design Problem | Tier 3 File Path | Core Contents & Methods |
| :--- | :--- | :--- |
| Defining brand voice, tone shifts across UI states, readability, or i18n rules | `references/brand-voice-and-tone.md` | Voice vs. Tone, NN/g 4 Tone Dimensions (1–5 sliders), Voice Attributes ("We are X, never Y"), 9-State Emotional Tone Matrix, Flesch-Kincaid formula, front-loading, ICU MessageFormat & +30–40% expansion rules |
| Writing landing pages, hero headlines, value propositions, CTAs, or objection handling | `references/direct-response-copywriting.md` | Schwartz 5 Awareness & 5 Sophistication Stages, Hopkins/Ogilvy/Wiebe VoC, PAS/AIDA/FAB/BAB/4Ps/PASTOR with full SaaS examples, Paivio Dual Coding Concreteness Effect, quantitative specificity, CTA click-triggers |
| Authoring form labels, placeholders, helper text, errors, buttons, checkout, empty states, or destructive dialogs | `references/ux-writing-microcopy-baymard.md` | Baymard form & checkout benchmarks, Podmajersky & Yifrah frameworks, 6 placeholder failure modes, 3-part actionable error formula, `[Verb]+[Object]` CTAs, HTML/ARIA/React microcopy code patterns |
| Designing hero visuals, interactive sandboxes, annotated UI callouts, or before/after proof blocks | `references/visual-storytelling-product-evidence.md` | Show Don't Tell engineering, 4-stage visual narrative arc, zero-signup interactive demos, <= 3 callout cap, honest zero-baseline deltas, responsive media (`srcset`/AVIF/WebP), `alt`/`<figcaption>`, `prefers-reduced-motion` |
| Delivering a reusable team Voice, Tone, Grammar & i18n Style Guide | `assets/content-style-guide-template.md` | Complete production template with NN/g sliders, voice attributes, 9-state matrix, grammar mechanics, glossary, and ICU i18n rules |
| Delivering a developer-ready UI Microcopy & ARIA specification | `assets/microcopy-matrix-template.md` | Structured string catalog covering labels, helpers, inline errors, empty states, loading states, destructive dialogs, and checkout fields with i18n keys and ARIA bindings |
| Delivering a conversion-ready landing page copy & visual-evidence blueprint | `assets/landing-page-copy-deck.md` | Section-by-section copy deck with UVP, PAS/AIDA blocks, concrete proof slots, CTA click-triggers, objection FAQ, and visual-evidence art-direction specs |
| Eliminating LLM buzzwords, synthetic cadence tropes, and AI copy clichés | `../creative-direction-anti-slop/references/ai-slop-taxonomy-and-kill-list.md` & `../creative-direction-anti-slop/scripts/audit_design_slop.py` | Complete AI copy-slop kill list, replacement patterns, and deterministic CLI scanner verifying zero flagged buzzwords across copy decks |

---

## 5. Engineering Deliverables Catalog

Every invocation of `content-ux-writing-copy` produces one or more of these verifiable artifacts:

1. **Brand Voice & Tone Specification** (`assets/content-style-guide-template.md`): Calibrated NN/g four-dimension profile, "We are X, never Y" table, 9-state emotional tone matrix, readability grade targets, punctuation/capitalization rules, and ICU MessageFormat i18n contract.
2. **UI Microcopy & ARIA Matrix** (`assets/microcopy-matrix-template.md`): Component-keyed string specification mapping `i18n_key`, `<label>`, `aria-describedby` helper text, 3-part inline error strings, empty/loading states, destructive confirmation copy, and exact HTML/ARIA bindings.
3. **Conversion Landing Page Copy Deck** (`assets/landing-page-copy-deck.md`): Awareness-stage brief, headline/subheadline variants, framework-structured body blocks (PAS/AIDA/FAB/BAB/4Ps/PASTOR), concrete proof citations, value-oriented CTAs with click-trigger microcopy, ethical objection handling, and annotated visual-evidence slots.
4. **Copy & Microcopy Audit Report**: Defect-by-defect audit table citing exact violated rules (Baymard form rule, WCAG contrast/label binding, Paivio concreteness, confirmshaming, or i18n concatenation) paired with drop-in before/after rewrites and HTML/ARIA patches.

---

## 6. Definition of Done

Do not declare a `content-ux-writing-copy` deliverable complete until every gate passes:

- [ ] **Voice & Tone Calibrated**: NN/g 4 dimensions are scored (1–5) and every target screen matches its corresponding row in the 9-State Emotional Tone Matrix.
- [ ] **Readability & Scannability Verified**: Copy meets the target Flesch-Kincaid Grade Level (6–8 consumer; 8–10 technical), uses active voice, and front-loads primary keywords in headings and controls.
- [ ] **Zero Placeholders as Labels**: Every form input specifies an explicit `<label for="...">` and persistent `aria-describedby` helper text where format guidance is needed.
- [ ] **Actionable, Blameless Errors**: Every error message follows `[What happened] + [Why] + [Exact fix]`, binds via `aria-invalid="true"` + `aria-describedby`, and exposes zero raw system codes.
- [ ] **Explicit Controls & Ethical Choices**: Every CTA uses `[Specific Verb] + [Specific Object]`, and all dismissal/decline/consent choices are neutral and free of confirmshaming or dark patterns.
- [ ] **Concrete & Verifiable Claims**: Zero unsubstantiated superlatives or corporate fluff remain; every performance, scale, or security claim pairs with quantitative specificity or a verifiable visual-evidence artifact.
- [ ] **Anti-Copy-Slop Gate Cleared**: Copy decks and microcopy catalogs pass `python -B skills/creative-direction-anti-slop/scripts/audit_design_slop.py` with exit code `0` and zero banned LLM buzzwords from `../creative-direction-anti-slop/references/ai-slop-taxonomy-and-kill-list.md`.
- [ ] **Visual Evidence Accessible & CLS-Safe**: Every visual proof block specifies `<= 3` callouts per frame, descriptive `alt` text (or `alt=""` for decorative assets), `aspect-ratio` dimensions, and a `prefers-reduced-motion` fallback.
- [ ] **Localization-Ready**: All UI strings use parameterized ICU MessageFormat keys without concatenation and accommodate +30–40% horizontal text expansion.
