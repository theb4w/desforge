# Adoption, Coverage & Design System Health Metrics

> **Canonical Sources:** Nathan Curtis (*Measuring Design Systems*), Omlet (*Component Analytics Methodology*), Figma Library Analytics API, W3C WCAG 2.2 AA, and Goodhart's Law (*"When a measure becomes a target, it ceases to be a good measure"*).

---

## 1. Measurement Philosophy: Telemetry Over Anecdotes

Design systems require sustained executive funding and engineering headcount. Without objective telemetry, leadership perceives the design system as an unquantifiable cost center, while core teams guess which components need investment.

Effective design system measurement adheres to three rules:

1. **Automated Collection Over Manual Audits**: Spreadsheets updated once a year are stale on arrival. Collect code adoption, token coverage, Figma detach rates, and version lag automatically via scheduled CI jobs and REST APIs.
2. **Paired Metrics (Volume + Quality)**: Never report an adoption volume metric in isolation. Always pair adoption rate with Figma detach rate, accessibility defect rate, and developer CSAT so teams cannot inflate numbers by shipping degraded UX.
3. **Actionable Thresholds**: Every metric MUST define **Healthy**, **Warning**, and **Critical** bands tied to a concrete operational response (not passive dashboard decoration).

---

## 2. The Six Core Quantitative Metric Families

### 2.1 Family 1: Code Adoption Rate & Component Coverage

Measures what proportion of rendered UI primitives in production applications come from the official Design System versus custom one-off or legacy equivalents.

**Formula:**

$$\text{Code Adoption Rate} = \frac{\text{DS Component Instances}}{\text{DS Component Instances} + \text{Custom Equivalent UI Instances}} \times 100\%$$

- **Important Denominator Discipline**: Exclude pure structural layout wrappers (`<div>`, `<span>`, `<section>`) and third-party business logic providers (`<QueryClientProvider>`, `<Router>`) from the denominator. Count only **UI primitive equivalents** (e.g., native `<button>`, `<input>`, `<select>`, custom `LegacyButton`, `OldModal`) alongside DS components (`@org/ds-react`).
- **Collection Tooling**: Static React/JSX/TSX AST scanner (Omlet CLI or custom `@babel/parser` / `ts-morph` CI job executed nightly across consumer repositories).
- **Thresholds**:
  - **Healthy (`>= 75%–85%` for mature systems)**: Core UI surface is standardized; remaining `15–25%` legitimately represents bespoke domain visualizations or brand experiments.
  - **Warning (`50%–74%`)**: Active migration underway or specific component gaps (e.g., missing `DataTable` or `DatePicker`) forcing local custom builds.
  - **Critical (`< 50%`)**: Severe adoption friction, outdated documentation, or missing core primitives. Audit the top 5 most-built custom components immediately.

### 2.2 Family 2: Design Token Coverage & Hardcoded Style Debt

Measures the share of visual CSS declarations bound to official W3C DTCG CSS custom properties (`var(--ds-*)`) relative to total governable style declarations (colors, typography, spacing, radii, shadows, z-index).

**Formula:**

$$\text{Token Coverage} = \frac{\text{Tokenized CSS Declarations}}{\text{Total Governable Style Declarations}} \times 100\%$$

- **Hardcoded Style Debt Count**: Absolute count of raw hex/rgb/hsl color literals, magic pixel spacing values, and raw `font-size` / `box-shadow` declarations tracked per repository over time (burn-down chart).
- **Collection Tooling**: Custom **Stylelint** plugin/rules running in CI (warning on legacy files, blocking new hardcoded literals in modified lines via `git diff` ratchet).
- **Thresholds**:
  - **Healthy (`>= 90%` token coverage; `0` net-new hardcoded literals per sprint)**: Dark mode, high-contrast mode, and rebranding work predictably with minimal QA regressions.
  - **Warning (`70%–89%`)**: Partial tokenization; dark mode and theme switches likely exhibit visual defects on legacy pages.
  - **Critical (`< 70%`)**: High rebrand and dark-mode maintenance cost; enforce a Stylelint ratchet on all new PRs and schedule targeted token-codemod sprints.

### 2.3 Family 3: Figma Library Adoption & Detach Rate

Measures whether designers use published DS Figma components intact or break them apart ("detach instance") to work around missing variants, rigid auto-layout constraints, or outdated visual styles.

**Formula:**

$$\text{Figma Detach Rate} = \frac{\text{Detached Component Instances}}{\text{Total Inserted Component Instances}} \times 100\%$$

