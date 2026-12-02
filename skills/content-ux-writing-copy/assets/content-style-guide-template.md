# Brand Content, Voice & Tone Style Guide Template

> **Product / Brand**: `<Product Name>`  
> **Owner**: Content Design & Design Systems Team  
> **Version**: `1.0.0`  
> **Target Reading Level**: Consumer UI `FKGL 6.0–8.0` | Technical / Developer UI `FKGL 8.0–10.0`  
> **Supported Locales**: `en-US` (source), `<es-ES>`, `<pt-BR>`, `<de-DE>`, `<fr-FR>`, `<ja-JP>`

---

## 1. Brand Voice Profile (Constant)

### 1.1 NN/g Four-Dimension Quantitative Calibration (1–5 Scale)

| Dimension | Pole A (`1`) | Pole B (`5`) | Target Score | Lexical Enforcement Rule |
| :--- | :--- | :--- | :-: | :--- |
| **Funny vs. Serious** | Playful / Humorous | Strictly Serious | `4` | Zero jokes in errors, billing, security, or destructive dialogs; light warmth allowed in milestones. |
| **Formal vs. Casual** | Highly Formal | Colloquial / Slang | `3` | Use natural contractions (`don't`, `you'll`, `can't`); forbid slang, jargon, and bureaucratic filler. |
| **Respectful vs. Irreverent** | Deferential | Provocative | `2` | Treat user time as scarce; state facts plainly without condescension or snark. |
| **Enthusiastic vs. Matter-of-fact** | High-Energy | Strictly Objective | `4` | Evidence over hype; `0` exclamation points in routine UI, maximum `1` in major milestones. |

### 1.2 Voice Attributes ("We Are X, Never Y")

| Attribute | Guardrail ("Never Y") | Do (Ship This) | Don't (Reject This) |
| :--- | :--- | :--- | :--- |
| **Direct** | Never blunt or robotic | `Enter a 16-digit card number.` | `Invalid input. Retry.` |
| **Expert** | Never jargon-heavy | `Sign-in expired. Start again to refresh your session.` | `OAuth2 PKCE state entropy mismatch.` |
| **Calm** | Never alarmist | `Your draft is saved locally. Retry syncing when online.` | `CRITICAL ERROR!! Sync failed!!` |
| **Transparent** | Never evasive | `Renews at $29/month on May 14. Cancel in 1 click.` | `Continue to unlock full access.` |

---

## 2. 9-State Emotional Tone Matrix (Adaptive)

| Product State | Tone Inflection | Mandatory Structural Pattern | Approved Reference Example |
| :--- | :--- | :--- | :--- |
| **1. Success / Milestone** | Warm, grounded | Confirm exact outcome + next logical action | `Deploy live (v2.14.0). All 12 checks passed in 38 s.` |
| **2. Critical System Error** | Serious (5), Objective (5) | State data safety + plain cause + immediate recovery | `Changes couldn't sync. Your edits are safe in this tab—retry or download a backup.` |
| **3. Inline Validation Error** | Calm (4), Direct (3) | What happened + why + exact fix (zero blaming) | `Password must include at least 12 characters and 1 number.` |
| **4. Latency / Wait State** | Calm (4), Transparent (2) | Active step + time estimate + background option | `Indexing 14,820 records (step 2 of 3, ~45 s left). Safe to leave this page.` |
| **5. Empty / First-Use State** | Encouraging (2), Clear (3) | Purpose + benefit + single `[Verb] + [Object]` CTA | `No webhooks yet. Stream real-time events to your backend. [Create webhook]` |
| **6. Onboarding Setup** | Encouraging (2), Direct (3) | Step count + time estimate + why we ask | `Step 1 of 3 (~2 min): Connect GitHub (read-only) to preview pull requests.` |
| **7. Billing / Payment Failure** | Serious (5), Respectful (2) | Exact amount/invoice + grace period + clear fix | `Invoice #4082 ($49.00) was declined by your bank. Workspace stays active until May 18.` |
| **8. Destructive Confirmation** | Serious (5), Objective (5) | Exact object count + irreversibility + matching verbs | `Permanently delete 3 API keys? Apps will lose access immediately. [Delete 3 keys] [Keep keys]` |
| **9. Security / Privacy Consent** | Serious (4–5), Transparent (2) | Benefit + data scope + revocation + equal Accept/Reject | `Allow camera to scan ID? Images delete after verification. [Allow camera] [Upload photo]` |

---

## 3. Grammar, Mechanics & Scannability Rules

- **Capitalization**: Use **Sentence case** everywhere (`Billing settings`, `Create API key`, `Export CSV`). Reserve Title Case strictly for proper nouns and official product names.
- **Punctuation**:
  - Use the Oxford (serial) comma (`labels, helpers, and inline errors`).
  - Omit terminal periods on buttons, labels, table headers, navigation items, and single-clause bullets; use periods on full multi-sentence body copy and inline errors.
  - Never stack punctuation (`!!`, `?!`).
- **Active Voice & Front-Loading**: Place the primary keyword in the first 2 words (~11 characters). Use active voice unless passive voice prevents blaming the user.
- **Parallelism**: All sibling items in menus, pricing comparisons, and checklists MUST share identical grammatical structure (all imperative verbs or all noun phrases).
- **Numbers & Dates**: Use numerals for all UI counts (`3 files`, `14-day trial`, `42.3 ms`). Format currencies, dates, and thousands separators exclusively through `Intl.NumberFormat` and `Intl.DateTimeFormat`.

---

## 4. Domain Terminology & Word List

| Preferred Term | Avoid | Scope / Rationale |
| :--- | :--- | :--- |
| `Sign in` / `Sign out` | `Log in` / `Login` (as verb) | Consistent verb phrase across web and mobile auth flows. |
| `Select` | `Click` / `Tap` | Device-agnostic across mouse, touch, keyboard, and voice control. |
| `Workspace` | `Account` / `Org` / `Tenant` | Single canonical noun for the top-level billing and team container. |
| `Delete` (permanent) / `Remove` (detach) | `Erase` / `Kill` / `Nuke` | Distinguishes irreversible destruction from revoking membership. |

---

## 5. Internationalization (i18n) & Localization Contract

1. **Zero String Concatenation**: Every dynamic sentence MUST be a single parameterized **ICU MessageFormat** key.
2. **Plural & Select Rules**: Use `{count, plural, =0 {...} one {...} other {...}}` and `{role, select, ...}`—never binary ternary pluralization in code.
3. **Expansion Budgets**: Reserve `+100%` width on short buttons (`<= 10 chars`), `+30–40%` on labels/headings (`21–50 chars`), and `line-height >= 1.5` for CJK locales.
4. **RTL Safety**: Avoid spatial directions (`on the left`, `top right`) in copy; reference named landmarks (`in the toolbar`, `in the navigation menu`) and use CSS Logical Properties.
5. **Translator Metadata**: Every key in the message catalog MUST document screen surface, max character budget, and placeholder variable types.
