# Jobs-to-be-Done (JTBD), Switch Forces & Outcome-Driven Innovation (ODI)

This reference manual codifies **Jobs-to-be-Done (JTBD)** as an engineering research and prioritization framework. It integrates the three canonical schools—Clayton Christensen (*Jobs as Progress*), Bob Moesta & Chris Spiek (*Switch / Demand-Side Sales*), and Tony Ulwick (*Outcome-Driven Innovation / ODI*)—and maps their outputs directly to UI flows, onboarding architecture, migration tooling, and conversion engineering.

---

## 1. The Three Canonical JTBD Schools

Teams frequently confuse JTBD methodologies, mixing incompatible artifacts. Select the school that matches the engineering problem:

| School & Founders | Core Theoretical Unit | Primary Method | Best Applied To |
| :--- | :--- | :--- | :--- |
| **1. Jobs as Progress** — Clayton Christensen (*Competing Against Luck*, 2016; Milkshake Study) | Customers do not buy products; they **hire** a product to make progress in a specific struggling circumstance, and **fire** an existing solution to make room for it. | Circumstance-centered causal analysis (what is hired, what is fired, and why). | Defining true competitive set (e.g., a morning commuter's milkshake competes with bananas, bagels, and boredom—not other milkshakes), product strategy, and category positioning. |
| **2. Switch / Demand-Side** — Bob Moesta & Chris Spiek (*Demand-Side Sales 101*, 2020) | Switching is governed by a causal **Timeline** and the **Four Forces of Progress** acting on a buyer at the moment of change. | Retrospective **Switch Interviews** with recent buyers (`< 90 days` post-purchase) and recent churners. | Landing page messaging, onboarding friction removal, migration/import UX, pricing/trial risk reversal, and CRO (`../behavioral-psychology-cro/SKILL.md`). |
| **3. Outcome-Driven Innovation (ODI)** — Tony Ulwick (*Jobs to be Done: Theory to Practice*, 2016) | A core functional job decomposes into an **8-stage Universal Job Map** containing `50–150` measurable **Desired Outcome Statements** scored by Importance and Satisfaction. | Quantitative survey + **Opportunity Algorithm** prioritization. | Product roadmap prioritization, feature scoping, IA workflow design, and identifying underserved vs. overserved feature areas. |

---

## 2. Complete Job Dimensions

Every product hire operates across four simultaneous dimensions. Designing solely for the functional job while ignoring emotional, social, or consumption-chain jobs causes adoption failure.

1. **Functional Job (Core Task + Related Jobs)**
   - The practical, objective task the user is trying to accomplish.
   - *Core Functional Job*: "Reconcile multi-currency vendor invoices before monthly close."
   - *Related Jobs*: Adjacent tasks triggered before or after ("Export audit-ready PDF trail for external accountants").
2. **Emotional Job (Personal / Internal Self-Perception)**
   - How the user wants to *feel* (or avoid feeling) while executing the job.
   - *Example*: "Feel confident that no silent rounding error will surface during the board meeting; avoid the anxiety of late-night manual spreadsheet checks."
   - *UI Translation*: Explicit validation summaries, deterministic diff previews, audit logs, and unambiguous confirmation states.
3. **Social Job (External / Interpersonal Perception)**
   - How the user wants to be *perceived* by peers, managers, clients, or regulators.
   - *Example*: "Be seen by the CFO and auditors as a rigorous, proactive financial controller."
   - *UI Translation*: Shareable executive summary reports, clean branded exports, and role-based approval trails.
4. **Consumption Chain Jobs (Lifecycle Support Jobs)**
   - The auxiliary jobs required to adopt, operate, and eventually replace the solution:
     - **Discover / Evaluate** (sandbox trial, transparent pricing)
     - **Purchase / Procure** (security questionnaire pack, SOC 2 badge, invoice billing)
     - **Setup / Migrate / Onboard** (CSV/API importers, zero-downtime parallel run)
     - **Learn / Interface** (progressive disclosure, contextual templates)
     - **Maintain / Monitor / Troubleshoot** (status page, actionable error recovery)
     - **Dispose / Export / Offboard** (clean data export, one-click cancellation—anti-roach-motel mandate)

---

## 3. The Four Forces of Progress (Moesta) & UI/UX Engineering Mapping

Bob Moesta models every switching decision as a balance between **two promoting forces** (driving change) and **two inhibiting forces** (protecting the status quo):

- **$F_{\text{push}}$ — Push of the Current Situation**: Pain, frustration, or external deadline making the current solution intolerable.
- **$F_{\text{pull}}$ — Pull of the New Solution**: Attraction to a better future state promised by the new product.
- **$F_{\text{anxiety}}$ — Anxiety of the New Solution**: Fear that the new product will fail, break existing workflows, leak data, waste budget, or make the buyer look foolish.
- **$F_{\text{habit}}$ — Habit of the Present**: Inertia, muscle memory, sunk cost, team retraining effort, and data-migration friction tying the user to the current tool.

### 3.1 The Switching Inequality

A user switches (converts, adopts, or upgrades) if and only if:

$$F_{\text{push}} + F_{\text{pull}} > F_{\text{anxiety}} + F_{\text{habit}}$$

**Critical Engineering Insight**: Most marketing teams obsess exclusively over increasing $F_{\text{pull}}$ (bigger promises, flashier hero sections). Yet empirically, **reducing $F_{\text{anxiety}}$ and $F_{\text{habit}}$ produces larger, more durable conversion and activation gains**—and eliminates the temptation to use manipulative dark patterns.

### 3.2 Force-to-UI/UX Intervention Matrix

| Force | Direction | Concrete UI / UX & Engineering Interventions | Anti-Pattern to Avoid |
| :--- | :---: | :--- | :--- |
| **$F_{\text{push}}$ (Push)** | Promote Switch | Mirror the exact struggling moment in hero subheadline and problem-agitation sections; provide an interactive ROI/pain calculator using the user's real parameters. | Exaggerating fake fear or inventing non-existent compliance crises. |
| **$F_{\text{pull}}$ (Pull)** | Promote Switch | Show concrete product UI proof above the fold (`references/positioning-uvp-cxl.md`); deliver an interactive sandbox or live template achieving Time-to-Value (TTV) in `< 3 minutes`. | Vague futuristic claims with zero visual product evidence. |
| **$F_{\text{anxiety}}$ (Anxiety)** | Inhibit Switch (Minimize!) | Read-only OAuth preview before write permissions; no-credit-card trial; transparent pricing page; SOC 2/LGPD trust badges at form boundaries; one-click rollback/undo; clear SLA & cancel-anytime guarantee. | Hidden pricing, forced sales calls before seeing the product, credit-card walls on free trials, roach-motel cancellation. |
| **$F_{\text{habit}}$ (Habit)** | Inhibit Switch (Minimize!) | Automated one-click importers from incumbent competitors (Jira, Notion, Salesforce, CSV); familiar keyboard shortcuts (`Cmd+K`, Vim/Linear keymaps); parallel-run shadow mode; pre-populated starter templates. | Blank empty states requiring 45 minutes of manual configuration before seeing any value. |

---

## 4. Complete Switch Interview Timeline & Protocol

Switch interviews reconstruct the causal timeline of a *real* recent switch (never hypothetical "would you use X?" questions, which yield unreliable wishful thinking).

### 4.1 The 6-Stage Switch Timeline

```text
[Event 1: First Thought] --> [Passive Looking] --> [Event 2: Active Looking] --> [Deciding] --> [First Use / Consuming] --> [Ongoing Satisfaction]
```

1. **First Thought (Event 1 — The Trigger)**: The specific day/incident when the status quo first cracked ("We missed a client SLA because the spreadsheet formula broke").
2. **Passive Looking**: The user notices alternatives casually when they appear in feeds or peer conversations, but does not allocate dedicated evaluation time.
3. **Active Looking (Event 2 — The Deadline/Catalyst)**: A time-bound forcing function converts latent pain into active search ("Audit starts in 6 weeks", "Head of Ops quit", "Renewal notice arrived").
4. **Deciding (Trade-off Resolution)**: The user compares 2–3 finalists, negotiates internal buy-in, and resolves final anxieties (security, price, migration effort).
5. **First Use / Consuming (Onboarding & TTV)**: The critical validation window where the product either confirms the Pull promise or triggers buyer's remorse and early churn.
6. **Ongoing Satisfaction (Habit Formation)**: The new solution becomes the default habit—or accumulates new Push forces toward the next switch.

### 4.2 Documentary Interview Protocol
- **Recruiting**: Interview `8–12` customers who purchased/upgraded within the last `30–90` days (memory of Event 1 and anxieties is still crisp).
- **Technique**: Use **timeline documentary questioning** ("Take me back to the day you signed up. Where were you? Who else was in the room? What happened right before that?").
- **Probing Rule**: Whenever a participant gives a vague answer ("It was easier to use"), bracket it with concrete contrasts ("Easier compared to what? Walk me through the exact 10 minutes before you switched").
- **Coding Output**: Tag every transcript into four buckets: `Push`, `Pull`, `Anxiety`, `Habit`, plus exact verbatim phrases for VoC copywriting (`../content-ux-writing-copy/SKILL.md`).

---

## 5. Outcome-Driven Innovation (ODI) & The Opportunity Algorithm

Tony Ulwick's ODI methodology makes innovation and UX prioritization mathematically deterministic.

### 5.1 The Universal Job Map (8 Sequential Stages)

Every functional job—whether deploying a Kubernetes cluster or booking a flight—decomposes into eight universal stages. Audit your UI and Information Architecture against all eight stages to expose neglected friction:

| Stage | Core Question | Example UI / Workflow Surface |
| :--- | :--- | :--- |
| **1. Define** | How does the user determine objectives and plan parameters? | Goal selector, scope wizard, template picker. |
| **2. Locate** | How does the user gather required inputs, data, or assets? | Connectors, OAuth data import, global search (`Cmd+K`), file dropzone. |
| **3. Prepare** | How does the user configure, clean, and organize inputs before execution? | Field mapping UI, schema validation, dry-run diff preview. |
| **4. Confirm** | How does the user verify readiness before committing? | Pre-flight checklist, permission/cost summary, conflict warnings. |
| **5. Execute** | How does the user perform the core task? | Primary editor, batch runner, one-click deploy/submit action. |
| **6. Monitor** | How does the user verify execution is proceeding cleanly? | Live progress stream, health dashboard, anomaly alerts. |
| **7. Modify** | How does the user adjust parameters or recover from errors? | Inline error remediation, live filter/edit, instant rollback/undo. |
| **8. Conclude** | How does the user finalize, document, and hand off results? | Audit report export, shareable link, automated Slack/webhook notification. |

### 5.2 Desired Outcome Statement Syntax

Every outcome statement MUST follow strict grammatical structure (zero mention of specific UI controls or solutions):

```text
[Direction of Improvement] + [Unit of Measure] + [Object of Control] + [Contextual Clarifier]
```

- **Valid**: *"Minimize the time it takes to identify which upstream schema change caused a pipeline failure during nightly batch runs."*
- **Invalid (Solution-biased)**: *"Add a red AI button to debug pipelines."*

### 5.3 Ulwick's Opportunity Algorithm

Survey `n >= 100` (quantitative B2C/SMB) or `n >= 30–60` (specialized enterprise B2B) job executors on each Desired Outcome Statement using two 1–5 scales (converted to 0–10 proportions where `Importance` = `% rating 4 or 5` × 10, and `Satisfaction` = `% rating 4 or 5` × 10):

$$\text{Opportunity Score} = \text{Importance} + \max(\text{Importance} - \text{Satisfaction},\; 0)$$

| Opportunity Score | Market State | Product & UX Engineering Action |
| :---: | :--- | :--- |
| **`>= 15.0`** | **Extreme Underserved Opportunity** | Immediate P0 roadmap priority; anchor hero UVP and primary onboarding flow directly on this outcome. |
| **`12.0 – 14.9`** | **High Underserved Opportunity** | Strong P1 differentiation target; build dedicated workflow shortcuts and proof modules. |
| **`10.0 – 11.9`** | **Solid Underserved Opportunity** | Worthwhile P2 investment when aligned with core positioning. |
| **`< 10.0` (High Sat.)** | **Appropriately Served** | Maintain hygiene parity; do not waste differentiation budget here. |
| **`Importance < 5.0` & `Satisfaction > Importance`** | **Overserved** | Candidate for simplification, progressive disclosure, or disruptive lower-cost removal of bloat. |

---

## 6. Job Stories vs. User Stories & Engineering Handoff

### 6.1 Job Story Syntax (Alan Klement / Intercom)

Traditional Agile User Stories (`As a [persona], I want [feature], so that [benefit]`) bake in persona stereotypes and premature UI solutions. Replace or augment them with **Job Stories** anchored in causal context:

```text
When [struggling moment / observable situation],
I want to [core motivation / progress],
so I can [measurable functional, emotional, or social outcome].
```

- **Weak User Story**: *"As a Marketing Manager, I want a dashboard filter dropdown so that I can filter data."*
- **Engineered Job Story**: *"When an executive asks mid-meeting why paid conversion dropped yesterday, I want to isolate traffic anomalies by channel and landing page in under 30 seconds, so I can pinpoint the broken funnel step without stalling the meeting."*

### 6.2 Downstream Handoff Contract

Package JTBD outputs in `assets/uvp-jtbd-matrix.json` and route them cleanly:
- **To `../content-ux-writing-copy/SKILL.md`**: Verbatim Push/Pull phrases, Anxiety-mitigating microcopy, and emotional/social job framing.
- **To `../behavioral-psychology-cro/SKILL.md`**: Quantified Anxiety and Habit friction targets for cognitive-load reduction and Time-to-Value (TTV) engineering.
- **To `../information-architecture-patterns/SKILL.md`**: Universal 8-stage Job Map mapped to navigation hierarchy, empty-state onboarding, and core user flows.

---

## 7. Anti-Patterns & Failure Modes

1. **Demographic Persona Theater**: Inventing fictional biographies ("Marketing Mary, 34, loves oat lattes and yoga") that have zero causal correlation with switching behavior. *Fix*: Segment by struggling circumstance and underserved ODI outcomes.
2. **Hypothetical Future-Tense Interviews**: Asking users "Would you pay $49/month for a tool that did X?" *Fix*: Interview recent real switchers about actual past behavior on the Switch Timeline.
3. **Solution-Baked Outcome Statements**: Writing "Maximize the speed of clicking the export modal" instead of measuring the underlying job outcome. *Fix*: Strip all UI widgets and technologies from Desired Outcome Statements.
4. **Ignoring Anxiety & Habit Forces**: Shipping louder hero headlines while leaving a 12-field signup form, no importer, and opaque pricing. *Fix*: Audit all four forces and neutralize top Anxiety and Habit blockers before scaling acquisition.
5. **Single-Dimension Functional Myopia**: Designing a technically fast tool that lacks audit trails or shareable exports, failing the buyer's Emotional and Social jobs. *Fix*: Explicitly specify Functional, Emotional, Social, and Consumption Chain jobs in every matrix.
