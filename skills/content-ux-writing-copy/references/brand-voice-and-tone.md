# Brand Voice & Tone Engineering

> **Discipline**: Layer 1 — Identity & Principles (Brand Voice, Tone Calibration, Plain Language, and i18n String Engineering)  
> **Primary Authorities**: Kate Moran & Nielsen Norman Group (NN/g, 2016), Torrey Podmajersky (*Strategic Writing for UX*, 2019), Nicole Fenton & Kate Kiefer Lee (*Nicely Said*, 2014), Rudolf Flesch & J. Peter Kincaid (1975), W3C Internationalization Working Group, Unicode CLDR / ICU MessageFormat.

---

## 1. Voice vs. Tone: The Architectural Separation

Brand voice and tone are distinct architectural layers in a content design system. Conflating them produces either robotic interfaces that sound cheerful during outages or fractured interfaces that feel written by five unrelated companies.

| Dimension | Brand Voice | Brand Tone |
| :--- | :--- | :--- |
| **Stability** | **Constant** across every channel, surface, and lifecycle event. | **Adaptive** to the user's immediate context, task stakes, and emotional state. |
| **Analogy** | A person's core personality and worldview. | How that person modulates pitch, pacing, and warmth when celebrating a promotion versus reporting a billing outage. |
| **Governance** | Defined once at Layer 1 (Brand Architecture) and updated only during formal rebrands. | Mapped per UI state (9-State Emotional Tone Matrix) and per customer journey stage. |
| **Engineering Representation** | Global lexical rules, vocabulary allowlist/denylist, syntactic cadence, and punctuation policy. | State-specific inflection modifiers applied to UI string catalogs and notification templates. |

**Operational Rule**: Never change your voice to fit a screen; modulate your tone while keeping your voice recognizable. A direct, technical brand remains direct and technical during an outage—it drops playfulness and raises empathy and precision, rather than suddenly adopting apologetic corporate legalese.

---

## 2. Nielsen Norman Group (NN/g) Four Dimensions of Tone of Voice

Kate Moran's empirical research at Nielsen Norman Group (2016) established that every brand's tone of voice can be mapped along **four independent bipolar dimensions**. In engineering specifications, calibrate each dimension on a **1–5 numeric slider** so writers, designers, and automated linters share an unambiguous target rather than subjective adjectives.

### 2.1 The 4-Dimension Quantitative Calibration Rubric

| Dimension | Scale `1` (Pole A) | Scale `2` | Scale `3` (Balanced) | Scale `4` | Scale `5` (Pole B) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Funny vs. Serious** | **1 — Playful / Humorous**: Intentional wit, light wordplay in low-stakes moments (never in errors or billing). | **2 — Warmly Witty**: Occasional dry humor in empty states and milestones. | **3 — Straightforward / Neutral**: Neither jokes nor solemnity; pure utility. | **4 — Composed / Measured**: Calm authority suited to finance, healthcare, or infrastructure. | **5 — Strictly Serious**: Zero humor; clinical precision for safety-critical or legal flows. |
| **2. Formal vs. Casual** | **1 — Highly Formal**: Zero contractions, third-person institutional framing, ceremonial phrasing. | **2 — Polished Professional**: Selective contractions, structured syntax, respectful distance. | **3 — Conversational Professional**: Natural contractions ("you'll", "can't"), second-person ("you"), zero slang. | **4 — Friendly Casual**: Everyday vocabulary, short sentences, approachable cadence. | **5 — Colloquial / Slang**: Regional idioms and informal exclamations (high L10n risk; avoid in enterprise UI). |
| **3. Respectful vs. Irreverent** | **1 — Deferential / Respectful**: High politeness markers, cautious hedging, formal courtesy. | **2 — Respectfully Direct**: Courteous, transparent, treats user time as scarce; zero condescension. | **3 — Candid / Peer-to-Peer**: Honest, plainspoken, challenges bad defaults constructively. | **4 — Bold / Challenging**: Sharp opinions against industry status quo in marketing copy. | **5 — Irreverent / Provocative**: Deliberately breaks conventions (never deploy in checkout, errors, or consent). |
| **4. Enthusiastic vs. Matter-of-fact** | **1 — High-Energy Enthusiastic**: Exclamation points, celebratory verbs, strong emotional warmth. | **2 — Encouraging / Positive**: Supportive momentum without hype or excessive punctuation. | **3 — Balanced / Grounded**: Calm positivity in wins; objective clarity in neutral tasks. | **4 — Pragmatic / Objective**: Evidence-first, minimal adjectives, zero exclamation points. | **5 — Strictly Matter-of-fact**: Purely descriptive, telemetry-like neutrality. |

