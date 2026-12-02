# Changelog

All notable changes to the Design System are documented in this file.

The format follows [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/), extended with a dedicated **Accessibility** section for WCAG 2.2 AA traceability. This project adheres to **3-Dimensional Semantic Versioning (SemVer 2.0.0)** evaluated across **Code API**, **W3C DTCG Design Tokens**, and **Visual/Layout Behavior**.

---

## [Unreleased]

### Added
- `<Pending additive features queued for next minor release>`

---

## [<X.Y.Z>] - <YYYY-MM-DD>

> **Release Type:** `MAJOR` | `MINOR` | `PATCH`
> **Packages Published:** `@org/ds-tokens@<X.Y.Z>`, `@org/ds-react@<X.Y.Z>`, `@org/ds-icons@<X.Y.Z>`
> **Migration Guide & Codemod:** `https://ds.internal/releases/v<X>/migration` (required for `MAJOR` releases)

### Release Impact Summary

| Contract Dimension | Impact Level | Summary |
| :--- | :---: | :--- |
| **Code & TypeScript API** | `MAJOR` / `MINOR` / `PATCH` / `None` | `<Concise summary of public API changes>` |
| **W3C DTCG Design Tokens** | `MAJOR` / `MINOR` / `PATCH` / `None` | `<Concise summary of token additions, renames, or removals>` |
| **Visual & Layout Behavior** | `MAJOR` / `MINOR` / `PATCH` / `None` | `<Concise summary of bounding-box, spacing, or theme shifts>` |
| **Accessibility (WCAG 2.2 AA)** | `Improved` / `Fixed` / `Unchanged` | `<Concise summary of ARIA, keyboard, or contrast updates>` |

### Added
- **`@org/ds-react`**: Added `<ComponentName>` component (`beta`) with full keyboard navigation and Dark/High-Contrast support (`#PR-123`).
- **`@org/ds-tokens`**: Added Tier 2 semantic tokens `{color.surface.elevated}` and `{color.border.subtle}` with Dark Mode OKLCH overrides (`#PR-124`).

### Changed
- **[BREAKING] `@org/ds-react` (API)**: Renamed `Button` prop `intent="error"` to `variant="danger"` and `isDisabled` to `disabled` to align with native HTML semantics. Automated codemod available (`#PR-130`).
- **[BREAKING] `@org/ds-tokens` (Tokens)**: Renamed `{color.brand.primary}` to `{color.action.primary.default}` to enforce strict Tier 2 intent-based naming (`#PR-131`).
- **[BREAKING] `@org/ds-react` (Visual/Layout)**: Increased `Input` default `md` height from `36px` to `40px` to meet ergonomic touch-target guidance across responsive layouts (`#PR-132`).

### Deprecated
- **`@org/ds-react`**: Deprecated `Modal` prop `closeOnBackdropClick` in favor of `dismissible`. Scheduled for removal in `v<X+1>.0.0` (`<YYYY-MM-DD>`). Emits deduplicated dev-mode console warning (`#PR-135`).
- **`@org/ds-tokens`**: Marked `{spacing.gutter}` `$deprecated: true`; use `{layout.spacing.md}` instead. Scheduled for removal in `v<X+1>.0.0` (`#PR-136`).

### Removed
- **[BREAKING] `@org/ds-react`**: Removed `LegacyTooltip` (deprecated since `v<X-1>.0.0`; consumer telemetry confirmed `< 0.4%` remaining usage). Use `Tooltip` instead (`#PR-140`).

### Fixed
- **`@org/ds-react`**: Fixed `Dialog` scroll-lock jump on macOS Safari when body scrollbar gutter is hidden (`#PR-142`).
- **`@org/ds-tokens`**: Fixed Style Dictionary v4 CSS reference emission for nested composite `shadow` tokens (`#PR-143`).

### Security
- **`@org/ds-react`**: Sanitized SVG `href` attribute forwarding in `Icon` to prevent script-URI injection in user-supplied icon wrappers (`#PR-145`).

### Accessibility
- **`@org/ds-react`**: Restored visible `2px` focus outline on `Checkbox` and `Switch` under Windows Forced Colors Mode (`forced-colors: active`, WCAG 2.4.7 / 1.4.11) (`#PR-148`).
- **`@org/ds-tokens`**: Adjusted Dark Mode `{color.text.muted}` lightness from `L=0.62` to `L=0.68` to guarantee `>= 4.6:1` WCAG 2.2 AA contrast against `{color.surface.secondary}` (`#PR-149`).

---

## Consumer Upgrade Checklist (`v<X-1>.x` -> `v<X>.0.0`)

Execute these steps in order when upgrading a consumer repository:

1. **Update Packages**:
   ```bash
   pnpm up @org/ds-tokens@<X.Y.Z> @org/ds-react@<X.Y.Z> @org/ds-icons@<X.Y.Z>
   ```
2. **Preview Automated Codemod (Dry Run)**:
   ```bash
   npx @org/ds-codemod upgrade-v<X> ./src --dry --print
   ```
3. **Apply Automated Codemod**:
   ```bash
   npx @org/ds-codemod upgrade-v<X> ./src
   ```
4. **Verify Type-Safety, Styles & Accessibility**:
   ```bash
   pnpm typecheck && pnpm lint:styles && pnpm test:a11y
   ```
5. **Visual Spot-Check**: Review updated snapshots in Light, Dark, and High-Contrast modes for any `Input` height or layout reflow adjustments.
