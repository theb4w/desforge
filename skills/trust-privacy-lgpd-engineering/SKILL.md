---
name: trust-privacy-lgpd-engineering
description: Layer 7 Trust Engineering, Perceived Security, LGPD Privacy-by-Design, and Anti-Dark-Patterns specialist for desforge. Engineers verifiable digital credibility across all 10 Stanford Web Credibility Guidelines, Baymard payment security encapsulation, Passkeys/WebAuthn and zxcvbn credential UX, just-in-time OAuth permission pre-prompts, high-stakes action safeguards, Google PAIR and Amershi Human-AI explainability, all 7 Ann Cavoukian Privacy by Design principles, complete LGPD (Lei nº 13.709/2018) consent parity and all 9 Art. 18 Data Subject Rights self-service portals, verifiable consent audit receipts, and zero-tolerance auditing against all 14 canonical deceptive dark patterns (Brignull, Gray, Mathur, FTC, EDPB, ANPD). Invoke when designing, auditing, or implementing checkout security, consent banners, privacy preference centers, data rights portals, AI trust cues, pricing disclosures, or dark-pattern compliance gates.
license: MIT
metadata:
  layer: "Layer 7: Quality, Accessibility, Performance & Trust"
  disciplines: "Trust Engineering, LGPD Privacy-by-Design & Anti-Dark-Patterns"
  version: "1.0.0"
---

# Trust, Privacy, LGPD & Anti-Dark-Pattern Engineering (`trust-privacy-lgpd-engineering`)

## 1. Role & Scope

`trust-privacy-lgpd-engineering` owns the **Trust, Perceived Security, Privacy-by-Design, and Ethical Persuasion** release gates of **Layer 7: Quality, Accessibility, Performance & Trust** in the `desforge` architecture. It translates credibility research, human-AI trust frameworks, Brazilian and international privacy law (`Lei nº 13.709/2018` — `Lei Geral de Proteção de Dados`, LGPD), and deceptive-pattern taxonomies into **auditable UI specifications, production TypeScript components, and machine-readable consent receipts**.

It covers four core engineering pillars:
1. **Trust & Perceived Security Engineering**: All **10 Stanford Web Credibility Guidelines** (Fogg), all-in upfront pricing and billing transparency, perceived security feedback across payments, authentication, permissions, and irreversible actions, plus **AI Explainability & Calibrated Trust** (Google PAIR and Amershi et al.).
2. **Privacy by Design & LGPD Compliance UI**: All **7 Ann Cavoukian Privacy by Design Principles**, LGPD Art. 7 and Art. 11 legal-basis UI mapping, Art. 5 XII / Art. 8 valid consent engineering with strict Layer 1 visual and click-depth parity, all **9 LGPD Art. 18 Data Subject Rights** as self-service workflows, form data minimization, 3-layer privacy notices, and verifiable consent receipt audit schemas.
3. **Zero-Tolerance Anti-Dark-Patterns Governance**: Complete identification, objective audit heuristics, and mandatory ethical substitutes for all **14 canonical deceptive patterns** grounded in Brignull, Gray et al., Mathur et al., OECD, FTC, EDPB, and ANPD/SENACON.
4. **Production Consent Reference Architecture**: Ready-to-integrate UX specification (`assets/lgpd-consent-preference-center.md`) and accessible React + TypeScript implementation (`assets/ConsentPreferenceCenter.tsx`) with strict `Accept all` / `Reject non-essential` visual parity and versioned `ConsentReceipt` persistence.

---

## 2. Non-Negotiable Release Gates & Constraints

