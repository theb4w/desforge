# Documentation Portal Architecture

> **Canonical Sources:** Daniele Procida (*Diátaxis Documentation Framework*), Nathan Curtis (*EightShapes Design Systems*), Brad Frost (*Atomic Design*), Alla Kholmatova (*Design Systems*), W3C Design Tokens Community Group (DTCG), and W3C WAI-ARIA Authoring Practices Guide (APG).

---

## 1. Strategic Purpose: Documentation as Product Infrastructure

A design system's documentation portal is not an archival wiki; it is the **primary user interface of the design system product**. When documentation drifts out of sync with production code or Figma libraries, consumers lose trust within weeks, revert to inspecting `node_modules` directly, or fork custom one-off components.

A resilient documentation portal satisfies three architectural invariants:

1. **Task-Oriented Information Architecture**: Engineers debugging a prop signature, designers verifying token intent, and new hires onboarding onto the system have fundamentally different cognitive needs. Mixing tutorials, API references, and architectural philosophy onto a single page guarantees that none of these audiences can find answers quickly.
2. **Single Source of Truth (SSOT)**: Every volatile technical fact—TypeScript prop interfaces, default values, W3C DTCG token bindings, interactive states, and release versions—MUST be extracted or live-rendered directly from the compiled code and token artifacts during CI builds. Humans author *guidance, rationale, and constraints*; automation authors *API tables, token matrices, and live examples*.
3. **Cross-Disciplinary Parity**: Designers, frontend engineers, mobile engineers, content strategists, and accessibility specialists read the same portal. Component pages must bridge visual anatomy, behavioral semantics, microcopy rules, and code APIs without siloing disciplines into separate tools.

---

## 2. Portal Information Architecture Mapped to the Diátaxis Framework

The **Diátaxis Framework** partitions technical documentation along two orthogonal axes: **Acquisition vs. Application** (studying vs. working) and **Practical vs. Theoretical** (action vs. cognition). Every top-level section of a design system portal MUST explicitly declare its Diátaxis quadrant so authors maintain strict structural discipline.

### 2.1 The Four Diátaxis Quadrants in a Design System

| Diátaxis Quadrant | Audience Mode | Purpose in a Design System | Writing Style & Rules |
| :--- | :--- | :--- | :--- |
| **Tutorials** (Learning-Oriented) | Studying / Practical | Take a brand-new engineer or designer from zero to their first shipped screen using the DS in under 20 minutes. | Step-by-step, deterministic, zero branching choices, guaranteed working outcome. Never dump full API tables here. |
| **How-To Guides** (Task-Oriented) | Working / Practical | Solve a concrete real-world problem (e.g., migrating from v2 to v3, adding a dark-mode brand theme, submitting a component RFC). | Goal-driven, assumes baseline DS competence, concise imperative steps, links out to Reference for full option lists. |
| **Reference** (Information-Oriented) | Working / Theoretical | Provide complete, austere, accurate lookup specifications for tokens, component APIs, keyboard maps, and icons. | Strictly structured, auto-generated wherever possible, zero narrative fluff, consistent schema across every entry. |
| **Explanation** (Understanding-Oriented) | Studying / Theoretical | Clarify *why* the system makes specific trade-offs (e.g., OKLCH perceptual color math, 3-tier token DAG rationale, Hybrid governance model). | Discursive, comparative, cites research/standards, explores design principles and architectural constraints. |

### 2.2 Full-Portal Navigation Map Across All 8 Design System Layers

