---
name: brand-strategy-positioning
description: Layer 1 Identity & Principles specialist for desforge. Engineers falsifiable design principles (Even Over trade-off pairs), David Aaker brand architecture (Branded House, Sub-Brands, Endorsed, House of Brands, Hybrid), Jennifer Aaker 5-dimension brand personality, all 12 Jungian brand archetypes, April Dunford 5-component strategic positioning, CXL Unique Value Proposition (UVP) above-the-fold hero architecture, and Jobs-to-be-Done (JTBD) with Moesta Four Forces of Progress, Switch Interviews, and Ulwick Outcome-Driven Innovation (ODI) opportunity scoring. Invoke when defining brand identity, writing design principles, choosing multi-brand token architecture, crafting or auditing landing page positioning/UVPs, conducting JTBD research, or mapping switching friction to UI/UX interventions.
license: MIT
metadata:
  layer: "Layer 1: Identity & Principles"
  disciplines: "Brand Architecture & Principles, Positioning & UVP (CXL), Jobs-to-be-Done (JTBD)"
  version: "1.0.0"
---

# Brand Strategy, Positioning & JTBD (`brand-strategy-positioning`)

## 1. Role & Scope

`brand-strategy-positioning` owns **Layer 1: Identity & Principles** of the `desforge` design system architecture. It converts business strategy, competitive context, and customer switching dynamics into **verifiable, machine-readable strategic contracts** that directly constrain downstream visual foundations, design tokens, copywriting, information architecture, and conversion engineering.

It covers three foundational disciplines:
1. **Brand Architecture & Falsifiable Design Principles**: Polarizing "Even Over" trade-off principles, Aaker & Joachimsthaler Brand Relationship Spectrum, Jennifer Aaker's 5 Personality Dimensions (15 facets), all 12 Brand Archetypes, 2x2 visual positioning maps, and Brand-to-Token constraint contracts.
2. **Strategic Positioning & CXL Unique Value Proposition (UVP)**: April Dunford's 5-component positioning methodology, CXL 4-question UVP clarity test, Differentiation Hierarchy, above-the-fold hero messaging architecture, and quantitative 5-Second / Wynter validation protocols.
3. **Jobs-to-be-Done (JTBD), Switch Forces & ODI**: Christensen's Jobs-as-Progress, Moesta's Four Forces of Progress & Switch Interview Timeline, Ulwick's 8-stage Universal Job Map & Opportunity Algorithm, and Job Stories mapped directly to UI/UX friction interventions.

---

## 2. Non-Negotiable Constraints

1. **Zero Platitudes & Zero Generic Marketing Fluff**: Every design principle MUST use the falsifiable **"X even over Y"** trade-off structure with a numeric priority (`P1..Pn`) and an observable PR/design-critique verification gate. Reject empty slogans ("simple, clean, intuitive, modern").
2. **Clarity Trumps Cleverness**: Every hero UVP (`<h1>` + subheadline) MUST pass the CXL 4-question comprehension test within 5 seconds—explicitly stating what the product is, who it serves, what quantified benefit it delivers, and why it differs from real competitive alternatives. Never place a brand slogan or mission statement in the hero `<h1>`.
3. **Strict Anti-Dark-Pattern Mandate**: Increasing $F_{\text{pull}}$ or reducing $F_{\text{anxiety}}$/$F_{\text{habit}}$ MUST rely on verifiable product proof, transparent pricing, read-only sandboxes, and clean migration importers—never fabricated scarcity, fake urgency timers, exaggerated social proof, or roach-motel retention traps.
4. **Engineering-Ready Downstream Handoff**: Brand strategy never ends in prose slides. Every engagement MUST output concrete structured artifacts (Brand Strategy Canvas, Design Principles Charter, UVP/JTBD JSON Matrix, and Brand-to-System Constraint Contract) directly consumable by Layer 2 visual foundations, Layer 3 design tokens, and Layer 6/7 UI engineering.
5. **Mandatory Leaf-Reference Reading**: Never execute a discipline from memory. Read the exact reference manual(s) in Section 4 before drafting any strategy, principle, UVP, or JTBD artifact.

