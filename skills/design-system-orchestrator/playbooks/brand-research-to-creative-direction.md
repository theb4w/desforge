# Playbook: Brand Research to Original Creative Direction

**Playbook ID**: `brand-research-to-creative-direction`  
**Orchestrator Entry**: [`../SKILL.md`](../SKILL.md)  
**Objective**: Take any brand, product, or marketing experience from raw brief through Brand Strategy, Brand Immersion, Category Visual Saturation Audit, Cross-Domain 6-Axis Reference Deconstruction, 3-Territory Divergent Exploration, Concept-to-Token Decision Lineage, and deterministic Anti-AI-Slop verification—eliminating default LLM visual and verbal priors before any foundational token, layout, or copy deck is authored.

---

## When to Use This Playbook

Invoke this playbook when:
- Launching a new brand, digital product, or category-defining redesign where unexamined SaaS or LLM visual defaults would destroy market differentiation.
- Executing a standalone research-first creative direction sprint prior to entering [`greenfield-brand-and-ds.md`](greenfield-brand-and-ds.md) or [`landing-page-cro-architecture.md`](landing-page-cro-architecture.md).
- Rescuing an existing product or marketing surface diagnosed with derivative template mimicry, visual homogenization, or AI copy slop.

---

## Phase-Gate Overview

| Phase | Focus Area | Primary Skills Loaded | Deterministic Gate / Artifact |
| :--- | :--- | :--- | :--- |
| **0** | Discovery Intake & Anti-Prior Charter | `design-system-orchestrator` | `docs/creative-direction/discovery-charter.md` |
| **1** | Brand Strategy, Architecture & JTBD | `brand-strategy-positioning` | Brand Strategy Canvas, Design Principles (>= 80/100), UVP/JTBD JSON |
| **2** | Brand Immersion, Cultural Decoding & Saturation Audit | `creative-direction-anti-slop` | `docs/creative-direction/brand-immersion-dossier.md` + Category Ban List |
| **3** | Cross-Domain Reference Research & 6-Axis Deconstruction | `creative-direction-anti-slop` | `docs/creative-direction/reference-deconstruction-board.md` (>= 50% non-SaaS) |
| **4** | First-Principles Concept Derivation & 3 Creative Territories | `creative-direction-anti-slop` | `docs/creative-direction/creative-direction-territories.md` (>= 4 divergent axes) |
| **5** | Concept-to-Token Decision Lineage & Preliminary Direction | `creative-direction-anti-slop`, `visual-foundations-semiotics`, `content-ux-writing-copy` | `docs/creative-direction/concept-to-token-lineage.md` + Visual/Verbal Contracts |
| **6** | Deterministic Anti-AI-Slop & Lineage Verification Gate | `creative-direction-anti-slop` | `audit_design_slop.py --check-lineage` exits `0` |

---

## Phase 0: Discovery Intake & Anti-Prior Charter

Lock the creative research boundaries in `docs/creative-direction/discovery-charter.md` before loading downstream specialists:

- **Brand & Product Context**: Domain, category maturity, business model, operational environment of the user, and target product surfaces (web application, marketing site, editorial hub, native mobile, documentation).
- **Audience & Cultural Context**: Buyer and end-user sophistication, geographic and cultural frame of reference, legacy mental models, and trust thresholds.
- **Hard Engineering & Compliance Guardrails**: WCAG 2.2 Level AA floor (`>= 4.5:1` body text, `>= 3.0:1` large text and UI controls, APCA `|Lc| >= 60` body), Core Web Vitals (`LCP <= 2.5s`, `INP <= 200ms`, `CLS <= 0.1`), and LGPD privacy-by-design parity.
- **Anti-Prior Commitment**: Explicit ban on designing from unmotivated LLM training defaults (default Inter-only stacks, generic indigo/violet gradients, gratuitous dark-mode neon glows, glassmorphism overlays, cookie-cutter 3-column icon cards, unmotivated bento grids, and AI buzzword copy).

**Exit Criteria**: Signed `docs/creative-direction/discovery-charter.md` with explicit scope, target surfaces, hard compliance budgets, and Anti-Prior Commitment.

---

## Phase 1: Brand Strategy, Architecture & JTBD

- **Specialist Skill**: [`../../brand-strategy-positioning/SKILL.md`](../../brand-strategy-positioning/SKILL.md)
- **Mandatory References to Read First**:
  - [`../../brand-strategy-positioning/references/brand-architecture-and-principles.md`](../../brand-strategy-positioning/references/brand-architecture-and-principles.md)
  - [`../../brand-strategy-positioning/references/positioning-uvp-cxl.md`](../../brand-strategy-positioning/references/positioning-uvp-cxl.md)
  - [`../../brand-strategy-positioning/references/jobs-to-be-done-jtbd.md`](../../brand-strategy-positioning/references/jobs-to-be-done-jtbd.md)
