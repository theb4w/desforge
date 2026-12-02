# Storybook CSF3, UI Component Testing Pyramid & NPM Distribution Engineering

> **Scope:** Production engineering manual for documenting UI components in Storybook Component Story Format 3 (CSF3), enforcing a four-layer automated testing pyramid, and packaging tree-shakeable, multi-theme component libraries for NPM distribution.

---

## 1. Technical Catalog with Storybook CSF3

Storybook CSF3 turns every component story into an executable specification: a typed TypeScript module that simultaneously powers interactive documentation, automated accessibility checks, DOM interaction tests, and visual regression snapshots.

### 1.1 Strict TypeScript `Meta` and `StoryObj` Configuration

Every component story file (`*.stories.tsx`) MUST declare `satisfies Meta<typeof Component>` rather than a loose object cast. `satisfies` preserves literal inference for `args` while validating every prop against the component's TypeScript contract, ensuring `args` drift breaks CI type-checking immediately.

```tsx
import type { Meta, StoryObj } from '@storybook/react';
import { fn } from '@storybook/test';
import { Button } from './Button';

const meta = {
  title: 'Primitives/Button',
  component: Button,
  tags: ['autodocs'],
  parameters: {
    layout: 'centered',
    docs: {
      description: {
        component:
          'Triggers an immediate action or submits a form. Consumes Tier 3 `--ds-button-*` tokens and enforces WCAG 2.2 AA contrast and focus-visible rings.',
      },
    },
    a11y: {
      config: {
        rules: [
          { id: 'color-contrast', enabled: true },
          { id: 'button-name', enabled: true },
          { id: 'target-size', enabled: true },
        ],
      },
      options: {
        runOnly: {
          type: 'tag',
          values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice'],
        },
      },
    },
  },
  argTypes: {
    variant: {
      control: 'select',
      options: ['primary', 'secondary', 'ghost', 'destructive'],
      description: 'Semantic visual emphasis mapped to Tier 2 action tokens.',
      table: {
        category: 'Appearance',
        defaultValue: { summary: 'primary' },
      },
    },
    size: {
      control: 'inline-radio',
      options: ['sm', 'md', 'lg'],
      description: 'Control height and padding scale; coarse pointers expand hit area to >= 44px.',
      table: {
        category: 'Appearance',
        defaultValue: { summary: 'md' },
      },
    },
    loading: {
      control: 'boolean',
      description: 'Replaces label visually with a spinner while preserving button width and blocking clicks.',
      table: { category: 'State', defaultValue: { summary: 'false' } },
    },
    softDisabled: {
      control: 'boolean',
      description: 'Sets aria-disabled="true" and blocks activation while preserving keyboard focusability.',
      table: { category: 'State', defaultValue: { summary: 'false' } },
    },
    onClick: {
      action: 'clicked',
      table: { category: 'Events' },
    },
  },
  args: {
    children: 'Save changes',
    variant: 'primary',
    size: 'md',
    onClick: fn(),
  },
} satisfies Meta<typeof Button>;

export default meta;
type Story = StoryObj<typeof meta>;
```

### 1.2 Global Preview Decorators: Theme, Density, Direction (RTL), and Viewport Matrices

A component is not verified until it renders cleanly across every supported design-system axis. Configure `.storybook/preview.tsx` with toolbar `globalTypes` and a root decorator that applies `data-theme`, `data-density`, and `dir` attributes directly to the preview container so CSS Custom Properties cascade identically to production.