1. **Zero-Tolerance Anti-Dark-Pattern Gate**: No interface, copy block, pricing flow, onboarding sequence, or consent dialog may ship if it exhibits any of the **14 canonical deceptive patterns** documented in `references/anti-dark-patterns-taxonomy.md` (Roach Motel, Confirmshaming, Sneak into Basket, Hidden Costs / Drip Pricing, Forced Continuity, Trick Questions, Visual Interference, Nagging, Obstruction, Preselection, Fake Urgency, Fake Scarcity, Hidden Subscription / Bait-and-Switch, or Privacy Zuckering / Forced Action / Disguised Ads).
2. **Strict LGPD Visual & Click-Depth Parity**: On Layer 1 of every consent interface, `Accept all` and `Reject non-essential` MUST appear side by side with **identical visual weight, button size, typography, contrast ratio, and 1-click depth**. Color-hierarchy coercion, buried rejection links, and cookie walls blocking core contract services are hard release blockers.
3. **Zero Pre-Checked Non-Essential Consent**: Non-essential processing categories (`analytics`, `functional`, `marketing`) MUST default to `false` (opt-in) in both application state and UI controls. Only strictly necessary security/session mechanisms (contract execution or legal obligation under LGPD Art. 7 II / V) remain active without consent, and they MUST NOT be presented as a deceptive consent toggle.
4. **As Easy to Revoke as to Grant**: Users MUST be able to revoke or modify consent in a single persistent entry point (footer link and account privacy settings) with the same or fewer clicks than granting consent, immediately halting non-essential SDK execution and emitting a new versioned `ConsentReceipt`.
5. **Upfront Pricing, Renewal & Cancellation Clarity**: Total cost (including mandatory taxes, shipping, and service fees), billing cadence, renewal terms, and self-service cancellation instructions MUST be stated in plain language directly adjacent to the primary Subscribe or Checkout action. Cancellation click depth MUST NOT exceed sign-up click depth.
6. **Calibrated AI Trust & Provenance**: Every generative or predictive AI surface MUST disclose AI authorship, communicate calibrated confidence or uncertainty without fabricating false certainty, provide verifiable inline source provenance where factual claims are made, allow 1-click human edit/override/undo, and separate model-training opt-in from core service usage.
7. **Mandatory Leaf-Reference Reading**: Read the exact reference manual(s) in Section 4 before authoring privacy UX, consent flows, checkout security cues, AI trust interfaces, or dark-pattern audit reports.

---

## 3. Step-by-Step Execution Workflow

Execute Layer 7 trust, privacy, and ethics engineering in six deterministic stages:

### Step 1: Audit Credibility, Pricing Transparency & Perceived Security
Read `references/trust-and-perceived-security.md`. Evaluate the product surface against all **10 Stanford Web Credibility Guidelines**. Verify all-in pricing disclosures, renewal/cancellation adjacency, payment input encapsulation, Passkey/WebAuthn + `zxcvbn` authentication UX, just-in-time permission pre-prompts, and high-stakes destructive safeguards.

### Step 2: Specify AI Explainability & Calibrated Trust Controls (If Applicable)
For any surface incorporating AI generation, ranking, or recommendations, apply Section 5 of `references/trust-and-perceived-security.md`: add explicit AI attribution, calibrated uncertainty indicators, click-to-verify citations, instant human override/undo controls, and decoupled model-training consent.

### Step 3: Map LGPD Legal Bases & Apply the 7 Privacy by Design Principles
Read `references/lgpd-privacy-by-design-ui.md`. Classify every collected data field and third-party script under its exact LGPD legal basis (Art. 7 / Art. 11). Apply all **7 Cavoukian Privacy by Design principles**, strip non-essential form fields, and author 3-layer privacy notices (L1 just-in-time summary, L2 plain-language guide, L3 full legal policy with Art. 41 Data Protection Officer contact).

### Step 4: Architect Consent Parity, Art. 18 Rights Portal & Audit Receipts
Use `assets/lgpd-consent-preference-center.md` and `assets/ConsentPreferenceCenter.tsx` as the baseline implementation. Guarantee Layer 1 visual and click-depth parity (`Accept all` vs. `Reject non-essential`), granular opt-in switches (`false` by default), persistent 1-click revocation, self-service workflows for all **9 LGPD Art. 18 Data Subject Rights**, and immutable JSON `ConsentReceipt` logging.

### Step 5: Execute the 14-Pattern Anti-Dark-Pattern Audit
Read `references/anti-dark-patterns-taxonomy.md`. Inspect every acquisition, checkout, pricing, onboarding, notification, and cancellation flow against all **14 canonical deceptive patterns** using the objective detection heuristics. Replace every flagged pattern with its mandatory ethical substitute before sign-off.

### Step 6: Run Release-Gate Verification & Handoff
Verify accessibility (WAI-ARIA dialog semantics, keyboard navigation, focus restoration, WCAG 2.2 AA contrast), confirm zero non-essential scripts fire prior to explicit opt-in, validate the JSON `ConsentReceipt` schema, and complete the Section 6 Release-Gate Checklist.

---

## 4. Reference Routing Matrix (Mandatory Leaf Reading)