### 2.2 Lexical Translation of Slider Settings

Example calibration for a B2B developer infrastructure product (`Funny/Serious = 4`, `Formal/Casual = 3`, `Respectful/Irreverent = 2`, `Enthusiastic/Matter-of-fact = 4`):

- **Contractions**: Allowed (`don't`, `can't`, `you'll`) to maintain conversational fluency; forbid double contractions (`wouldn't've`) and slang (`gonna`, `awesome`).
- **Exclamation Points**: Maximum 0 in standard UI, forms, errors, and billing; maximum 1 in a major first-time milestone (e.g., first production deployment).
- **Pronouns**: Second person (`you`, `your`) for the user; first person plural (`we`, `our`) for the platform only when taking responsibility ("We couldn't reach the payment processor"). Never mix `my` and `your` in the same navigation hierarchy (choose `Your account` consistently, or `My account` consistently).

---

## 3. Voice Attributes Chart ("We Are X, Never Y")

Abstract brand pillars ("friendly", "innovative", "trustworthy") fail in production because two writers interpret "friendly" differently. Define **3 to 4 Voice Attributes**, each bounded by an explicit negative guardrail ("We are X, never Y") and paired with concrete UI copy examples.

| Voice Attribute | Guardrail ("Never Y") | Lexical & Syntactic Rules | Bad Copy (Crosses into Y) | Good Copy (Stays in X) |
| :--- | :--- | :--- | :--- | :--- |
| **Direct** | **Never blunt or robotic** | Front-load the action; keep clauses under 18 words; retain human warmth in high-stakes flows. | `Error: Invalid input. Retry.` | `Enter a 16-digit card number without spaces.` |
| **Expert** | **Never jargon-heavy or condescending** | Use accurate domain terms users already know; explain system behavior plainly; never lecture. | `Your OAuth2 PKCE handshake failed due to malformed state entropy.` | `Sign-in expired before completing. Start sign-in again to generate a fresh session token.` |
| **Calm** | **Never alarmist or dismissive** | State concrete scope and recovery steps; avoid ALL CAPS, multiple `!!!`, or minimizing user frustration. | `CRITICAL FAILURE!! Something went horribly wrong!` | `Your draft wasn't saved because the connection dropped. Copy your text or retry in 10 seconds.` |
| **Transparent** | **Never vague or evasive** | Disclose costs, limits, wait times, and irreversible consequences before the user clicks. | `Continue to unlock full access.` | `Start 14-day free trial. Renews at $29/month on May 14; cancel in 1 click from Billing.` |

---

## 4. Complete 9-State Emotional Tone Matrix

Users do not arrive at every screen in the same emotional state. A single static tone violates empathy during errors and feels cold during achievements. Every design system MUST define explicit tone shifts across all **9 canonical product states**:

| # | Product State | User Emotional State | NN/g Tone Shift | Mandatory Copy Rules | Concrete UI Copy Example |
| :-: | :--- | :--- | :--- | :--- | :--- |
| **1** | **Success / Milestone Celebration** | Relieved, proud, energized | Warmer, slightly more enthusiastic (1–2 steps toward Enthusiastic) | Confirm the exact completed outcome; surface the logical next action; avoid hollow confetti copy. | **Headline**: `Production deploy live (v2.14.0)`<br>**Body**: `All 12 health checks passed in 38 seconds.`<br>**CTA**: `Inspect live logs` |
| **2** | **Critical System Error / Data Loss Risk** | Anxious, frustrated, distrustful | Strictly Serious (5), Respectful (2), Matter-of-fact (5) | Zero humor. State exact impact (especially whether user data is safe), state cause plainly, give an immediate recovery or escalation path, and own platform faults. | **Headline**: `Unable to save changes to Q3 Budget`<br>**Body**: `Our database isn't responding. Your unsaved edits are stored locally in this browser tab—don't close it. Retry now or download a local backup.`<br>**CTAs**: `Retry save` / `Download JSON backup` |
| **3** | **Recoverable Inline Validation Error** | Mildly interrupted, task-focused | Serious (4), Conversational (3), Matter-of-fact (4) | Concise, scannable, placed directly under the field. Never blame the user ("You forgot..."). State exact required format. | `Password must include at least 12 characters and 1 number.` |
| **4** | **Latency / Long-Running Wait State** | Impatient, uncertain if frozen | Calm (4), Transparent (2), Matter-of-fact (4) | Set explicit duration expectations, describe the active step (progressive status updates for waits > 4 s), and offer background continuation or cancel when feasible. | `Indexing 14,820 records (step 2 of 3 — ~45 seconds remaining). You can leave this page; we'll email you when finished.` |
| **5** | **Empty / First-Use State** | Curious, mildly disoriented, seeking value | Encouraging (2), Casual-Professional (3), Respectful (2) | Explain what belongs here, articulate the concrete benefit of creating the first item, and offer one unmistakable primary CTA (plus optional sample data). | **Headline**: `No webhook endpoints yet`<br>**Body**: `Send real-time payment and dispute events directly to your backend with automatic retries.`<br>**CTA**: `Create webhook endpoint` |
| **6** | **Onboarding / First-Time Setup** | Hopeful, evaluating Time-to-Value (TTV), alert to friction | Encouraging (2), Direct (3), Transparent (2) | State total step count and estimated time; explain *why* each question is asked; allow skipping non-essential configuration. | **Step indicator**: `Step 1 of 3 · Takes ~2 minutes`<br>**Headline**: `Connect your Git repository`<br>**Helper**: `Read-only access lets us preview pull requests automatically.` |
| **7** | **Billing / Pricing / Payment Failure** | Cautious, financially protective, sensitive to surprise charges | Strictly Serious (5), Transparent (2), Respectful (2) | Zero ambiguity, zero humor, zero hidden fees. For payment failures, avoid embarrassing language ("Your card was rejected because you have no funds"); provide exact next steps and preserve service grace windows. | **Headline**: `Payment didn't go through for invoice #4082`<br>**Body**: `Your bank declined the $49.00 charge (code: insufficient authorization). Your workspace stays active until May 18. Update your payment method to avoid interruption.`<br>**CTA**: `Update payment method` |
| **8** | **Destructive Action Confirmation** | Focused, cautious, vulnerable to accidental clicks | Strictly Serious (5), Matter-of-fact (5), Respectful (2) | Name the exact object and count, state whether deletion is permanent or recoverable, match the destructive button verb to the action, and provide a calm cancel verb. Never use confirmshaming. | **Headline**: `Permanently delete 3 API keys?`<br>**Body**: `Applications using these keys will immediately lose access. This action cannot be undone.`<br>**CTAs**: `Delete 3 API keys` (destructive) / `Keep keys` (secondary) |
| **9** | **Security / Privacy / Permission Request** | Guarded, skeptical of overreach | Serious (4–5), Transparent (2), Respectful (2) | Explain the exact user benefit *before* requesting permission; disclose scope and revocation path; give Accept and Reject equal prominence (LGPD/GDPR parity). | **Headline**: `Allow camera access to scan your ID?`<br>**Body**: `Photos are encrypted in transit and deleted immediately after verification. You can revoke camera access anytime in browser settings.`<br>**CTAs**: `Allow camera` / `Upload photo instead` |

---

## 5. Plain Language, Scannability & Readability Engineering

### 5.1 Flesch-Kincaid Grade Level (Deterministic Formula)

Rudolf Flesch and J. Peter Kincaid (1975) formalized the U.S. school grade level required to comprehend an English text on first reading:

$$\text{FKGL} = 0.39 \times \left(\frac{\text{Total Words}}{\text{Total Sentences}}\right) + 11.8 \times \left(\frac{\text{Total Syllables}}{\text{Total Words}}\right) - 15.59$$

