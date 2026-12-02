# Design-to-Code Token Pipelines & Multi-Platform Compilation

## 1. End-to-End Source-of-Truth Contract

Design systems fracture when Figma and Git drift apart. A production Design-to-Code pipeline enforces **Git (`*.tokens.json`) as the single versioned Source of Truth** with an automated, PR-gated synchronization loop:

```text
[Figma Variables / Tokens Studio]
        │  Export W3C DTCG JSON -> Automated PR
        ▼
[Git Repo: assets/*.tokens.json]
        │  CI Gate 1: validate_dtcg_tokens.py (--check-tiers --strict-naming)
        │  CI Gate 2: check_color_contrast.py (Light + Dark WCAG AA/APCA)
        ▼
[Style Dictionary v4 (usesDtcg: true)]
        ├──> dist/css/tokens.css + tokens.dark.css   (Web CSS Custom Properties)
        ├──> dist/css/tailwind.theme.css             (Tailwind CSS v4 @theme)
        ├──> dist/scss/_tokens.scss                  (SCSS Variables & Maps)
        ├──> dist/ts/tokens.ts                       (TypeScript Strict Types)
        ├──> dist/ios/DesignTokens.swift             (iOS Swift / SwiftUI)
        └──> dist/android/DesignTokens.kt + .xml     (Android Compose / XML)
        │
        ▼
[SemVer Package Release + Automated Figma Sync-Back]
```

### Authoring Source Governance
- **Figma Variables**: Map Tier 1 Primitives to a `Primitives` Variable Collection (single mode), Tier 2 Semantic tokens to a `Semantic` Collection with explicit Modes (`Light`, `Dark`, `High Contrast`), and Tier 3 Component tokens to a `Components` Collection aliasing `Semantic` only. Restrict variable scoping in Figma (`FRAME_FILL`, `TEXT_FILL`, `STROKE_COLOR`) so designers cannot accidentally apply a text color to a background surface.
- **Tokens Studio / Git PR Workflow**: Designers push token changes to a feature branch (`tokens/update-brand-contrast`), which opens a GitHub/GitLab Pull Request. Direct commits to `main` are blocked. Engineers review the semantic diff and CI validation output before merging.
- **Bidirectional Sync Rule**: Automated sync-back to Figma runs **only after merge to `main`** so Figma never diverges from released production packages.

---

## 2. Build Engine: Style Dictionary v4 (Native DTCG)

**Style Dictionary v4** natively supports the W3C DTCG `$value` / `$type` / `$description` / `$extensions` format when `usesDtcg: true` is enabled in `assets/style-dictionary.config.mjs`.

Key v4 architectural features:
- **Native DTCG Parsing**: Eliminates custom pre-processors that previously converted `$value` -> `value`.
- **Reference Preservation (`outputReferences: true`)**: Emits `var(--ds-action-primary-bg)` instead of flattening to `#4f46e5`, keeping runtime theme switching intact.
- **Custom Formats & Filters**: Extract mode overrides from `$extensions["com.desforge.modes"]` into dedicated `[data-theme="dark"]` blocks and generate Tailwind v4 `@theme` mappings without duplicating source files.
- **Async ESM API**: Uses standard `.mjs` configuration and `await sd.buildAllPlatforms()`.

---

## 3. Concrete Compiled Target Outputs (All 6 Production Targets)

### Target 1: CSS Custom Properties (`tokens.css` + `tokens.dark.css`)
```css
/* dist/css/tokens.css */
:root {
  /* Tier 1 Primitives */
  --ds-color-neutral-0: #ffffff;
  --ds-color-neutral-900: #0f172a;
  --ds-color-neutral-950: #090d16;
  --ds-color-brand-400: #818cf8;
  --ds-color-brand-600: #4f46e5;
  --ds-radius-md: 0.5rem;

  /* Tier 2 Semantic (preserving references) */
  --ds-surface-canvas: var(--ds-color-neutral-0);
  --ds-text-primary: var(--ds-color-neutral-900);
  --ds-action-primary-bg: var(--ds-color-brand-600);
  --ds-shape-control: var(--ds-radius-md);

  /* Tier 3 Component (aliasing Tier 2 only) */
  --ds-button-primary-bg-default: var(--ds-action-primary-bg);
  --ds-button-radius: var(--ds-shape-control);
}

/* dist/css/tokens.dark.css */
[data-theme="dark"] {
  --ds-surface-canvas: var(--ds-color-neutral-950);
  --ds-text-primary: var(--ds-color-neutral-50);
  --ds-action-primary-bg: var(--ds-color-brand-400);
}
```