| Portal Top-Level Section | Mapped DS Layer(s) | Primary Diátaxis Quadrant(s) | Required Sub-Pages & Artifacts |
| :--- | :--- | :--- | :--- |
| **1. Get Started** | Cross-Layer Onboarding | **Tutorials** + **How-To Guides** | Designer Quickstart (Figma library activation & variables); Engineer Quickstart (install, theme provider, CSS import, first screen); Sandbox starter template. |
| **2. Foundations** | Layer 1 (Identity) & Layer 2 (Visual Foundations) | **Explanation** + **Reference** | Brand Principles; Typography & Modular Scale (live fluid preview); Color System (OKLCH scales, contrast pairs); Spacing Grid & Breakpoints; Elevation, Borders & Motion Curves. |
| **3. Design Tokens** | Layer 3 (Design Tokens) | **Reference** + **How-To Guides** | Interactive Token Explorer (searchable Tier 1/2/3 table generated from W3C DTCG JSON); Multi-Theme & Mode Switching Guide (Light, Dark, High-Contrast, Density); Style Dictionary Build Guide. |
| **4. Brand Assets** | Layer 4 (Brand Assets) | **Reference** + **How-To Guides** | Logo Construction & Clearspace Specs; Searchable Icon Library (copy SVG / JSX import, stroke specs); Illustration & DataViz Rules; Photography & Sound/Haptics Guidelines. |
| **5. Components** | Layer 5 (Interaction) & Layer 6 (UI Components) | **Reference** (10-Section Standard) | Categorized component catalog (Actions, Inputs, Navigation, Feedback, Data Display, Overlays, Layout) with stability badges, live playgrounds, and auto-generated APIs. |
| **6. Patterns & Templates** | Layer 5 (IA & Patterns) | **How-To Guides** + **Explanation** | Multi-component recipes: Authentication Flows, Complex Forms & Validation, Search & Filtering, Empty/Loading/Error Screen States, Settings & Data Tables. |
| **7. Content & Voice** | Layer 1 (Voice & Copy) | **Explanation** + **Reference** | Brand Voice & Tone Matrix; Grammar & Mechanics; Microcopy Standards (buttons, errors, confirmations, empty states); Inclusive Language & Internationalization (i18n) Glossary. |
| **8. Accessibility** | Layer 7 (Quality & A11y) | **Explanation** + **How-To Guides** + **Reference** | WCAG 2.2 AA Compliance Commitment; Keyboard & Focus Management Guide; Screen-Reader Testing Checklist (NVDA, VoiceOver, JAWS); Color Contrast & Reduced Motion Specs. |
| **9. Governance & Contributing** | Layer 8 (Governance) | **How-To Guides** + **Explanation** | Operating Model & RACI; System-Fit Decision Tree; How to Submit an RFC; 3-Gate PR Review Checklist; Office Hours & Support Channels; Adoption Telemetry Dashboard. |
| **10. Releases & Migration** | Layer 8 (Operations) | **Reference** + **How-To Guides** | Versioned Changelog (Keep a Changelog format); Deprecation Schedule & Sunset Calendar; Major-Version Upgrade Guides & Codemod CLI Reference. |

---

## 3. The Canonical 10-Section Component Documentation Standard