**Target Budgets by Surface**:
- **Consumer UI, E-Commerce, Onboarding & Consent Banners**: **Grade 6.0 – 8.0** (average sentence length 10–14 words; <= 1.45 syllables/word).
- **B2B SaaS Dashboards, Settings & Support Microcopy**: **Grade 7.0 – 9.0** (average sentence length 12–16 words).
- **Technical Developer Documentation, API References & CLI Output**: **Grade 8.0 – 10.0** (technical nouns raise syllable counts, so compensate by keeping sentences crisp and structurally simple).
- **Hard Ceiling**: Any UI string exceeding **Grade 11.0** MUST be split or simplified before shipping.

**Worked Calculation Example**:
- *Before (Complex)*: `"Authentication credentials require immediate reconfiguration prior to initiating subsequent synchronization operations."`  
  - Words = 12, Sentences = 1, Syllables = 38.  
  - $\text{FKGL} = 0.39(12/1) + 11.8(38/12) - 15.59 = 4.68 + 37.37 - 15.59 = \mathbf{26.46}$ (Unreadable in UI).
- *After (Plain Language)*: `"Update your sign-in key before syncing again."`  
  - Words = 8, Sentences = 1, Syllables = 11.  
  - $\text{FKGL} = 0.39(8/1) + 11.8(11/8) - 15.59 = 3.12 + 16.23 - 15.59 = \mathbf{3.76}$ (Instant comprehension).

### 5.2 Inverted Pyramid & NN/g Front-Loading (First 2 Words / 11 Characters)

Nielsen Norman Group eye-tracking studies (Jakob Nielsen, 2009) demonstrate that users scanning web interfaces fixate overwhelmingly on the **first 2 words (roughly the first 11 characters)** of headings, links, navigation items, and bullet points.

- **Front-Load Information-Carrying Words**: Put the distinguishing noun or verb first, not throat-clearing preambles.
  - *Bad*: `"How to configure your custom domain settings"` (first 2 words: `How to` — zero information scent).
  - *Good*: `"Custom domain setup: DNS and SSL rules"` (first 2 words: `Custom domain` — immediate scent).
- **Inverted Pyramid**: In modals, banners, and help articles, lead with the conclusion or required action in sentence 1; put supporting rationale in sentence 2; defer edge-case details behind progressive disclosure.
- **Active Voice**: Prefer `[Actor] + [Action] + [Object]` ("We sent a verification code to your email") over passive voice ("A verification code has been sent") except when passive voice prevents blaming the user ("The file couldn't be uploaded because it exceeds 25 MB" instead of "You uploaded a file that is too large").
- **Parallel Grammar**: Every item in a navigation bar, checklist, pricing tier, or feature grid MUST share the same grammatical form (all imperative verbs, or all noun phrases—never mixed).
  - *Non-parallel (Bad)*: `Export reports`, `Managing team roles`, `SSO security`.
  - *Parallel (Good)*: `Export reports`, `Manage team roles`, `Configure SSO security`.

---

## 6. Internationalization (i18n) & Localization (L10n) Engineering Rules

UI copy is never finished until it survives localization without layout breakage, grammatical corruption, or untranslatable idioms.

### 6.1 String Expansion Ratios (W3C Internationalization Standard)

English is unusually compact. When designing buttons, tabs, table headers, and narrow mobile cards, budget horizontal space according to source English string length:

| English Source Length | Target Expansion Buffer (DE, FR, ES, PT, IT, RU) | Typical Overflow Failure |
| :--- | :--- | :--- |
| **1–10 characters** (e.g., `Save`, `Edit`, `View`) | **+100% to +200%** (e.g., `Save` -> German `Speichern` = +125%; `Views` -> French `Affichages` = +100%) | Fixed-width pill buttons and tab bars truncate or wrap mid-word. |
| **11–20 characters** (e.g., `Billing settings`) | **+60% to +80%** | Sidebar navigation items clip behind `overflow: hidden`. |
| **21–50 characters** (e.g., short headings, form labels) | **+30% to +40%** (canonical industry baseline) | Inline form layouts collide with adjacent inputs. |
| **51+ characters** (e.g., helper text, error sentences) | **+20% to +30%** | Fixed-height toast notifications or tooltips clip bottom lines. |
| **CJK Languages (ZH, JA, KO)** | **-20% to -30% horizontal, +20% vertical** | Dense glyph heights require `line-height >= 1.5` and zero `text-transform: uppercase` assumptions. |