- **Canonical Templates**:
  - [`../../brand-strategy-positioning/assets/brand-strategy-canvas.md`](../../brand-strategy-positioning/assets/brand-strategy-canvas.md)
  - [`../../brand-strategy-positioning/assets/design-principles-charter.md`](../../brand-strategy-positioning/assets/design-principles-charter.md)
  - [`../../brand-strategy-positioning/assets/uvp-jtbd-matrix.json`](../../brand-strategy-positioning/assets/uvp-jtbd-matrix.json)
- **Execution Steps**:
  1. Lock Brand Relationship Spectrum scope (Branded House, Sub-Brand, Endorsed, House of Brands, or Hybrid), Jennifer Aaker personality weights (1 Primary 60–70% + 1 Secondary 30–40%), and at most 2 compatible Jungian archetypes.
  2. Author 3–5 ranked, falsifiable **"X even over Y"** design principles scoring `>= 80/100` on the Falsifiability Rubric with explicit PR/design-review rejection tests.
  3. Execute April Dunford's 5-component positioning sequence, CXL 4-question UVP specification, Moesta's Four Forces of Progress ($F_{\text{push}}, F_{\text{pull}}, F_{\text{anxiety}}, F_{\text{habit}}$), and Ulwick's ODI Opportunity Scores.
- **Artifacts Produced**:
  - `docs/brand/brand-strategy-canvas.md`
  - `docs/brand/design-principles-charter.md`
  - `docs/brand/uvp-jtbd-matrix.json`
- **Exit Criteria**: Falsifiable principles (`>= 80/100`), validated JSON matrix, and sharp positioning differentiating the brand from both direct competitors and status-quo workflows.

---

## Phase 2: Brand Immersion, Cultural Decoding & Category Visual Saturation Audit

- **Specialist Skill**: [`../../creative-direction-anti-slop/SKILL.md`](../../creative-direction-anti-slop/SKILL.md)
- **Mandatory References to Read First**:
  - [`../../creative-direction-anti-slop/references/brand-immersion-and-cultural-study.md`](../../creative-direction-anti-slop/references/brand-immersion-and-cultural-study.md)
  - [`../../creative-direction-anti-slop/references/ai-slop-taxonomy-and-kill-list.md`](../../creative-direction-anti-slop/references/ai-slop-taxonomy-and-kill-list.md)
- **Canonical Template**:
  - [`../../creative-direction-anti-slop/assets/brand-immersion-dossier.md`](../../creative-direction-anti-slop/assets/brand-immersion-dossier.md)