- **Collection Tooling**: **Figma Library Analytics API** (Enterprise/Organization plan) polled weekly per library and aggregated by component family.
- **Thresholds**:
  - **Healthy (`< 5%` detach rate)**: Component props, slots, and auto-layout rules match real product design workflows.
  - **Warning (`5%–15%` detach rate)**: Investigate top-detached components via designer interviews; usually signals missing content slots, rigid padding, or undocumented responsive variants.
  - **Critical (`> 15%` detach rate)**: Severe API/Figma mismatch. Halt new feature work on that component and run a root-cause critique with the top 3 detaching squads.

### 2.4 Family 4: Feature Delivery Velocity & Engineering ROI

Translates design system usage into concrete engineering and business outcomes while explicitly documenting assumptions to avoid inflated vanity ROI claims.

**Core Sub-Metrics:**
1. **Median UI PR Cycle Time**: Median elapsed hours from UI feature branch open (or spec-ready) to merge, segmented by high-DS-adoption repos (`>= 80%`) vs. low-DS-adoption repos (`< 50%`).
2. **Duplicate Component Reduction Count**: Net reduction in redundant custom implementations of the same primitive (e.g., consolidating 7 bespoke date pickers into 1 governed `@org/ds-react` component).
3. **Conservative Engineering Hours Saved Model**:

$$\text{Annual Hours Saved} = \sum_{c \in \text{Components}} \left( N_{\text{teams}}(c) - 1 \right) \times \left( H_{\text{build}}(c) + H_{\text{a11y+maint}}(c) \right) \times F_{\text{confidence}}$$