```tsx
// .storybook/preview.tsx
import React, { useEffect } from 'react';
import type { Preview } from '@storybook/react';
import '../dist/css/tokens.css';
import '../dist/css/tokens.dark.css';

const preview: Preview = {
  globalTypes: {
    theme: {
      description: 'Color theme mode',
      toolbar: {
        title: 'Theme',
        icon: 'paintbrush',
        items: [
          { value: 'light', title: 'Light' },
          { value: 'dark', title: 'Dark' },
          { value: 'high-contrast', title: 'High Contrast' },
        ],
        dynamicTitle: true,
      },
    },
    density: {
      description: 'Spacing density mode',
      toolbar: {
        title: 'Density',
        icon: 'component',
        items: [
          { value: 'compact', title: 'Compact' },
          { value: 'comfortable', title: 'Comfortable' },
          { value: 'spacious', title: 'Spacious' },
        ],
        dynamicTitle: true,
      },
    },
    direction: {
      description: 'Text reading direction',
      toolbar: {
        title: 'Direction',
        icon: 'globe',
        items: [
          { value: 'ltr', title: 'LTR' },
          { value: 'rtl', title: 'RTL' },
        ],
        dynamicTitle: true,
      },
    },
  },
  initialGlobals: {
    theme: 'light',
    density: 'comfortable',
    direction: 'ltr',
  },
  parameters: {
    viewport: {
      viewports: {
        mobileSm: { name: 'Mobile 360px', styles: { width: '360px', height: '800px' } },
        mobileLg: { name: 'Mobile 430px', styles: { width: '430px', height: '932px' } },
        tablet: { name: 'Tablet 768px', styles: { width: '768px', height: '1024px' } },
        desktop: { name: 'Desktop 1280px', styles: { width: '1280px', height: '800px' } },
      },
    },
    controls: {
      matchers: {
        color: /(background|color)$/i,
        date: /Date$/i,
      },
    },
  },
  decorators: [
    (Story, context) => {
      const { theme, density, direction } = context.globals;

      useEffect(() => {
        document.documentElement.setAttribute('data-theme', theme);
        document.documentElement.setAttribute('data-density', density);
        document.documentElement.setAttribute('dir', direction);
      }, [theme, density, direction]);

      return (
        <div
          data-theme={theme}
          data-density={density}
          dir={direction}
          style={{
            backgroundColor: 'var(--ds-surface-canvas)',
            color: 'var(--ds-text-primary)',
            padding: 'var(--ds-layout-inset-lg)',
          }}
        >
          <Story />
        </div>
      );
    },
  ],
};

export default preview;
```

### 1.3 Interactive `play` Functions (`@storybook/test`)

Storybook `play` functions run inside a real browser DOM via `@storybook/test-runner` (Playwright under the hood) or `@storybook/experimental-addon-test` (Vitest Browser Mode). Use `play` functions to assert keyboard traversal (`Tab`, `Enter`, `Space`, `Escape`), focus management, ARIA state transitions, and event guards.

```tsx
import { expect, fn, userEvent, within } from '@storybook/test';

export const KeyboardAndStateContract: Story = {
  args: {
    children: 'Publish release',
    onClick: fn(),
  },
  play: async ({ args, canvasElement, step }) => {
    const canvas = within(canvasElement);
    const button = canvas.getByRole('button', { name: 'Publish release' });

    await step('Focus via keyboard Tab and activate with Enter and Space', async () => {
      await userEvent.tab();
      await expect(button).toHaveFocus();

      await userEvent.keyboard('{Enter}');
      await expect(args.onClick).toHaveBeenCalledTimes(1);

      await userEvent.keyboard(' ');
      await expect(args.onClick).toHaveBeenCalledTimes(2);
    });

    await step('Verify accessible attributes at rest', async () => {
      await expect(button).toHaveAttribute('type', 'button');
      await expect(button).not.toHaveAttribute('aria-disabled', 'true');
      await expect(button).not.toHaveAttribute('aria-busy', 'true');
    });
  },
};
```

### 1.4 Live Accessibility Auditing with `@storybook/addon-a11y` in CI

Configure `@storybook/test-runner` with `axe-playwright` so every single story in the catalog is audited automatically on pull requests and CI fails on any `serious` or `critical` WCAG 2.2 violation.

```ts
// .storybook/test-runner.ts
import type { TestRunnerConfig } from '@storybook/test-runner';
import { getStoryContext } from '@storybook/test-runner';
import { checkA11y, configureAxe, injectAxe } from 'axe-playwright';

const config: TestRunnerConfig = {
  async preVisit(page) {
    await injectAxe(page);
  },
  async postVisit(page, context) {
    const storyContext = await getStoryContext(page, context);
    if (storyContext.parameters?.a11y?.disable) {
      return;
    }

    await configureAxe(page, {
      rules: storyContext.parameters?.a11y?.config?.rules ?? [],
    });

    await checkA11y(
      page,
      '#storybook-root',
      {
        detailedReport: true,
        detailedReportOptions: { html: true },
        axeOptions: storyContext.parameters?.a11y?.options,
      },
      true,
      'v2',
      { includedImpacts: ['critical', 'serious'] }
    );
  },
};

export default config;
```