### 6.2 Never Concatenate Strings in Code

Word order varies across languages (SVO in English, SOV in Japanese/Korean, VSO in Arabic, inflected cases in German/Polish). Concatenating fragments breaks grammar irreversibly.

```ts
// BAD: Concatenation breaks word order and plural agreement in non-English locales
const msg = "Delete " + count + " " + (count === 1 ? "file" : "files") + " from " + folderName + "?";

// GOOD: Full parameterized ICU MessageFormat string
// Key: "files.delete_confirmation"
// en-US: "Delete {count, plural, one {# file} other {# files}} from {folderName}?"
// pl-PL: "Usunąć {count, plural, one {# plik} few {# pliki} many {# plików} other {# pliku}} z folderu {folderName}?"
```

### 6.3 ICU MessageFormat Contract (Plurals, Select, Numbers, Dates)

All dynamic UI strings MUST use **ICU MessageFormat** (supported by `formatjs` / `react-intl`, `i18next-icu`, Android `MessageFormat`, and iOS String Catalogs):
- **Plurals**: Always use `{count, plural, =0 {...} one {...} other {...}}`. Never hardcode binary `count === 1 ? singular : plural` because Arabic has 6 plural categories (`zero`, `one`, `two`, `few`, `many`, `other`) and Russian/Polish have 4.
- **Gender / Select**: Use `{role, select, admin {Administrator} member {Member} other {Guest}}` for grammatical agreement.
- **Locale-Aware Formatting**: Never hardcode `$`, `MM/DD/YYYY`, or `,` thousands separators inside copy strings. Format via `Intl.NumberFormat` and `Intl.DateTimeFormat`.
- **RTL (Right-to-Left) Readiness**: For Arabic and Hebrew, avoid directional copy references ("Click the button on the left", "See sidebar on the right"). Use structural references instead ("Select **Export** in the toolbar", "Open **Billing** in the navigation menu") and CSS Logical Properties (`margin-inline-start`, `padding-inline-end`).
- **Translator Context Comments**: Every i18n key MUST include a developer note explaining screen location, character budget, and placeholder types (e.g., `"Button in destructive modal; max 24 chars; {count} is integer >= 1"`).

---

## 7. Anti-Patterns & Failure Modes

| Anti-Pattern | Failure Mode in Production | Remediation |
| :--- | :--- | :--- |
| **Quirky Error Copy** ("Oopsie! Our hamsters tripped over a cable!") | Triggers anger and destroys trust during high-anxiety outages or failed payments (NN/g tone mismatch). | Lock Critical Errors and Billing states to Serious (5) + Matter-of-fact (4–5); state impact and exact recovery steps. |
| **Pronoun Whiplash** ("Manage *My* Profile" -> "Update *Your* Password" -> "View *User* Settings") | Breaks mental model of ownership and creates subtle cognitive friction across navigation. | Standardize on `Your` (second person) across all interactive controls, or `My` strictly in personal-workspace nav, and enforce via style linter. |
| **Throat-Clearing Prefaces** ("Please note that in order to proceed, you will need to...") | Buries the actionable keyword past the 11-character eye-tracking window; inflates FKGL above Grade 12. | Delete preambles. Start directly with the imperative verb or subject noun ("Verify your email to continue."). |
| **Idiom & Pun Leakage** ("Hit a home run", "Piece of cake", "Kill two birds") | Fails non-native English comprehension and breaks machine/human localization across global markets. | Replace cultural idioms with literal, concrete verbs ("Finish setup in 2 steps"). |
| **Hardcoded English Widths & Concatenation** | Overflows buttons in German/French (+35–125% expansion) and produces broken grammar in SOV/inflected languages. | Use flexible CSS layouts (`min-width`, `flex-wrap`), ICU MessageFormat full-sentence keys, and pseudo-localization testing (`[!! Ŝàvé çhàñgés !!]`) in CI. |
| **Unbounded Exclamation Inflation** ("Welcome! Let's get started! Awesome!") | Signals amateurism and cheapens real milestones; fails Calm/Expert voice calibration. | Cap exclamation points at 0 for routine UI and at most 1 for genuine user achievements. |
