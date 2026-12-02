# Brand Strategy Canvas (Layer 1 Engineering Specification)

> **Usage**: Copy this canvas into your product repository (for example, `docs/brand/brand-strategy-canvas.md`), replace the reference B2B SaaS values with your product's verified research inputs, and lock it before initiating Layer 2 visual foundations or Layer 3 design token generation.

---

## 1. Document Metadata & Governance

| Field | Value |
| :--- | :--- |
| **Product / Organization** | Veridian Ledger (Reference B2B FinOps Platform) |
| **Document Version** | `1.0.0` (Ratified) |
| **Architecture Tier** | Sub-Brand — Master Driver (`Veridian` Master + `Veridian Ledger` Product) |
| **Primary Owner** | Product Design Lead & Head of Product Marketing |
| **Downstream Consumers** | Visual Foundations (Layer 2), Design Tokens (Layer 3), Voice & Copy (Layer 1) |

---

## 2. Strategic Positioning (Dunford 5-Component Frame)

| Component | Verified Specification |
| :--- | :--- |
| **1. Competitive Alternatives** | Manual multi-tab Excel reconciliation workbooks; legacy on-premise ERP add-ons requiring 4-month consultant setup; hiring junior accounting contractors for month-end crunch. |
| **2. Unique Attributes** | Real-time bi-directional NetSuite + Stripe + bank ledger sync; deterministic line-item matching engine with cryptographic audit trail; read-only OAuth sandbox mode. |
| **3. Quantified Value Themes** | (a) Cut multi-entity monthly close from 12 business days to 2 business days; (b) Eliminate 98.4% of manual journal-entry variance errors; (c) Pass SOC 2 and external financial audits with zero spreadsheet screenshot collection. |
| **4. Best-Fit Target Customer** | Controllers and VPs of Finance at Series B–D B2B SaaS companies operating 3 to 15 legal entities on NetSuite and Stripe with annual revenue between $15M and $150M. |
| **5. Market Category Frame** | Automated Multi-Entity Close & Reconciliation Platform for SaaS Finance Teams (Big Fish, Small Pond strategy). |
| **6. Urgent Market Catalyst** | Rising investor scrutiny on SaaS net-revenue retention and shortened audit deadlines requiring continuous close readiness. |

---

## 3. Brand Architecture & Token Boundary

- **Selected Spectrum Model**: Sub-Brand (Master Driver).
- **Driver Allocation**: `Veridian` master brand carries institutional trust, security authority, and typography; `Ledger` sub-brand owns a dedicated semantic accent hue and domain iconography.
- **Layer 3 Multi-Brand Token Contract**:
  - **Locked Master Tokens**: `color.neutral.*`, `color.semantic.status.*`, `font.family.ui`, `font.family.mono`, `space.*`, `radius.*`, `elevation.*`.
  - **Sub-Brand Override Scope**: `color.brand.accent.*`, `asset.logo.subbrand`.
  - **Forbidden Overrides**: No sub-brand may fork core accessible component behavior, focus ring contrast, or WCAG 2.2 AA contrast thresholds.

---

## 4. Brand Personality & Archetype Parameterization

### 4.1 Jennifer Aaker Brand Personality Weights (Sum = 100%)

| Dimension | Weight | Active Facets | Explicit Non-Goals |
| :--- | :---: | :--- | :--- |
| **Competence** (Primary) | `70%` | Reliable, Intelligent, Successful | Never cold, bureaucratic, or opaque. |
| **Sincerity** (Secondary) | `30%` | Honest, Down-to-earth | Never cutesy, juvenile, or overly casual. |

### 4.2 Jung / Mark & Pearson Archetype Blend

- **Primary Archetype (70%)**: **The Sage** — truth through verifiable evidence, deterministic precision, transparent math.
- **Secondary Archetype (30%)**: **The Ruler** — institutional order, audit readiness, calm executive control.

---

## 5. Competitive 2x2 Perceptual Positioning Map

- **Horizontal Axis (X)**: `Manual / Spreadsheet-Heavy Configuration (-10)` <---> `Automated / Zero-Code Continuous Sync (+10)`
- **Vertical Axis (Y)**: `Single-Entity SMB Accounting (-10)` <---> `Multi-Entity Audit-Grade Controls (+10)`

| Competitor / Alternative | X Score | Y Score | Quadrant Summary |
| :--- | :---: | :---: | :--- |
| Manual Excel + Accounting Temps | `-9` | `-2` | High labor cost, fragile formulas, zero audit lineage. |
| Legacy Enterprise ERP Suite | `-4` | `+9` | Strong compliance controls, 6-month implementation friction. |
| Lightweight Startup Bookkeeping App | `+6` | `-8` | Fast setup, breaks immediately at 2+ subsidiaries or multi-currency. |
| **Veridian Ledger (Target Position)** | **`+8`** | **`+8`** | **Unoccupied whitespace: rapid automated sync + audit-grade multi-entity control.** |

---

## 6. Brand-to-System Constraint Contract (Handoff to Layer 2 & Layer 3)

| System Dimension | Mandatory Constraint Derived from Layer 1 | Verification Gate |
| :--- | :--- | :--- |
| **Color & Chroma (OKLCH)** | Cool slate neutral surfaces (`C <= 0.014`); restrained deep emerald/teal accent (`C <= 0.16`); zero neon gradients behind text. | All semantic pairs pass WCAG 2.2 AA (`>= 4.5:1` text, `>= 3:1` UI) and APCA Lc targets. |
| **Typography** | Precision neo-grotesque UI sans paired with tabular monospace (`font-variant-numeric: tabular-nums`) on all currency and ledger cells. | Modular type scale generated deterministically; decimal points align vertically in all tables. |
| **Elevation & Borders** | `1px` crisp structural borders for ledger cards and tables; elevation shadows reserved exclusively for floating popovers, menus, and dialogs. | Zero decorative drop shadows on static dashboard cards. |
| **Motion & Feedback** | Snappy deterministic transitions (`120–180ms` ease-out); zero bouncy spring animations on financial controls; full `prefers-reduced-motion` compliance. | Motion tokens validated in Storybook and CSS media queries. |
| **Voice & Microcopy** | Plain, direct, evidence-first copy; zero exclamation marks in error or empty states; always expose concrete numbers and next actions. | Passed to Voice & Copy Matrix (`../content-ux-writing-copy/SKILL.md`). |