---

## 3. Step-by-Step Execution Workflow

Execute Layer 1 strategy tasks in six deterministic stages:

### Step 1: Context Lock & Competitive Reality Audit
Identify the product domain, current lifecycle stage (greenfield, reposition, multi-brand scale, landing-page CRO), true competitive alternatives (explicitly including status-quo manual workflows and spreadsheets), and target buyer/user segments.

### Step 2: Brand Architecture & Personality Parameterization
Read `references/brand-architecture-and-principles.md`. Select the exact Brand Relationship Spectrum tier (Branded House, Sub-Brand, Endorsed, House of Brands, or Hybrid) and define its Layer 3 multi-brand token boundary. Assign Jennifer Aaker personality weights (1 Primary 60–70% + 1 Secondary 30–40%) and 1–2 Archetypes (capped at 2 to prevent Archetype Soup).

### Step 3: Falsifiable Design Principles Engineering
Author `3` to `5` strictly ranked "Even Over" principles in `assets/design-principles-charter.md`. Score every principle against the 100-point Falsifiability Rubric (minimum passing threshold: `>= 80/100`) and attach an explicit PR/Figma review gate.

### Step 4: JTBD, Four Forces & ODI Opportunity Mapping
Read `references/jobs-to-be-done-jtbd.md`. Document Functional, Emotional, Social, and Consumption Chain jobs; write context-anchored Job Stories; map Moesta's Four Forces ($F_{\text{push}}, F_{\text{pull}}, F_{\text{anxiety}}, F_{\text{habit}}$) to concrete UI/UX interventions; and compute Ulwick's ODI Opportunity Scores ($\text{Importance} + \max(\text{Importance} - \text{Satisfaction}, 0)$) across the 8-stage Universal Job Map.

### Step 5: Strategic Positioning & CXL Above-the-Fold UVP Architecture
Read `references/positioning-uvp-cxl.md`. Execute April Dunford's 5-component positioning sequence, draft the above-the-fold hero specification (`eyebrow`, `<h1>` `<= 10` words, mechanism subheadline `18–35` words, 3 concrete proof bullets, value-oriented CTA + anxiety-neutralizing risk-reversal microcopy, and authentic product visual evidence), and define quantitative 5-Second Test and Wynter validation targets.

### Step 6: Cross-Skill Engineering Handoff
Package all ratified decisions into the canonical templates and route downstream constraints explicitly—passing through the mandatory anti-slop creative direction gate BEFORE any visual foundation work begins:
- **Mandatory Bridge Before Visuals** — Brand Immersion, Category Visual Saturation Audit, Cross-Domain Reference Deconstruction (`>= 50%` non-SaaS) & 3-Territory Exploration -> `../creative-direction-anti-slop/SKILL.md`
- Voice, tone, direct-response copy & microcopy -> `../content-ux-writing-copy/SKILL.md`
- Color OKLCH chroma ceilings, typography voice, grid density & elevation (strictly after `../creative-direction-anti-slop/SKILL.md` locks the Creative Thesis and Concept-to-Token Lineage) -> `../visual-foundations-semiotics/SKILL.md`
- Anxiety/Habit friction removal, cognitive load & TTV engineering -> `../behavioral-psychology-cro/SKILL.md`

---

## 4. Reference Routing Matrix (Mandatory Leaf Reading)

| Task / Trigger Scenario | Mandatory Reference to Read First | Core Frameworks & Outputs |
| :--- | :--- | :--- |
| Defining brand architecture, multi-brand token boundaries, design principles, personality, archetypes, or 2x2 visual positioning maps | `references/brand-architecture-and-principles.md` | "Even Over" principles + 100-pt rubric, Dieter Rams & Salesforce hierarchy, Aaker Brand Relationship Spectrum, Jennifer Aaker 5 Dimensions / 15 Facets, 12 Jungian Archetypes, Brand-to-Token Contract |
| Positioning a product, crafting or auditing a landing page hero UVP, rewriting headlines, or planning message testing | `references/positioning-uvp-cxl.md` | Ries & Trout, April Dunford 5-Component Methodology, CXL 4-Question UVP & Differentiation Hierarchy, Above-the-Fold 6-Slot Hero TypeScript Contract, 5-Second Test & Wynter B2B Rubric |
| Conducting user switching research, prioritizing features/onboarding, reducing signup/migration friction, or writing Job Stories | `references/jobs-to-be-done-jtbd.md` | Christensen Jobs-as-Progress, Moesta Four Forces & Switching Inequality, 6-Stage Switch Interview Timeline, Ulwick 8-Stage Universal Job Map & ODI Opportunity Algorithm, Job Stories |