---

## 2. UI Component Testing Pyramid (4 Layers & CI Thresholds)

A resilient design system balances execution speed with browser fidelity across four distinct test layers. Skipping lower layers creates slow, flaky pipelines; skipping upper layers ships broken focus rings, clipped text, and contrast regressions.

| Layer | Runner / Tooling | Target Under Test | Execution Budget | Mandatory CI Gate |
| :--- | :--- | :--- | :--- | :--- |
| **1. Unit Tests** | Vitest | Pure state reducers, token resolvers, keyboard index math, ID generators | `< 2s` per package | `>= 90%` branch coverage on pure logic modules |
| **2. Component Integration** | Vitest + React Testing Library + `@testing-library/user-event` | Rendered DOM, ARIA state transitions, event handlers, ref forwarding, form integration | `< 15s` per package | `100%` of public props, variants, and keyboard paths covered |
| **3. Automated Accessibility** | `vitest-axe` + `@axe-core/playwright` | WCAG 2.2 A/AA rule compliance across light, dark, hover, focus, error, and open-overlay states | `< 30s` per package | `0` critical or serious violations; manual keyboard/SR sign-off on PR |
| **4. Visual Regression** | Chromatic or Playwright `toHaveScreenshot` | Pixel-level layout, typography, elevation, RTL, high-contrast, and responsive breakpoints | `< 90s` in CI | `<= 0.1%` pixel diff threshold; explicit human approval for intentional visual changes |

### 2.1 Layer 1 — Unit Tests (Pure Logic & Hooks)

Test state machines, roving-tabindex index calculations, and token-resolution utilities without DOM overhead.

```ts
// src/utils/rovingIndex.test.ts
import { describe, expect, it } from 'vitest';
import { getNextEnabledIndex } from './rovingIndex';

describe('getNextEnabledIndex', () => {
  it('skips disabled items and wraps around cleanly', () => {
    const disabled = [false, true, true, false];
    expect(getNextEnabledIndex({ current: 0, delta: 1, disabled, loop: true })).toBe(3);
    expect(getNextEnabledIndex({ current: 3, delta: 1, disabled, loop: true })).toBe(0);
    expect(getNextEnabledIndex({ current: 0, delta: -1, disabled, loop: true })).toBe(3);
  });

  it('clamps at boundaries when loop is false', () => {
    const disabled = [false, false, true];
    expect(getNextEnabledIndex({ current: 1, delta: 1, disabled, loop: false })).toBe(1);
    expect(getNextEnabledIndex({ current: 0, delta: -1, disabled, loop: false })).toBe(0);
  });
});
```

### 2.2 Layer 2 — Component Integration Tests (Testing Library)

Enforce strict user-centric query priority: **`getByRole` > `getByLabelText` > `getByPlaceholderText` > `getByText` > `getByDisplayValue`**. Use `getByTestId` ONLY as a last resort when no accessible role or text exists. Assert observable behavior and ARIA contracts—NEVER assert CSS module class hashes or React internal state.

```tsx
// src/components/Button/Button.test.tsx
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { describe, expect, it, vi } from 'vitest';
import { Button } from './Button';

describe('Button', () => {
  it('invokes onClick on pointer click and keyboard Enter/Space', async () => {
    const user = userEvent.setup();
    const handleClick = vi.fn();

    render(<Button onClick={handleClick}>Confirm transfer</Button>);
    const button = screen.getByRole('button', { name: 'Confirm transfer' });

    await user.click(button);
    await user.keyboard('{Enter}');
    await user.keyboard(' ');

    expect(handleClick).toHaveBeenCalledTimes(3);
  });

  it('remains keyboard focusable in softDisabled mode while blocking activation', async () => {
    const user = userEvent.setup();
    const handleClick = vi.fn();

    render(
      <Button softDisabled onClick={handleClick}>
        Delete workspace
      </Button>
    );

    const button = screen.getByRole('button', { name: 'Delete workspace' });
    await user.tab();
    expect(button).toHaveFocus();
    expect(button).toHaveAttribute('aria-disabled', 'true');

    await user.click(button);
    await user.keyboard('{Enter}');
    expect(handleClick).not.toHaveBeenCalled();
  });

  it('announces loading state via polite live region and blocks double-submit', async () => {
    const user = userEvent.setup();
    const handleClick = vi.fn();

    render(
      <Button loading loadingText="Saving invoice" onClick={handleClick}>
        Save invoice
      </Button>
    );

    const button = screen.getByRole('button');
    expect(button).toHaveAttribute('aria-busy', 'true');
    expect(button).toHaveAttribute('aria-disabled', 'true');
    expect(screen.getByRole('status')).toHaveTextContent('Saving invoice');

    await user.click(button);
    expect(handleClick).not.toHaveBeenCalled();
  });
});
```