| Task / Trigger Scenario | Mandatory Reference to Read First | Core Frameworks & Outputs |
| :--- | :--- | :--- |
| Auditing site credibility, designing checkout security, auth flows, OAuth pre-prompts, destructive confirmations, or AI trust surfaces | `references/trust-and-perceived-security.md` | All **10 Stanford Web Credibility Guidelines** (Fogg), all-in pricing/renewal transparency, Baymard payment encapsulation, Passkeys/`zxcvbn`/session revocation, JIT permission pre-prompts, destructive safeguards, Google PAIR & Amershi Human-AI explainability |
| Designing consent banners, preference centers, LGPD compliance, data-minimized forms, privacy notices, or data subject portals | `references/lgpd-privacy-by-design-ui.md` | All **7 Ann Cavoukian Privacy by Design Principles**, LGPD (`Lei nº 13.709/2018`) Art. 7 & Art. 11 legal bases, Art. 5 XII & Art. 8 valid consent parity, all **9 Art. 18 Data Subject Rights** self-service UIs, 3-layer notices, verifiable `ConsentReceipt` JSON schema |
| Auditing acquisition, checkout, subscription, cancellation, or consent flows for deceptive UX or regulatory risk | `references/anti-dark-patterns-taxonomy.md` | All **14 canonical deceptive patterns** (Brignull, Gray, Mathur, OECD, FTC, EDPB, ANPD/SENACON) with psychological mechanisms, code/copy manifestations, harms, objective audit heuristics, mandatory ethical substitutes, and release-gate rubric |

---

## 5. Production Assets & Reference Implementations

| Artifact | File Path | Purpose & Verification Role |
| :--- | :--- | :--- |
| **LGPD Consent & Rights UX Specification** | `assets/lgpd-consent-preference-center.md` | End-to-end UX, visual-parity, WAI-ARIA accessibility, script-blocking gate, Art. 18 Data Subject Rights portal blueprint, and immutable `ConsentReceipt` audit schema. |
| **Accessible Consent Preference Center Component** | `assets/ConsentPreferenceCenter.tsx` | Production React + TypeScript implementation of Layer 1 equal-prominence banner, accessible modal dialog (`role="dialog"`, `aria-modal="true"`, `Escape` & focus restoration), `role="switch"` opt-in categories (`false` by default), `ConsentReceipt` callback, and `reopenPreferences` revocation hook. |

---

## 6. Engineering Deliverables & Release-Gate Checklist

Every Layer 7 trust, privacy, and ethics deliverable MUST include:
1. A credibility and perceived-security specification covering all applicable Stanford guidelines and critical-flow safeguards.
2. An LGPD legal-basis register, 3-layer privacy notice structure, and Art. 18 self-service rights mapping.
3. A verified consent interface following `assets/lgpd-consent-preference-center.md` and `assets/ConsentPreferenceCenter.tsx` with immutable `ConsentReceipt` logging.
4. A completed 14-pattern anti-dark-pattern audit report with zero unresolved violations.

Before approving any release, verify every gate:

- [ ] **Stanford Credibility Gate**: All 10 Stanford Web Credibility Guidelines are satisfied with verifiable organization identity, contact paths, proof citations, and zero broken links or copy errors.
- [ ] **Pricing & Cancellation Parity Gate**: All mandatory fees, taxes, shipping, renewal cadence, and cancellation terms appear upfront beside the CTA; cancellation takes equal or fewer clicks than subscription.
- [ ] **Critical-Flow Perceived Security Gate**: Payment fields use calm Baymard visual encapsulation without fake trust badges; authentication supports Passkeys + `zxcvbn` feedback + session revocation; permissions use JIT pre-prompts; irreversible actions require explicit impact confirmation.
- [ ] **AI Calibrated Trust Gate** (when AI is present): AI output is disclosed, uncertainty is calibrated, provenance citations are verifiable, human override/undo is 1-click, and training opt-in is decoupled.
- [ ] **LGPD Layer 1 Parity Gate**: `Accept all` and `Reject non-essential` share identical visual weight, size, contrast, and 1-click depth; zero non-essential scripts execute before opt-in; zero cookie walls block core contract delivery.
- [ ] **Art. 18 Rights & Revocation Gate**: All 9 LGPD Art. 18 Data Subject Rights have working self-service or SLA-tracked UI workflows, and consent revocation is 1-click reachable from every page.
- [ ] **Consent Receipt Auditability Gate**: Every grant, update, and revocation emits an immutable `ConsentReceipt` containing `consentId`, `timestampUtc`, `policyVersion`, `categories`, `locale`, `method`, and `sourceSurface`.
- [ ] **Zero Dark Patterns Gate**: All 14 canonical deceptive patterns score 0 violations against the objective rubric in `references/anti-dark-patterns-taxonomy.md`.

---

## 7. Definition of Done

A `trust-privacy-lgpd-engineering` task is **Done** only when:
1. All applicable `references/*.md` manuals were consulted prior to designing, implementing, or auditing trust, security, privacy, AI, or conversion flows.
2. Every consent, billing, authentication, permission, and AI trust flow passes all Section 6 release gates with zero dark-pattern violations, strict LGPD visual and click-depth parity, and verified keyboard/screen-reader accessibility.
3. All deliverables contain zero placeholders, use verifiable technical criteria, and emit machine-readable `ConsentReceipt` artifacts where consent is collected.