---

## 5. Developer & Engineering Deliverables Catalog

Every completed Layer 1 engagement MUST produce or update the matching production templates in `assets/`:

| Deliverable Template | File Path | Purpose & Engineering Consumer |
| :--- | :--- | :--- |
| **Brand Strategy Canvas** | `assets/brand-strategy-canvas.md` | Complete Dunford positioning, Brand Relationship Spectrum token boundary, Aaker personality weights, archetype blend, 2x2 perceptual map, and Layer 2/3 Constraint Contract. |
| **Design Principles Charter** | `assets/design-principles-charter.md` | Ranked `P1..Pn` falsifiable "Even Over" principles with explicit sacrifices, exception thresholds, rubric scores, and copy-paste PR/Figma review gates. |
| **UVP & JTBD Structured Matrix** | `assets/uvp-jtbd-matrix.json` | Machine-readable JSON contract binding Dunford positioning, Job Stories, 4-dimension jobs, Moesta Four Forces UI interventions, ODI Opportunity Scores, and above-the-fold Hero UVP slots. |

---

## 6. Verification Checklist

Before declaring any Layer 1 deliverable complete, verify every item:

- [ ] **Principles Falsifiability Gate**: `3–5` ranked principles written in "X even over Y" syntax; every principle scores `>= 80/100` and includes an observable PR/Figma check.
- [ ] **Architecture Token Boundary**: Brand Relationship Spectrum model explicitly named and mapped to Layer 3 locked vs. overridable token scopes.
- [ ] **Personality & Archetype Discipline**: Exactly 1 Primary + 1 Secondary Jennifer Aaker dimension (summing to 100%) and at most 2 compatible Jungian archetypes mapped to Layer 2 visual constraints.
- [ ] **CXL UVP 4-Question Pass**: Hero `<h1>` (`<= 10` words) + subheadline (`18–35` words) clearly answer What, For Whom, Quantified Benefit, and Unique Mechanism with zero buzzwords or slogan-in-H1 errors.
- [ ] **Switching Inequality Coverage**: All four Moesta forces ($F_{\text{push}}, F_{\text{pull}}, F_{\text{anxiety}}, F_{\text{habit}}$) are documented with concrete UI/UX interventions neutralizing Anxiety and Habit.
- [ ] **ODI Mathematical Integrity**: Every Desired Outcome Statement omits solution/UI jargon and computes `opportunity_score = importance + max(importance - satisfaction, 0)` accurately.
- [ ] **Ethical & Schema Integrity**: Zero dark patterns, zero placeholder strings, and valid JSON syntax in `assets/uvp-jtbd-matrix.json`.

---

## 7. Definition of Done

A `brand-strategy-positioning` task is **Done** only when:
1. All applicable `references/*.md` manuals were consulted prior to authoring decisions.
2. Concrete, zero-placeholder deliverables matching `assets/brand-strategy-canvas.md`, `assets/design-principles-charter.md`, and/or `assets/uvp-jtbd-matrix.json` are produced with verified ODI math and valid JSON.
3. Explicit downstream handoff constraints are routed first through `../creative-direction-anti-slop/SKILL.md` (mandatory brand immersion, category cliché audit, and reference deconstruction bridge before visual foundations) and onward to `../visual-foundations-semiotics/SKILL.md`, `../content-ux-writing-copy/SKILL.md`, and `../behavioral-psychology-cro/SKILL.md`.
