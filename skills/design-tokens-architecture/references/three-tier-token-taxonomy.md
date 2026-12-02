# Three-Tier Design Token Taxonomy & Naming Architecture

## 1. Why a Three-Tier Architecture Exists

Design tokens fail at scale for two opposite reasons:
1. **Flat Primitive Consumption**: Engineers reference raw palette tokens (`--color-indigo-600`, `--space-4`) directly in component CSS. Changing a brand accent, shipping Dark Mode, or onboarding a white-label tenant requires editing hundreds of component stylesheets.
2. **Unbounded Component Token Explosion**: Teams create a unique Tier 3 token for every CSS property on every component (`--badge-icon-margin-left-compact-hover`), inflating token counts past 5,000 entries and making maintenance slower than writing raw CSS.

The **Three-Tier Design Token Taxonomy** solves both failure modes by separating **Options (Tier 1)** from **Decisions (Tier 2)** and **Component Contracts (Tier 3)** along a strict Directed Acyclic Graph (DAG).

---

## 2. The Three Tiers Defined

```text
Tier 3: Component Tokens   (button.primary.bg-default)
           │  aliases ONLY Tier 2
           ▼
Tier 2: Semantic Tokens    (action.primary.bg)  <── THEME / MODE / BRAND BOUNDARY
           │  aliases ONLY Tier 1
           ▼
Tier 1: Primitive Tokens   (color.brand.600 -> #4f46e5)
```

### 2.1 Tier 1 — Primitives (Global / Core / Options)
- **File**: `assets/primitives.tokens.json`
- **Role**: Defines the complete inventory of raw, context-free visual values available in the system (color ramps, modular type sizes, font stacks, 4pt/8pt spacing steps, border radii, shadow definitions, motion durations, cubic-bezier curves).
- **Semantics**: Zero UI intent. A primitive name describes *what the value is* (`color.neutral.900`, `space.4`, `radius.md`, `motion.duration.fast`), never *where it is used*.
- **Consumption Rule**: **NEVER** referenced directly inside application or component CSS/Swift/Compose code. Primitives exist solely to be aliased by Tier 2 Semantic tokens (and intra-tier composite primitives such as `shadow.sm` referencing `color.alpha.shadow-subtle`).

### 2.2 Tier 2 — Semantic (Alias / System / Decisions)
- **File**: `assets/semantic.tokens.json`
- **Role**: Encodes **contextual design decisions and UI intent** (`surface.canvas`, `text.primary`, `border.danger`, `action.primary.bg`, `feedback.success.fg`, `shape.control`, `elevation.modal`).
- **Theme-Switching Boundary**: **All theme, dark-mode, high-contrast, density, and multi-brand overrides happen at Tier 2.** When `[data-theme="dark"]` activates, `surface.canvas` re-points from `{color.neutral.0}` to `{color.neutral.950}` and `text.primary` re-points from `{color.neutral.900}` to `{color.neutral.50}`. Neither Tier 1 nor Tier 3 needs to change.
- **Value Rule**: Every Tier 2 color, dimension, radius, shadow, and typography leaf MUST alias Tier 1 primitives—zero raw hex codes or magic pixel literals.

### 2.3 Tier 3 — Component-Specific Tokens
- **File**: `assets/component.tokens.json`
- **Role**: Provides a narrow, stable styling API for high-leverage, reusable UI primitives (`button`, `input`, `card`, `dialog`) so individual components can adjust their mapping without mutating global semantic roles.
- **Value Rule**: Tier 3 tokens MUST alias **ONLY Tier 2 semantic tokens** (`button.primary.bg-default -> {action.primary.bg}`). They MUST NEVER bypass Tier 2 to reference Tier 1 primitives (`{color.brand.600}`) and MUST NEVER reference another component's Tier 3 token (`{input.border-default}`).

---

## 3. When to Create Tier 3 Tokens vs. Consume Tier 2 Directly

Preventing token explosion requires a clear governance gate. Do NOT reflexively generate Tier 3 tokens for every element on a screen.