- **Execution Steps**:
  1. **Domain & Material Archaeology**: Study the physical, historical, craft, and operational artifacts surrounding the user's real-world work—identifying authentic tactile cues, instrumentation metaphors, editorial traditions, and environmental lighting conditions.
  2. **Cultural & Semiotic Code Mapping**: Classify category signals into **Residual** (outdated legacy cues), **Dominant** (overused current tropes), and **Emergent** (authentic forward-looking signals aligned with the brand's positioning).
  3. **Category Visual Saturation Audit (Competitive Cliché Map)**: Inspect 5–8 direct and adjacent competitors across dominant hue clusters, font families, hero layouts, card/grid skeletons, imagery styles, and headline vocabulary. Compile an explicit **Category Ban List** naming every overused visual and verbal pattern forbidden in this project—cross-referenced against the AI Slop Kill List.
  4. **Generative Creative Tension**: Define one sharp conceptual tension the brand must resolve visually and verbally (for example, *Archival Editorial Calm vs. Real-Time Operational Velocity*, or *Swiss Metrological Precision vs. Human Warmth*).
- **Artifact Produced**:
  - `docs/creative-direction/brand-immersion-dossier.md`
- **Exit Criteria**: Complete Brand Immersion Dossier containing cultural code mapping, a 5–8 competitor visual saturation matrix, an explicit Category Ban List, and a falsifiable generative tension statement.

---

## Phase 3: Cross-Domain Reference Research & 6-Axis Structural Deconstruction

- **Specialist Skill**: [`../../creative-direction-anti-slop/SKILL.md`](../../creative-direction-anti-slop/SKILL.md)
- **Mandatory Reference to Read First**:
  - [`../../creative-direction-anti-slop/references/reference-research-and-deconstruction.md`](../../creative-direction-anti-slop/references/reference-research-and-deconstruction.md)
- **Canonical Template**:
  - [`../../creative-direction-anti-slop/assets/reference-deconstruction-board.md`](../../creative-direction-anti-slop/assets/reference-deconstruction-board.md)
- **Execution Steps**:
  1. **Cross-Domain Curation Ratio Gate (`>= 50%` Non-SaaS)**: Curate 6–10 high-craft references where **at least 50% come from outside software and SaaS UI**—sourcing intentionally from architecture, Swiss or editorial print magazines, industrial design, scientific instrumentation, municipal signage and wayfinding, cinema color grading, book design, or physical packaging connected to the brand's domain truth.
  2. **Mandatory 6-Axis Structural Deconstruction**: Analyze every curated reference strictly for transferable structural mechanics—never surface copying:
     - **Axis 1 — Spatial Grid, Rhythm & Negative Space**: Column proportions, asymmetric balance, margin ratios, and macro-to-micro breathing room.
     - **Axis 2 — Typographic Voice & Hierarchy Mechanics**: Classification contrast, scale ratio tension, optical tracking, leading cadence, and numeral styling.
     - **Axis 3 — Chromatic Architecture & Surface Polarity**: Canvas-to-ink temperature, neutral tinting, 60-30-10 restraint, and accent isolation mechanics.
     - **Axis 4 — Form Language, Geometry & Depth Physics**: Corner radius grammar, hairline rules, elevation model, and material tactility.
     - **Axis 5 — Compositional Framing & Focal Choreography**: Entry anchor, figure-ground contrast, directional hierarchy, and content-to-chrome ratio.
     - **Axis 6 — Temporal Cadence & Verbal Framing**: Motion restraint, progressive disclosure pacing, caption/annotation mechanics, and editorial voice posture.
  3. **Extract vs. Discard Contract**: For every reference, record the exact **abstract mechanism extracted** alongside the **surface aesthetic explicitly discarded** to guarantee structural synthesis rather than clone mimicry.
- **Artifact Produced**:
  - `docs/creative-direction/reference-deconstruction-board.md`
- **Exit Criteria**: Reference Deconstruction Board with 6–10 curated sources, `>= 50%` non-SaaS provenance verified, all 6 structural axes deconstructed per source, and explicit Extract vs. Discard rules documented.

---

## Phase 4: First-Principles Concept Derivation & 3 Orthogonal Creative Territories

- **Specialist Skill**: [`../../creative-direction-anti-slop/SKILL.md`](../../creative-direction-anti-slop/SKILL.md)
- **Mandatory References to Read First**:
  - [`../../creative-direction-anti-slop/references/concept-derivation-and-originality.md`](../../creative-direction-anti-slop/references/concept-derivation-and-originality.md)
  - [`../../creative-direction-anti-slop/references/ai-slop-taxonomy-and-kill-list.md`](../../creative-direction-anti-slop/references/ai-slop-taxonomy-and-kill-list.md)
- **Canonical Template**:
  - [`../../creative-direction-anti-slop/assets/creative-direction-territories.md`](../../creative-direction-anti-slop/assets/creative-direction-territories.md)
- **Execution Steps**:
  1. **First-Principles Territory Derivation**: Construct 3 genuinely distinct Creative Territories (**Territory A**, **Territory B**, **Territory C**) derived directly from Phase 1 strategy, Phase 2 cultural tension, and Phase 3 extracted mechanisms.
  2. **Orthogonality Gate (`>= 4` Divergent Axes)**: Prove in a comparison matrix that every pair of territories diverges materially across **at least 4 of 6 structural axes** (typographic system, color polarity & temperature, spatial grid & density, form & elevation physics, visual evidence & art direction, verbal register). Reject cosmetic reskins that reuse one layout with three accent swatches.
  3. **Ruthless Critique & Elimination Rubric**: Score all 3 territories quantitatively across Brand Truth, Category Differentiation, Anti-Slop Originality, JTBD Audience Resonance, WCAG 2.2 AA Contrast Viability, and Multi-Surface Scalability. Document fatal trade-offs and explicitly retire the two non-selected territories.
  4. **Creative Thesis Lock**: Codify the winning territory into a falsifiable **Creative Thesis** containing its governing concept, core visual/verbal signature, explicit Category Ban List enforcement, and concrete "Never Do" anti-drift boundaries.
- **Artifact Produced**:
  - `docs/creative-direction/creative-direction-territories.md`
- **Exit Criteria**: Three truly orthogonal territories (`>= 4` divergent axes verified), transparent critique matrix, and one locked Creative Thesis free of Category Ban List or AI Slop Kill List patterns.

---

## Phase 5: Concept-to-Token Decision Lineage & Preliminary Visual/Verbal Direction

- **Specialist Skills & Mandatory References**:
  - [`../../creative-direction-anti-slop/SKILL.md`](../../creative-direction-anti-slop/SKILL.md)
    - [`../../creative-direction-anti-slop/references/concept-derivation-and-originality.md`](../../creative-direction-anti-slop/references/concept-derivation-and-originality.md)
  - [`../../visual-foundations-semiotics/SKILL.md`](../../visual-foundations-semiotics/SKILL.md)
    - [`../../visual-foundations-semiotics/references/visual-language-fundamentals.md`](../../visual-foundations-semiotics/references/visual-language-fundamentals.md)
    - [`../../visual-foundations-semiotics/references/editorial-typography-modular-scale.md`](../../visual-foundations-semiotics/references/editorial-typography-modular-scale.md)
    - [`../../visual-foundations-semiotics/references/color-theory-functional-contrast.md`](../../visual-foundations-semiotics/references/color-theory-functional-contrast.md)
  - [`../../content-ux-writing-copy/SKILL.md`](../../content-ux-writing-copy/SKILL.md)
    - [`../../content-ux-writing-copy/references/brand-voice-and-tone.md`](../../content-ux-writing-copy/references/brand-voice-and-tone.md)
- **Execution Steps**:
  1. **Concept-to-Token Decision Lineage Matrix**: Author `docs/creative-direction/concept-to-token-lineage.md` tracing every preliminary foundational parameter backward along the chain **`Token / System Parameter -> Concept Rule -> Reference Axis Mechanism -> Brand Tension / JTBD`**:
     - **Chromatic Constraints**: OKLCH hue bands, neutral undertone temperature, chroma ceiling, polarity strategy, and reserved primary CTA isolation hue.
     - **Typographic Constraints**: Display and body Vox-ATypI typeface classes, scale ratio hypothesis, measure (`45–75ch`), numeral treatment, and contrast posture.
     - **Spatial & Form Constraints**: Grid architecture, density posture, negative-space budget, corner-radius geometry, border/hairline rules, and elevation physics.
     - **Media & Verbal Constraints**: Product-evidence art direction, illustration/photography rules, NN/g tone slider targets, and domain-specific lexical bans.
  2. **Downstream Specialist Contracts**: Package explicit non-negotiable input briefs for `../../visual-foundations-semiotics/SKILL.md` (Layer 2 mathematical formalization) and `../../content-ux-writing-copy/SKILL.md` (Layer 1 verbal execution).
- **Artifact Produced**:
  - `docs/creative-direction/concept-to-token-lineage.md`
- **Exit Criteria**: Every preliminary visual and verbal parameter maps explicitly to a verified concept rule and reference mechanism with zero orphaned or unmotivated default choices.

---

## Phase 6: Deterministic Anti-AI-Slop & Lineage Verification Gate

- **Verification Script**: [`../../creative-direction-anti-slop/scripts/audit_design_slop.py`](../../creative-direction-anti-slop/scripts/audit_design_slop.py)
- **Deterministic Commands**:
  1. Verify lineage artifact completeness, non-SaaS reference ratio, 3-territory divergence, and Concept-to-Token traceability:
     ```bash
     python -B skills/creative-direction-anti-slop/scripts/audit_design_slop.py --check-lineage docs/creative-direction/
     ```
  2. Audit all creative direction dossiers, preliminary copy drafts, and CSS or token prototypes against the AI Design & Copy Slop Kill List:
     ```bash
     python -B skills/creative-direction-anti-slop/scripts/audit_design_slop.py docs/creative-direction/
     ```
- **Remediation Loop**: If either command exits non-zero, resolve every missing lineage section, insufficient non-SaaS reference ratio, banned buzzword, or slop pattern and re-run until exit code `0` is confirmed.

---

## Downstream Playbook Handoff

Once Phase 6 passes with exit code `0`, hand off the locked `docs/creative-direction/` package directly into downstream execution:

- **Building a full 8-layer Design System**: Enter [`greenfield-brand-and-ds.md`](greenfield-brand-and-ds.md) at **Phase 2 (Visual Foundations & Semiotics)** with Phase 1 and Phase 1.5 satisfied.
- **Building a conversion-engineered Landing Page**: Enter [`landing-page-cro-architecture.md`](landing-page-cro-architecture.md) at **Phase 2 (Behavioral Science)** with Phase 1 and Phase 1.5 satisfied.

### Final Sign-Off Checklist
- [ ] Brand strategy, falsifiable design principles (`>= 80/100`), CXL UVP, and JTBD forces locked in `docs/brand/`.
- [ ] Brand Immersion Dossier completed with 5–8 competitor visual saturation audit and explicit Category Ban List.
- [ ] Reference Deconstruction Board curated with `>= 50%` non-SaaS sources, all 6 structural axes analyzed, and Extract vs. Discard discipline logged.
- [ ] Three orthogonal Creative Territories (`>= 4` divergent axes) critiqued and one Creative Thesis locked with "Never Do" guardrails.
- [ ] Concept-to-Token Decision Lineage binds every preliminary color, typography, grid, form, media, and verbal constraint to upstream research.
- [ ] `python -B skills/creative-direction-anti-slop/scripts/audit_design_slop.py --check-lineage docs/creative-direction/` exits `0`.