### 2.3 Layer 3 — Automated Accessibility Tests (`vitest-axe` & `@axe-core/playwright`)

Automated `axe-core` rules deterministically catch **approximately 30% to 57% of WCAG defects** (missing accessible names, broken ARIA parent-child relationships, duplicate IDs, insufficient contrast on solid fills). They **cannot** verify logical focus order across complex dialogs, meaningful alt text, screen-reader phrasing clarity, or keyboard traps in custom widgets. Therefore:

1. Run `vitest-axe` inside component tests for fast feedback on markup and ARIA contracts.
2. Run `@axe-core/playwright` in a real browser across **light mode, dark mode, hover, focus-visible, validation error, and open-dialog/popover states** (jsdom does not compute real CSS styles or contrast ratios).
3. Require a manual keyboard + screen-reader verification checklist (NVDA/VoiceOver) before promoting any new interactive primitive to stable.

```ts
// tests/a11y/button.a11y.spec.ts
import { expect, test } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

const THEMES = ['light', 'dark', 'high-contrast'] as const;

for (const theme of THEMES) {
  test(`Button passes WCAG 2.2 AA axe audit in ${theme} theme`, async ({ page }) => {
    await page.goto(
      `/iframe.html?id=primitives-button--primary&globals=theme:${theme}`
    );

    const button = page.getByRole('button');
    await button.focus();

    const results = await new AxeBuilder({ page })
      .include('#storybook-root')
      .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'])
      .analyze();

    expect(results.violations).toEqual([]);
  });
}
```

### 2.4 Layer 4 — Visual Regression Tests (Playwright `toHaveScreenshot` / Chromatic)

Eliminate snapshot flakiness by waiting for `document.fonts.ready`, disabling CSS animations (`animations: 'disabled'`), pinning the browser Docker image version in CI, and capturing deterministic multi-theme and multi-breakpoint matrices.

```ts
// tests/visual/button.visual.spec.ts
import { expect, test } from '@playwright/test';

const MATRIX = [
  { theme: 'light', viewport: { width: 1280, height: 720 } },
  { theme: 'dark', viewport: { width: 1280, height: 720 } },
  { theme: 'light', viewport: { width: 360, height: 640 } },
] as const;

for (const { theme, viewport } of MATRIX) {
  test(`Button visual matrix (${theme} @ ${viewport.width}px)`, async ({ page }) => {
    await page.setViewportSize(viewport);
    await page.goto(
      `/iframe.html?id=primitives-button--sizes&globals=theme:${theme}`
    );
    await page.evaluate(() => document.fonts.ready);

    await expect(page.locator('#storybook-root')).toHaveScreenshot(
      `button-sizes-${theme}-${viewport.width}.png`,
      {
        animations: 'disabled',
        maxDiffPixelRatio: 0.001,
      }
    );
  });
}
```

---

## 3. NPM Packaging & Library Distribution Engineering

Publishing a design system as an NPM package requires strict module boundaries so consuming applications inherit zero duplicate React instances, minimal JavaScript payloads, and predictable CSS cascade order.

### 3.1 Production `package.json` Blueprint

Key engineering guarantees in this manifest:
- `"type": "module"` defaults `.js` files to native ESM while `.cjs` files serve legacy CommonJS consumers.
- Granular `"exports"` map exposes per-component subpath entrypoints (`@desforge/ui/button`) and explicit stylesheet entrypoints (`@desforge/ui/tokens.css`, `@desforge/ui/styles.css`), preventing deep-import breakage.
- `"sideEffects": ["*.css"]` tells Vite, Rollup, esbuild, and Webpack that every JS module is pure and safe to tree-shake while preserving CSS imports.
- `react` and `react-dom` live exclusively in `peerDependencies` (and `devDependencies` for local testing), never in `dependencies`.