| Criterion | Consume Tier 2 Directly | Create Tier 3 Component Token |
| :--- | :--- | :--- |
| **Component Stability** | One-off feature views, marketing sections, page layouts | Core UI Kit primitives (`Button`, `Input`, `Card`, `Dialog`, `Tabs`, `Toast`) |
| **Override Requirement** | Follows standard global surface/text/border semantics | Tenants, themes, or density modes need independent per-component tuning (for example, pill buttons with square cards) |
| **Interactive State Matrix** | Static layout containers and typography blocks | Stateful controls with `default`, `hover`, `active`, `focus`, `disabled`, `invalid` contracts |
| **Token Budget Impact** | Adds 0 new tokens | Strictly scoped to `<= 15` tokens per core component; audited in PR review |

**Rule of Thumb**: Aim for ~120–200 Tier 1 primitives, ~80–150 Tier 2 semantic tokens, and Tier 3 tokens ONLY for the 10–25 foundational UI Kit components. If your token count exceeds 1,500 tokens for a single-brand product, you are over-tokenizing Tier 3.

---

## 4. Naming Conventions: Classical CTI vs. Modern Semantic Taxonomy

### 4.1 Classical CTI (Salesforce Theo / Style Dictionary v3)
The original Style Dictionary taxonomy organized tokens strictly by **Category / Type / Item / Subitem / State**:

```text
color.background.button.primary.hover   (Category=color, Type=background, Item=button, Subitem=primary, State=hover)
size.font.body.large                    (Category=size, Type=font, Item=body, Subitem=large)
```

- **Strength**: Automatic transform matching in legacy Style Dictionary v3 (`token.attributes.category === 'color'`).
- **Weakness**: Forces awkward noun ordering (`color-background-surface-canvas` instead of `surface-canvas`) and couples naming to build-tool internals instead of W3C DTCG `$type`.

### 4.2 Modern W3C DTCG Semantic Taxonomy (Recommended in `desforge`)
Because W3C DTCG carries `$type` as explicit metadata, token names no longer need redundant type prefixes (`color-`, `size-`) in Tier 2 and Tier 3. Instead, `desforge` uses a clean, predictable grammar:

```text
Tier 1 (Primitive):  [domain].[scale-or-family].[step]
                     Examples: color.neutral.900 | font.size.md | space.4 | radius.md | motion.duration.fast

Tier 2 (Semantic):   [role].[variant-or-intent].[property-or-emphasis].[state?]
                     Examples: surface.canvas | text.secondary | border.danger | action.primary.bg-hover | feedback.success.fg

Tier 3 (Component):  [component].[variant?].[property]-[state?]
                     Examples: button.primary.bg-default | button.primary.bg-hover | input.border-invalid | dialog.bg-backdrop
```

### 4.3 Complete Naming Grammar Table

| Segment | Allowed Vocabulary | Purpose | Examples |
| :--- | :--- | :--- | :--- |
| **Role (Tier 2)** | `surface`, `text`, `border`, `action`, `feedback`, `typography`, `layout`, `shape`, `elevation`, `interaction` | Identifies the functional UI plane. | `surface`, `action`, `feedback` |
| **Intent / Emphasis** | `primary`, `secondary`, `muted`, `subtle`, `default`, `strong`, `inverse`, `brand`, `success`, `warning`, `danger`, `info` | Communicates hierarchy or status polarity. | `primary`, `danger`, `subtle` |
| **Property** | `bg`, `fg`, `border`, `radius`, `padding`, `padding-x`, `padding-y`, `gap`, `shadow`, `typography`, `transition` | Specifies the visual attribute bound to the token. | `bg`, `fg`, `padding-x` |
| **State** | `default`, `hover`, `active`, `focus`, `disabled`, `invalid`, `selected` | Encodes interactive state transitions. | `bg-hover`, `border-invalid` |

### 4.4 Regex Enforcement
Every group and leaf key MUST pass:

```regex
^[a-z0-9]+(-[a-z0-9]+)*$
```

Enforced automatically by `python -B skills/design-tokens-architecture/scripts/validate_dtcg_tokens.py --strict-naming --check-tiers`.

---

## 5. Strict Directed Acyclic Graph (DAG) Dependency Rules

Token resolution MUST form a strict layered DAG:

| Source Tier | Allowed Alias Targets | Prohibited Alias Targets |
| :--- | :--- | :--- |
| **Tier 1 (`primitives.tokens.json`)** | Raw literal values; intra-tier primitive composites (`shadow.sm -> color.alpha.shadow-subtle`) | Any Tier 2 or Tier 3 token (upward reference) |
| **Tier 2 (`semantic.tokens.json`)** | Tier 1 primitives; intra-tier semantic aliases when strictly acyclic | Raw hex/rgb color literals; any Tier 3 component token |
| **Tier 3 (`component.tokens.json`)** | **Tier 2 semantic tokens ONLY** | Raw literals; Tier 1 primitives (layer skipping); other Tier 3 components (cross-component coupling) |

### Verifying DAG Compliance in CI

```bash
python -B skills/design-tokens-architecture/scripts/validate_dtcg_tokens.py \
  skills/design-tokens-architecture/assets \
  --check-tiers \
  --strict-naming
```

When `--check-tiers` is enabled, `validate_dtcg_tokens.py` flags:
- `TIER_VIOLATION`: Any Tier 3 token pointing directly to Tier 1 (`{color.brand.600}`), or any Tier 1/2 token pointing upward.
- `RAW_VALUE_IN_UPPER_TIER`: Any hardcoded color hex/literal inside `semantic.tokens.json` or `component.tokens.json`.
- `CIRCULAR_ALIAS`: Any cycle of length `>= 1` anywhere in the merged token graph, printing the exact cycle trace (`a -> b -> c -> a`).

---

## 6. Real-World Refactoring Example: Bad vs. Good

### Bad: Tier Violation & Primitive Leakage
```json
{
  "button": {
    "$type": "color",
    "primary-blue": { "$value": "#4f46e5" },
    "hover": { "$value": "{color.brand.700}" },
    "card-border-match": { "$value": "{card.border-default}" }
  }
}
```
*Why this fails*: (1) `primary-blue` encodes a hue name in a semantic/component role and hardcodes a hex literal, breaking dark mode and rebranding; (2) `hover` skips Tier 2 and binds directly to Tier 1; (3) `card-border-match` couples `button` to `card`, creating brittle cross-component breakage.

### Good: Clean 3-Tier DAG
```json
// Tier 1 (primitives.tokens.json)
"color": { "brand": { "600": { "$value": "#4f46e5" }, "700": { "$value": "#4338ca" } } }

// Tier 2 (semantic.tokens.json)
"action": {
  "primary": {
    "bg": { "$value": "{color.brand.600}", "$extensions": { "com.desforge.modes": { "dark": "{color.brand.400}" } } },
    "bg-hover": { "$value": "{color.brand.700}", "$extensions": { "com.desforge.modes": { "dark": "{color.brand.500}" } } }
  }
}

// Tier 3 (component.tokens.json)
"button": {
  "primary": {
    "bg-default": { "$value": "{action.primary.bg}" },
    "bg-hover": { "$value": "{action.primary.bg-hover}" }
  }
}
```

---

## 7. Anti-Patterns & Failure Modes

| Anti-Pattern | Failure Mode | Required Remediation |
| :--- | :--- | :--- |
| **Hue Names in Tier 2 (`text.blue`, `bg.gray-light`)** | Rebranding from blue to teal makes every token name a lie and breaks engineer intuition. | Name Tier 2 tokens strictly by intent (`text.brand`, `surface.subtle`). |
| **Layer Skipping (Tier 3 -> Tier 1)** | Component ignores dark-mode and brand overrides defined at Tier 2. | Route every Tier 3 token exclusively through Tier 2 (`--check-tiers` gate). |
| **Cross-Component Aliasing (`dialog.border -> card.border`)** | Changing card borders unexpectedly alters modal dialogs. | Point both `dialog.border-default` and `card.border-default` to shared Tier 2 `{border.subtle}`. |
| **Numeric Lightness Names in Semantic Tier (`surface.100`, `surface.900`)** | Polarity reverses in dark mode (`100` becomes dark, `900` becomes light), causing constant bugs. | Use polarity-neutral role names (`surface.canvas`, `surface.subtle`, `surface.elevated`, `surface.inverse`). |
| **Over-Granular Tier 3 Proliferation** | Thousands of one-off component tokens bloat CSS payloads and slow down design reviews. | Consume Tier 2 directly for layouts and feature views; reserve Tier 3 for core UI Kit contracts. |