### Target 2: Tailwind CSS v4 `@theme` (`tailwind.theme.css`)
Tailwind CSS v4 replaces `tailwind.config.js` with CSS-first `@theme` directives. Map **only Tier 2 semantic tokens** into `@theme` so developers write `bg-surface-canvas text-text-primary rounded-control` instead of raw palette utilities:

```css
/* dist/css/tailwind.theme.css */
@import "tailwindcss";
@import "./tokens.css";
@import "./tokens.dark.css";

@theme {
  --color-surface-canvas: var(--ds-surface-canvas);
  --color-surface-elevated: var(--ds-surface-elevated);
  --color-text-primary: var(--ds-text-primary);
  --color-text-secondary: var(--ds-text-secondary);
  --color-border-default: var(--ds-border-default);
  --color-action-primary-bg: var(--ds-action-primary-bg);
  --color-action-primary-bg-hover: var(--ds-action-primary-bg-hover);
  --color-action-primary-fg: var(--ds-action-primary-fg);
  --spacing-layout-inset-md: var(--ds-layout-inset-md);
  --radius-control: var(--ds-shape-control);
  --radius-container: var(--ds-shape-container);
}
```

### Target 3: SCSS Variables & Maps (`_tokens.scss`)
For legacy Sass/SCSS codebases, emit SCSS variables backed by CSS custom properties so themes still switch dynamically at runtime, plus a Sass map for programmatic iteration:

```scss
// dist/scss/_tokens.scss
$ds-surface-canvas: var(--ds-surface-canvas, #ffffff);
$ds-text-primary: var(--ds-text-primary, #0f172a);
$ds-action-primary-bg: var(--ds-action-primary-bg, #4f46e5);
$ds-button-radius: var(--ds-button-radius, 0.5rem);

$ds-semantic-colors: (
  "surface-canvas": $ds-surface-canvas,
  "text-primary": $ds-text-primary,
  "action-primary-bg": $ds-action-primary-bg,
);

@function ds-color($key) {
  @if not map-has-key($ds-semantic-colors, $key) {
    @error "Unknown desforge semantic color token: #{$key}";
  }
  @return map-get($ds-semantic-colors, $key);
}
```

### Target 4: TypeScript Strict Types & Const Dictionary (`tokens.ts`)
Provides compile-time autocomplete and prevents typo-induced runtime CSS misses in CSS-in-JS, Canvas/WebGL charts, and Storybook controls:

```ts
// dist/ts/tokens.ts
export const tokens = {
  "surface.canvas": "var(--ds-surface-canvas)",
  "surface.elevated": "var(--ds-surface-elevated)",
  "text.primary": "var(--ds-text-primary)",
  "action.primary.bg": "var(--ds-action-primary-bg)",
  "button.primary.bg-default": "var(--ds-button-primary-bg-default)",
  "button.radius": "var(--ds-button-radius)",
} as const;

export type TokenKey = keyof typeof tokens;
export type TokenCssVar = (typeof tokens)[TokenKey];

export function tokenVar<K extends TokenKey>(key: K): (typeof tokens)[K] {
  return tokens[key];
}
```

### Target 5: iOS Swift / SwiftUI (`DesignTokens.swift`)
Maps semantic colors to adaptive `UIColor` / SwiftUI `Color` providers (supporting `UITraitCollection.userInterfaceStyle == .dark`), dimensions to `CGFloat`, and typography to `Font`:

```swift
// dist/ios/DesignTokens.swift
import SwiftUI
import UIKit

public enum DesignTokens {
    public enum ColorToken {
        public static let surfaceCanvas = Color(
            uiColor: UIColor { traits in
                traits.userInterfaceStyle == .dark
                    ? UIColor(red: 0.035, green: 0.051, blue: 0.086, alpha: 1.0) // #090d16
                    : UIColor(red: 1.000, green: 1.000, blue: 1.000, alpha: 1.0) // #ffffff
            }
        )
        public static let actionPrimaryBg = Color(
            uiColor: UIColor { traits in
                traits.userInterfaceStyle == .dark
                    ? UIColor(red: 0.506, green: 0.549, blue: 0.973, alpha: 1.0) // #818cf8
                    : UIColor(red: 0.310, green: 0.275, blue: 0.898, alpha: 1.0) // #4f46e5
            }
        )
    }

    public enum Dimension {
        public static let shapeControl: CGFloat = 8
        public static let layoutInsetMd: CGFloat = 16
        public static let sizeTouchMin: CGFloat = 44
    }

    public enum Typography {
        public static let labelMd: Font = .system(size: 14, weight: .semibold)
        public static let bodyMd: Font = .system(size: 16, weight: .regular)
    }
}
```