```json
{
  "name": "@desforge/ui",
  "version": "1.0.0",
  "description": "Accessible, tokenized React UI component primitives for desforge.",
  "license": "MIT",
  "type": "module",
  "sideEffects": ["*.css"],
  "files": ["dist", "README.md", "LICENSE"],
  "main": "./dist/index.cjs",
  "module": "./dist/index.js",
  "types": "./dist/index.d.ts",
  "exports": {
    ".": {
      "types": "./dist/index.d.ts",
      "import": "./dist/index.js",
      "require": "./dist/index.cjs"
    },
    "./button": {
      "types": "./dist/components/Button/index.d.ts",
      "import": "./dist/components/Button/index.js",
      "require": "./dist/components/Button/index.cjs"
    },
    "./tokens.css": "./dist/css/tokens.css",
    "./tokens.dark.css": "./dist/css/tokens.dark.css",
    "./tailwind.theme.css": "./dist/css/tailwind.theme.css",
    "./styles.css": "./dist/styles.css",
    "./package.json": "./package.json"
  },
  "peerDependencies": {
    "react": ">=18.2.0 <20.0.0",
    "react-dom": ">=18.2.0 <20.0.0"
  },
  "devDependencies": {
    "@changesets/cli": "^2.27.10",
    "@size-limit/preset-small-lib": "^11.1.6",
    "react": "^19.0.0",
    "react-dom": "^19.0.0",
    "size-limit": "^11.1.6",
    "tsup": "^8.3.5",
    "typescript": "^5.7.2",
    "vitest": "^2.1.8"
  },
  "scripts": {
    "build": "tsup",
    "typecheck": "tsc --noEmit",
    "test": "vitest run",
    "size": "size-limit",
    "release": "changeset publish --provenance"
  },
  "publishConfig": {
    "access": "public",
    "provenance": true
  }
}
```

### 3.2 Dual ESM + CJS Build Configuration (`tsup.config.ts`)

Generate `.js` (ESM), `.cjs` (CommonJS), `.d.ts`, and `.d.ts.map` (enabling "Go to Definition" straight into source declarations in consumer IDEs) while externalizing `react` and `react-dom`.

```ts
// tsup.config.ts
import { defineConfig } from 'tsup';

export default defineConfig({
  entry: {
    index: 'src/index.ts',
    'components/Button/index': 'src/components/Button/index.ts',
  },
  format: ['esm', 'cjs'],
  dts: {
    compilerOptions: {
      declarationMap: true,
    },
  },
  sourcemap: true,
  clean: true,
  treeshake: true,
  splitting: true,
  external: ['react', 'react-dom'],
  outExtension({ format }) {
    return {
      js: format === 'esm' ? '.js' : '.cjs',
    };
  },
});
```

### 3.3 `peerDependencies` vs. `dependencies` Discipline

| Dependency Category | Correct Placement | Failure Mode If Misplaced |
| :--- | :--- | :--- |
| Framework runtimes (`react`, `react-dom`) | `peerDependencies` | Bundling or hoisting two copies of React triggers `Invalid hook call` crashes at runtime. |
| Shared context providers (`@desforge/theme`) | `peerDependencies` | Duplicate React Context instances prevent theme or toast providers from communicating with leaf components. |
| Small pure utilities (`clsx`, `@floating-ui/dom`) | `dependencies` | Placing internal helpers in `peerDependencies` forces every consumer to manage internal library versions. |
| Build, test, and Storybook tooling | `devDependencies` | Bloats consumer `node_modules` and introduces transitive security advisories. |

### 3.4 CSS Bundling Strategies & INP Performance

Runtime CSS-in-JS libraries (Emotion, styled-components) serialize styles on the main thread during React render and inject `<style>` tags synchronously, degrading **Interaction to Next Paint (INP)** on complex dashboards and incompatible with React Server Components without client wrappers. Standardize on zero-runtime CSS extraction:

1. **CSS Modules + Layer 2/3 CSS Custom Properties (Recommended Default):** Zero runtime overhead, deterministic class scoping, native `:focus-visible` and `@media (forced-colors: active)` support, and instant theme switching via `[data-theme="dark"]` without re-rendering React trees. Wrap component styles inside `@layer desforge.components` so consumer utility overrides remain predictable.
2. **Tailwind CSS v4 `@theme` Preset Export:** Ship `dist/css/tailwind.theme.css` generated by Style Dictionary so Tailwind consumers write `@import "@desforge/ui/tailwind.theme.css";` and immediately gain semantic utilities (`bg-action-primary-bg`, `text-text-primary`, `rounded-control`) backed by live CSS variables.
3. **Zero-Runtime Build-Time CSS Extraction (Vanilla Extract / Panda CSS):** Acceptable alternative when strict TypeScript style authoring is required, provided output compiles to static `.css` files with zero client-side style injection.

### 3.5 Bundle Size Budgets, Tree-Shake Verification & Provenance Publishing

Enforce hard byte budgets in CI using `size-limit` so an accidental barrel-file import or unshaken icon pack cannot silently bloat consumer bundles.

```json
// .size-limit.json
[
  {
    "name": "Button subpath (ESM, min+gzip)",
    "path": "dist/components/Button/index.js",
    "import": "{ Button }",
    "limit": "2 KB"
  },
  {
    "name": "Core primitives bundle (ESM, min+gzip)",
    "path": "dist/index.js",
    "limit": "15 KB"
  },
  {
    "name": "Compiled design tokens CSS (min+gzip)",
    "path": "dist/css/tokens.css",
    "limit": "4 KB"
  }
]
```

**SemVer & Supply-Chain Provenance Release Pipeline:**
- Manage version bumps and changelogs with **Changesets** (`npx changeset`) enforcing strict Semantic Versioning (`MAJOR` for breaking prop/token removals, `MINOR` for additive variants/components, `PATCH` for bug and a11y fixes).
- Publish exclusively from hardened GitHub Actions OIDC runners using `npm publish --provenance --access public` so every package tarball carries a cryptographically verifiable Sigstore build attestation linked to the exact source commit.

---

## 4. Anti-Patterns & Failure Modes

| Failure Mode | Root Cause | Measurable Symptom | Corrective Engineering Pattern |
| :--- | :--- | :--- | :--- |
| **Brittle Implementation-Detail Tests** | Querying by `.className`, `querySelector`, or asserting internal React hooks/state | Refactoring CSS Modules or internal state breaks 40+ tests even though user behavior is unchanged | Query exclusively via Testing Library accessible roles (`getByRole`, `getByLabelText`) and assert ARIA/DOM outcomes |
| **False Confidence from `axe-core` Alone** | Treating `0 axe violations` in jsdom as full WCAG 2.2 compliance | Unfocusable custom menus, keyboard traps, and contrast failures on CSS variables slip into production | Pair `vitest-axe` with real-browser `@axe-core/playwright` across all themes plus a mandatory manual keyboard/SR gate |
| **Flaky Visual Regression Snapshots** | Capturing screenshots before web fonts load or mid-CSS transition | Random 1–3% pixel diffs force engineers to ignore or disable visual CI checks | Await `document.fonts.ready`, pass `animations: 'disabled'`, and pin browser versions in CI containers |
| **Barrel-File Tree-Shaking Collapse** | Missing `"sideEffects": ["*.css"]` or top-level module side effects inside `src/index.ts` | Importing `{ Button }` pulls the entire 80 KB icon/chart library into the consumer's entry chunk | Declare `"sideEffects": ["*.css"]`, provide per-component `"exports"` subpaths, and gate with `size-limit` |
| **Duplicate React Runtime Crash** | Listing `react` in `dependencies` instead of `peerDependencies` | Consuming apps throw `Invalid hook call` or lose `ThemeProvider` context values | Keep `react` and `react-dom` strictly in `peerDependencies` and externalize them in `tsup`/`rollup` |
| **Runtime CSS-in-JS INP Degradation** | Dynamic style injection on every pointer/keyboard state change | INP spikes above 200 ms on dense tables and forms; SSR hydration mismatches | Compile static CSS Modules + CSS Custom Properties (`@layer desforge.components`) with zero runtime style injection |