- Where:
  - $N_{\text{teams}}(c)$ = number of distinct product teams consuming component $c$ (must be `>= 2`; first team's cost is offset by Core DS build cost).
  - $H_{\text{build}}(c)$ = conservative baseline engineering + design hours to build component $c$ from scratch (e.g., `16h` for a simple primitive like `Badge`, `80h` for an accessible `Combobox` or `Dialog`).
  - $H_{\text{a11y+maint}}(c)$ = annual maintenance, cross-browser, and WCAG remediation hours avoided per team (typically `20%` of $H_{\text{build}}$ per year).
  - $F_{\text{confidence}}$ = conservative discount factor (`0.60–0.75`) accounting for integration, upgrade, and learning-curve overhead.
- **Transparency Rule**: Always present the **Net ROI** by subtracting total Core DS team annual operating hours from Gross Hours Saved, and publish the exact assumptions table alongside the headline number.

### 2.5 Family 5: Accessibility Quality & Regression Rate

Measures whether the design system genuinely elevates product accessibility and prevents WCAG 2.2 AA regressions from reaching production.

**Core Sub-Metrics:**
1. **Shipped Critical/Serious A11y Defects per Release**: Count of WCAG 2.2 Level A/AA critical or serious violations detected post-release via automated `axe-core` monitors or manual assistive-technology audits.
   - **Healthy**: `0` critical/serious defects shipped per release.
   - **Warning**: `1–2` serious defects detected post-release (requires immediate patch + regression test).
   - **Critical**: `>= 1` critical blocker (keyboard trap, inaccessible checkout/auth control) or `>= 3` serious defects.
2. **Accessibility Remediation MTTR**: Mean Time to Resolve reported accessibility bugs in Core DS packages (Healthy: `<= 3` business days for critical, `<= 10` business days for serious).
3. **Component WCAG 2.2 AA Audit Coverage**: Percentage of `stable` components with a verified manual keyboard + screen-reader audit completed within the last 12 months (Target: `100%`).

### 2.6 Family 6: Ecosystem Health & Support Operations

Measures whether the design system is responsive, trustworthy, and frictionless to adopt and upgrade.

| Metric | Formula / Definition | Healthy | Warning | Critical |
| :--- | :--- | :---: | :---: | :---: |
| **SemVer Major Version Lag** | `%` of active consumer apps running the latest MAJOR version within `90` days of release | `>= 80%` | `50%–79%` | `< 50%` |
| **RFC Triage & Review SLA** | Median business days from RFC submission to initial triage / Gate review decision | `<= 2d` triage / `<= 5d` review | `3–5d` triage / `6–10d` review | `> 5d` triage / `> 10d` review |
| **Docs Search Zero-Result Rate** | `(Zero-Result Searches / Total Portal Searches) * 100%` | `< 5%` | `5%–12%` | `> 12%` |
| **Consumer CSAT / NPS** | Quarterly 3-question survey to Designers & Engineers (`1–5` satisfaction scale; `%` rating `4` or `5`) | `>= 80%` CSAT (`NPS >= +40`) | `65%–79%` CSAT (`NPS +10 to +39`) | `< 65%` CSAT (`NPS < +10`) |
| **Support Channel Resolution Time** | Median hours to first actionable Core DS response in `#design-system-help` | `<= 4` business hours | `4–16` business hours | `> 16` business hours |

---

## 3. Concrete Instrumentation Blueprints

### 3.1 React/JSX AST Code Adoption Scanner (TypeScript / `ts-morph`)

Deploy this deterministic Node/TypeScript scanner in a nightly GitHub Action across consumer repositories to emit machine-readable JSON telemetry without relying on flaky regex matching:

```typescript
import { Project, SyntaxKind } from 'ts-morph';

interface AdoptionReport {
  repo: string;
  dsInstances: number;
  customEquivalentInstances: number;
  adoptionRatePct: number;
  byComponent: Record<string, number>;
  topCustomEquivalents: Record<string, number>;
}

const DS_PACKAGES = new Set(['@org/ds-react', '@org/ds-icons']);
const NATIVE_UI_EQUIVALENTS = new Set(['button', 'input', 'select', 'textarea', 'dialog']);

export function scanRepositoryAdoption(tsConfigPath: string, repo: string): AdoptionReport {
  const project = new Project({ tsConfigFilePath: tsConfigPath });
  const byComponent: Record<string, number> = {};
  const topCustomEquivalents: Record<string, number> = {};
  let dsInstances = 0;
  let customEquivalentInstances = 0;

  for (const sourceFile of project.getSourceFiles('src/**/*.{ts,tsx}')) {
    if (sourceFile.getFilePath().includes('.test.') || sourceFile.getFilePath().includes('.stories.')) {
      continue;
    }

    // Track local identifiers imported from official DS packages
    const dsLocalNames = new Map<string, string>();
    for (const decl of sourceFile.getImportDeclarations()) {
      const moduleName = decl.getModuleSpecifierValue();
      if (!DS_PACKAGES.has(moduleName)) continue;
      for (const named of decl.getNamedImports()) {
        const canonical = named.getName();
        const local = named.getAliasNode()?.getText() ?? canonical;
        dsLocalNames.set(local, canonical);
      }
    }

    // Walk both JSX opening elements and self-closing elements
    const jsxElements = [
      ...sourceFile.getDescendantsOfKind(SyntaxKind.JsxOpeningElement),
      ...sourceFile.getDescendantsOfKind(SyntaxKind.JsxSelfClosingElement),
    ];

    for (const el of jsxElements) {
      const tagName = el.getTagNameNode().getText();

      if (dsLocalNames.has(tagName)) {
        const canonical = dsLocalNames.get(tagName)!;
        dsInstances += 1;
        byComponent[canonical] = (byComponent[canonical] ?? 0) + 1;
      } else if (
        NATIVE_UI_EQUIVALENTS.has(tagName) ||
        /^(Legacy|Custom|Old)(Button|Input|Modal|Select|Dialog|Card|Badge)$/.test(tagName)
      ) {
        customEquivalentInstances += 1;
        topCustomEquivalents[tagName] = (topCustomEquivalents[tagName] ?? 0) + 1;
      }
    }
  }

  const denominator = dsInstances + customEquivalentInstances;
  const adoptionRatePct = denominator === 0 ? 100 : Number(((dsInstances / denominator) * 100).toFixed(2));

  return {
    repo,
    dsInstances,
    customEquivalentInstances,
    adoptionRatePct,
    byComponent,
    topCustomEquivalents,
  };
}
```

### 3.2 Stylelint Hardcoded Style Debt Enforcement Config

Enforce Design Token Coverage in CI using Stylelint so every new PR maintains `100%` token compliance on added lines while legacy files burn down incrementally:

```javascript
// stylelint.config.mjs
export default {
  rules: {
    // Forbid raw hex colors anywhere outside generated token bundles
    'color-no-hex': [
      true,
      {
        message: 'Use a Tier 2 semantic color token (e.g., var(--ds-color-surface-primary)) instead of raw hex.',
      },
    ],
    // Forbid raw rgb/hsl/oklch literals in consumer stylesheets
    'function-disallowed-list': [
      ['rgb', 'rgba', 'hsl', 'hsla', 'oklch'],
      {
        message: 'Use a W3C DTCG CSS custom property (var(--ds-color-*)) instead of raw color functions.',
      },
    ],
    // Require var(--ds-*) tokens for governable visual properties
    'declaration-property-value-allowed-list': [
      {
        '/^(color|background-color|border-color|fill|stroke)$/': [
          '/^var\\(--ds-/',
          'transparent',
          'currentColor',
          'inherit',
        ],
        'box-shadow': ['/^var\\(--ds-elevation-/', 'none'],
        'border-radius': ['/^var\\(--ds-radius-/', '0', '50%', '9999px'],
        'z-index': ['/^var\\(--ds-z-/', '0', 'auto'],
      },
      {
        message: 'Visual property must bind to an approved --ds-* design token.',
      },
    ],
  },
  ignoreFiles: ['**/generated/**/*.css', '**/tokens/**/*.css'],
};
```

---

## 4. Goodhart's Law Countermeasures

**Goodhart's Law** warns that *"when a measure becomes a target, it ceases to be a good measure."* Design system metrics are notoriously vulnerable to organizational gaming when executives tie adoption percentages directly to quarterly OKRs or team bonuses.

| Metric | How Teams Game It (Perverse Incentive) | Structural Countermeasure |
| :--- | :--- | :--- |
| **Code Adoption Rate (`%`)** | Engineers wrap custom unstyled `<div>` elements inside a hollow `<DsBox>` component or import `<Button>` and override every style via `!important` / inline `style={{}}` to hit an `85%` OKR. | Track **Style Override Density** (count of `className`/`style` overrides on DS components) and **Token Coverage** alongside adoption; exclude generic layout boxes from adoption numerators. |
| **Figma Detach Rate (`< 5%`)** | Designers avoid detaching DS components by drawing completely unlinked raw rectangles from scratch instead of inserting the library component at all. | Always pair **Detach Rate** with **Figma Library Insertion Volume** and **Design-to-Code Parity Audits**; treat `0%` detach with falling insertion volume as a red alert. |
| **SemVer Version Lag** | Core DS stops shipping needed architectural improvements (freezing on `v2.x` forever) so `100%` of apps appear "on latest major." | Pair Version Lag with **Consumer CSAT**, **Open RFC Backlog Age**, and **Accessibility Defect Rate** so stagnation is visible. |
| **Engineering Hours Saved** | Core team inflates $H_{\text{build}}$ estimates (`200h` per button) and counts every rendered instance instead of unique consuming teams, producing comical "$40M saved" claims that destroy executive trust. | Apply the conservative team-count formula in Section 2.4 with an explicit `0.60–0.75` confidence discount and publish Net ROI after subtracting Core DS operating cost. |
| **Zero A11y CI Violations** | Teams add `eslint-disable` / `axe.configure({ rules: [{ id: 'color-contrast', enabled: false }] })` to force green builds. | Prohibit `axe` rule suppressions via code-owner review on test configs and require quarterly manual assistive-technology audits on top customer journeys. |

---

## 5. Anti-Patterns & Failure Modes

| Failure Mode | Symptom | Root Cause | Remediation |
| :--- | :--- | :--- | :--- |
| **Chasing `100%` Adoption** | Core DS bloats with bespoke one-off marketing banners and single-squad widgets; release velocity collapses. | Leadership mistakes `100%` adoption for maturity instead of targeting the optimal `75–85%` core ceiling. | Explicitly charter `15–25%` of UI surface as deliberate product-local innovation space; celebrate healthy `80%` adoption with `< 5%` detach rate. |
| **Vanity Counting (`npm downloads`)** | Dashboard shows "500,000 weekly downloads" while product teams complain the DS is unusable. | CI runners reinstalling `node_modules` inflate npm download counts with zero signal on actual UI usage. | Retire npm download counters; measure AST-parsed JSX component instances in production source trees. |
| **Weaponized Team Leaderboards** | Product teams resent the DS team and hide legacy repos from telemetry scanners. | Adoption dashboards are used punitively in leadership reviews rather than diagnostically. | Frame telemetry as a **Core DS backlog prioritization tool**: low adoption on a squad highlights where the DS lacks needed components or codemods, not where the squad failed. |
| **Unmeasured Migration Tail** | Core DS maintains `v2`, `v3`, and `v4` simultaneously for years, exhausting team capacity. | No SemVer Version Lag tracking and no codemod support for major upgrades. | Publish a live Version Lag tracker across all consumer apps, ship automated codemods with every major release, and dedicate 15% of Core DS capacity to assisted migrations for high-value apps. |
| **Survey Fatigue & Zero Follow-Through** | Quarterly CSAT response rate drops below `15%`; engineers stop leaving candid feedback. | Long 30-question surveys whose results never produce visible roadmap changes. | Limit surveys to **3 questions** (`< 90` seconds to complete) and publish a `"You Said -> We Built"` summary within 2 weeks of every survey cycle. |