### Target 6: Android Jetpack Compose & XML (`DesignTokens.kt` + `tokens_colors.xml`)
```kotlin
// dist/android/DesignTokens.kt
package com.desforge.tokens

import androidx.compose.ui.graphics.Color
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

object DesignTokens {
    object LightColors {
        val surfaceCanvas = Color(0xFFFFFFFF)
        val textPrimary = Color(0xFF0F172A)
        val actionPrimaryBg = Color(0xFF4F46E5)
    }

    object DarkColors {
        val surfaceCanvas = Color(0xFF090D16)
        val textPrimary = Color(0xFFF8FAFC)
        val actionPrimaryBg = Color(0xFF818CF8)
    }

    object Dimensions {
        val shapeControl = 8.dp
        val layoutInsetMd = 16.dp
        val sizeTouchMin = 44.dp
        val fontSizeMd = 16.sp
    }
}
```

```xml
<!-- dist/android/values/tokens_colors.xml -->
<resources>
    <color name="ds_surface_canvas">#FFFFFFFF</color>
    <color name="ds_text_primary">#FF0F172A</color>
    <color name="ds_action_primary_bg">#FF4F46E5</color>
</resources>
```

---

## 4. CI/CD Pipeline Gates, Diffing & SemVer Automation

Every Pull Request modifying `*.tokens.json` MUST pass four automated CI gates before merge:

1. **Gate 1 — Deterministic Schema, Alias, Cycle & Tier DAG Gate**:
   ```bash
   python -B skills/design-tokens-architecture/scripts/validate_dtcg_tokens.py \
     skills/design-tokens-architecture/assets \
     --check-tiers --strict-naming --json
   ```
   Fails build immediately on invalid JSON, forbidden characters, unsupported `$type`, malformed composite schemas, broken `{aliases}`, circular references, or Tier 3 -> Tier 1 layer skipping.
2. **Gate 2 — Automated Contrast Verification Gate**:
   Resolve all paired foreground/background semantic tokens (in both Light and Dark modes) and assert WCAG 2.2 AA (`>= 4.5:1` normal text, `>= 3.0:1` UI components/large text) and APCA `Lc` floors using `skills/visual-foundations-semiotics/scripts/check_color_contrast.py`.
3. **Gate 3 — Breaking-Change Token Diffing**:
   Compare the compiled token key manifest against the previous git tag:
   - **MAJOR (`X.0.0`)**: Removing or renaming an existing public Tier 2/Tier 3 token without a `$deprecated` alias, or changing a token's `$type`.
   - **MINOR (`0.X.0`)**: Adding new tokens, new modes, or marking a token `$deprecated` while retaining its working alias.
   - **PATCH (`0.0.X`)**: Tuning a resolved value (for example, adjusting contrast lightness) or updating `$description` metadata without altering keys or types.
4. **Gate 4 — Multi-Platform Build & Artifact Publish**:
   Run Style Dictionary v4 to generate all 6 platform artifacts, execute TypeScript `tsc --noEmit` on `dist/ts/tokens.ts`, and publish versioned packages (`@desforge/tokens`, Swift Package, Maven artifact) via Changesets or semantic-release.

---

## 5. Anti-Patterns & Failure Modes

| Anti-Pattern | Failure Mode | Required Remediation |
| :--- | :--- | :--- |
| **Flattening `outputReferences: false` in CSS builds** | Hardcodes `#4f46e5` into every Tier 3 token, completely breaking `[data-theme="dark"]` cascade. | Always enable `outputReferences: true` for CSS Custom Properties. |
| **Hand-editing compiled `dist/tokens.css` or `DesignTokens.swift`** | Changes are silently wiped on the next Style Dictionary run and cause cross-platform drift. | Treat `dist/` as generated build artifacts; edit only `*.tokens.json` source files. |
| **Mapping Tier 1 primitives directly into Tailwind `@theme`** | Developers revert to `bg-brand-600` instead of `bg-action-primary-bg`, bypassing dark mode and semantic governance. | Expose ONLY Tier 2 semantic tokens in Tailwind v4 `@theme`. |
| **Deleting tokens without a `$deprecated` grace cycle** | Immediately breaks downstream consuming apps on upgrade. | Mark with `"$deprecated": "Use {new.token}. Removed in vX.0.0."` for at least one MINOR release before MAJOR removal. |
| **Skipping CI contrast validation on token PRs** | Subtle dark-mode palette tweaks silently introduce WCAG 2.2 AA regressions into production. | Enforce both `validate_dtcg_tokens.py` and `check_color_contrast.py` as required PR status checks. |