Every component in the design system portal MUST follow a uniform 10-section page contract. Predictable structure reduces visual search time (Hick's Law and spatial memory) so engineers and designers always know exactly where to look for a keyboard binding, token mapping, or prop constraint.

### Section 1: Overview, Stability Lifecycle Badge & Install Import
- **Required Artifacts**:
  - One-sentence functional summary stating the component's user-facing job (never tautological: write *"Triggers an immediate action or state change within the current view"*, never *"Button is a button component"*).
  - **Stability Lifecycle Badge** rendered from `package.json` / component metadata manifest:
    - `alpha`: Experimental API, breaking changes permitted in minor/patch releases, not approved for production customer flows.
    - `beta`: Feature-complete and a11y-verified; undergoing multi-team pilot; minor API refinements possible before `1.0` promotion.
    - `stable`: Production-ready, governed by strict 3D SemVer 2.0.0, full WCAG 2.2 AA sign-off, Figma parity verified.
    - `deprecated`: Scheduled for removal; MUST render a prominent top banner linking directly to the replacement component, sunset date, and automated codemod.
  - Copyable package install command, exact ESM import path (`import { Button } from '@org/ds-react';`), Figma component deep-link, Storybook story link, and GitHub source link.
- **Automated Source**: Component manifest (`component.meta.json`) + `package.json` version.

### Section 2: Visual Anatomy Diagram & Named Slot Contract
- **Required Artifacts**:
  - Numbered callout diagram (SVG generated or maintained alongside the component) mapping every structural part (e.g., `1. Root Container`, `2. Leading Icon Slot`, `3. Label Text`, `4. Trailing Counter/Badge`, `5. Focus Ring`).
  - **Slot Contract Table** listing each numbered part, its HTML element or ARIA role, whether it is required or optional, allowed child types, and truncation/overflow behavior.
- **Automated Source**: Versioned SVG diagram in repo + TypeScript slot prop definitions.

### Section 3: Usage Guidelines (When to Use / When NOT to Use)
- **Required Artifacts**:
  - Two-column decision matrix: **When to Use** (concrete user tasks and contexts) paired with **When NOT to Use** (explicit anti-cases with clickable links to the correct sibling alternative).
  - Example: For `Button`, *"Do NOT use for navigating to another route or external URL—use `Link` instead so browser history, middle-click, and screen-reader link lists work natively."*
- **Automated Source**: Authored in MDX by Design + Engineering owners during RFC Gate 1.

### Section 4: Visual Do's & Don'ts
- **Required Artifacts**:
  - Paired, side-by-side live-rendered visual cards (never static blurry screenshots) showing a green **Do** example alongside a red **Don't** example.
  - Every card MUST state a **specific, verifiable rule citation** (e.g., *"Do: Keep primary actions to one per viewport region to prevent decision paralysis."* / *"Don't: Stack two primary filled buttons side by side in a dialog footer."*).
  - Accessible iconography (`CheckCircle` + `Do` text label; `XCircle` + `Don't` text label) so meaning never relies on red/green color alone (WCAG 1.4.1).
- **Automated Source**: Live React/Web Component stories embedded via MDX.

### Section 5: Interactive States & Variants Matrix
- **Required Artifacts**:
  - Interactive live matrix rendering all applicable component variants (e.g., `primary`, `secondary`, `ghost`, `destructive`) and sizes (`sm`, `md`, `lg`) across all **10 canonical interaction states**:
    1. `default` (resting)
    2. `hover`
    3. `focus-visible` (keyboard focus indicator meeting WCAG 2.4.11 / 2.4.13)
    4. `active` (pressed)
    5. `disabled` (non-interactive or `aria-disabled`)
    6. `loading` / `busy` (`aria-busy="true"` with layout-stable spinner)
    7. `selected` / `checked` / `pressed` (toggle/selection state)
    8. `invalid` / `error` (validation failure with icon + message)
    9. `read-only` (focusable, copyable, non-editable for inputs)
    10. `skeleton` (initial async placeholder preserving bounding box)
  - Mode switcher toggle embedded directly in the matrix header allowing instant inspection across **Light Mode**, **Dark Mode**, and **High-Contrast / Forced Colors Mode** (`forced-colors: active` emulation).
- **Automated Source**: Storybook CSF3 matrix story embedded live in the portal.

### Section 6: Accessibility & Keyboard Interaction Table
- **Required Artifacts**:
  - **WCAG 2.2 AA Mapping**: Explicit list of verified criteria (e.g., 1.4.3 Contrast, 1.4.11 Non-text Contrast, 2.1.1 Keyboard, 2.4.7 Focus Visible, 2.5.8 Target Size Minimum `>= 24x24px`).
  - **WAI-ARIA Role, States & Properties Table**: Exact `role`, `aria-*` attributes, when they toggle, and whether the component manages them internally or requires consumer input (e.g., `aria-label` required on icon-only buttons).
  - **Keyboard Interaction Map**: Table mapping `Tab`, `Shift+Tab`, `Enter`, `Space`, `Escape`, `ArrowUp/Down/Left/Right`, `Home`, and `End` to exact focus and state outcomes.
  - **Screen-Reader Announcement Specification**: Verbatim expected announcements in VoiceOver (macOS/iOS) and NVDA (Windows) for resting, focused, toggled, loading, and error states.
- **Automated Source**: Verified by `axe-core` CI tests and Playwright keyboard E2E specs linked from the page.

### Section 7: Design Tokens Binding Table
- **Required Artifacts**:
  - Complete table displaying every Tier 3 component token consumed by the component, its Tier 2 semantic alias, its resolved Tier 1 primitive value (in Light and Dark modes), and the CSS property it governs.
  - Example row: `--ds-button-primary-bg` -> `{color.action.primary.default}` -> `oklch(0.55 0.22 260)` (Light) / `oklch(0.68 0.19 260)` (Dark) -> `background-color`.
- **Automated Source**: **100% auto-generated** at docs build time by parsing W3C DTCG `.tokens.json` files (`component.tokens.json` -> `semantic.tokens.json` -> `primitives.tokens.json`). Manual editing is forbidden.

### Section 8: Live Interactive Code Playground & TypeScript Props API Table
- **Required Artifacts**:
  - Interactive live playground with editable JSX/HTML code, live theme/density toggles, and one-click copy + "Open in StackBlitz/CodeSandbox" reproduction link.
  - **TypeScript Props API Table**: Prop name, exact TypeScript type union, required/optional flag, default value, deprecation status, and concise description.
  - Forwarded `ref` target element type and native HTML attribute inheritance note (e.g., `extends React.ComponentPropsWithoutRef<'button'>`).
- **Automated Source**: **100% auto-extracted** via `react-docgen-typescript` (or `custom-elements-manifest` for Web Components) during CI build.

### Section 9: Content & UX Writing Microcopy Guidelines
- **Required Artifacts**:
  - Structural copy rules: grammatical form (e.g., imperative `Verb + Noun` for action buttons), capitalization standard (sentence case), and punctuation rules (no trailing periods on button labels or short hints).
  - **Character & Line Budgets**: Recommended and hard-maximum character counts (e.g., button label `<= 20 chars` / `1–3 words`; error message `<= 120 chars` stating what happened and how to fix it).
  - **Internationalization (i18n) & Localization**: Text-expansion tolerance (`+35%` for German/Portuguese/French), RTL mirroring behavior for directional icons, and dynamic pluralization rules.
- **Automated Source**: Co-authored with Content Design; validated via pseudo-localization stories in Storybook.

### Section 10: Related Components, Migration Notes & Component Changelog
- **Required Artifacts**:
  - **Related Components**: Cross-links to parent containers, child primitives, and sibling alternatives with a one-line differentiator for each.
  - **Migration Notes**: Active codemods or prop mapping tables if the component changed in the last two major releases.
  - **Component-Scoped Changelog**: Filtered reverse-chronological feed showing version, date, SemVer impact tag (`MAJOR` / `MINOR` / `PATCH`), and change summary specific to this component.
- **Automated Source**: Filtered automatically from the monorepo `CHANGELOG.md` / Changesets JSON metadata during portal build.

---

## 4. Single-Source-of-Truth Documentation Automation CI Pipeline

Manual documentation decays on the day it is published. Prevent Figma-vs-Code-vs-Docs drift by treating the documentation portal as a **compiled artifact of the design system monorepo**.

### 4.1 Automated Extraction & Build Architecture

```text
+-----------------------+     +-------------------------+     +----------------------+
|  W3C DTCG JSON Files  |     |  Component Source (.tsx)|     |  Storybook CSF3      |
|  (Tier 1 / 2 / 3)     |     |  + JSDoc + component.   |     |  Stories + Playwright|
|                       |     |    meta.json            |     |  A11y Specs          |
+-----------+-----------+     +------------+------------+     +----------+-----------+
            |                              |                             |
            v                              v                             v
+-----------+-----------+     +------------+------------+     +----------+-----------+
|  Token Table Generator|     |  react-docgen-typescript|     |  Live Embed Builder  |
|  -> generated/tokens/ |     |  -> generated/api/      |     |  -> interactive      |
|     *.json            |     |     *.api.json          |     |     playgrounds      |
+-----------+-----------+     +------------+------------+     +----------+-----------+
            \                              |                            /
             +-----------------------------+---------------------------+
                                           |
                                           v
                        +------------------+------------------+
                        |  Docs Portal Build (Astro / Next /  |
                        |  Docusaurus + MDX + Pagefind Search)|
                        +------------------+------------------+
                                           |
                                           v
                        +------------------+------------------+
                        |  CI Verification Gates:             |
                        |  1. Zero broken internal/Figma links|
                        |  2. All MDX code blocks type-check  |
                        |  3. 10-Section schema completeness  |
                        |  4. Lighthouse a11y score == 100    |
                        +-------------------------------------+
```

### 4.2 Mandatory CI Documentation Drift Gates

Every pull request that modifies `packages/components/*` or `packages/tokens/*` MUST run five automated documentation checks before merge:

| CI Check | Tooling Pattern | Failure Condition |
| :--- | :--- | :--- |
| **1. API & Token Freshness Check** | Run `pnpm docs:extract` and `git diff --exit-code docs/generated/` | Fails if a developer added/renamed a prop or token without regenerating portal artifacts (or if extraction runs solely at build time, fails on missing JSDoc descriptions). |
| **2. Live Snippet Type-Checking** | Extract fenced `tsx` code blocks from `.mdx` docs and run `tsc --noEmit` against workspace packages | Fails immediately if a docs usage example references a removed prop, invalid variant union, or outdated import path. |
| **3. 10-Section Schema Linter** | Custom Node/remark AST linter checking every `stable` component `.mdx` file | Fails if any of the 10 canonical headings is missing, empty, or lacks a stability badge and keyboard interaction table. |
| **4. Broken Link & Figma Parity Check** | `lychee` or `linkinator` on built static HTML + Figma REST API node-ID ping | Fails on any `404` internal anchor, broken migration guide link, or deleted Figma component frame. |
| **5. Portal Accessibility Gate** | `@axe-core/playwright` across built portal pages (Light & Dark modes) | Fails on any critical or serious WCAG 2.2 AA violation on the docs site itself—a design system portal with broken contrast or keyboard traps destroys credibility. |

### 4.3 Search & Discoverability Architecture

Documentation portals fail when engineers cannot find a component because they search by a synonym (e.g., searching `"dropdown"` when the component is named `Select` or `Combobox`, or searching `"toast"` when it is named `Snackbar`).

- **Synonym Frontmatter Metadata**: Every component doc MUST declare an `aliases` array in frontmatter (e.g., `aliases: ["dropdown", "picker", "menu select"]`) indexed by Algolia DocSearch or Pagefind.
- **Zero-Result Query Logging**: Capture anonymized search queries that return `0` results (cookieless telemetry) and review the top 10 zero-result terms monthly to add synonyms, redirect pages, or identify missing components.
- **Versioned Docs Snapshots**: Publish immutable static deployments per major version (`v2.ds.internal`, `v3.ds.internal`) so product teams mid-migration can reference their currently installed API while reading the v3 upgrade guide.

---

## 5. Anti-Patterns & Failure Modes

| Failure Mode | Symptom in Consumer Teams | Root Cause | Remediation |
| :--- | :--- | :--- | :--- |
| **Static Screenshot Rot** | Portal visuals do not match rendered production components; designers and devs argue over which is correct. | Docs pages embed manual PNG exports from Figma instead of live-rendered components. | Replace all visual previews, Do/Don't cards, and state matrices with live Storybook CSF3 or MDX-rendered components compiled against the workspace package. |
| **Mixed-Quadrant Mega-Pages** | New engineers cannot finish setup; senior engineers scroll 3,000px past philosophy essays to find one prop type. | Tutorials, Explanation, How-To Guides, and API Reference are jammed onto a single page. | Split strictly along Diátaxis quadrants; keep Reference pages terse and tabular, linking out to Explanation pages for rationale. |
| **Undocumented "Secret Props"** | Engineers inspect `node_modules/*.d.ts` directly and rely on internal unstable props. | Props table is hand-maintained in Markdown and lags behind TypeScript source. | Auto-generate Section 8 via `react-docgen-typescript`; mark internal props `@internal` and strip them from public exports. |
| **The Empty Stub Graveyard** | Portal navigation contains 15 stub pages with empty headings; consumers assume the DS is abandoned. | Pages are added to primary navigation before components reach `alpha`/`beta`. | Publish a single centralized **Roadmap & Status Matrix** page; never add a component to primary sidebar navigation until it passes Gate 1–3 for at least `beta`. |
| **Inaccessible Docs Portal** | Screen-reader users cannot navigate code playgrounds; live examples trap keyboard focus. | Docs site uses unvetted third-party sandbox iframes and low-contrast syntax highlighting. | Enforce `axe-core` CI tests on the portal build, verify `Escape` exits code editors, and use WCAG AA syntax themes in both Light and Dark modes. |
| **Siloed Figma-Only Guidelines** | Engineers violate usage rules because guidelines live only as sticky notes inside Figma frames. | Design guidance is never ported to the unified portal. | Mandate that the documentation portal is the single canonical home for usage rules; Figma component descriptions link directly back to the portal URL. |
