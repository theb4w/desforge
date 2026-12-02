# W3C Design Tokens Community Group (DTCG) Format Specification

## 1. Purpose & Normative Authority

The **W3C Design Tokens Community Group (DTCG) Format Module** defines the vendor-neutral, JSON-based interchange schema for design tokens across design tools (Figma Variables, Tokens Studio, Penpot), transformation engines (Style Dictionary v4, Terrazzo), and platform runtimes (Web CSS, Tailwind CSS v4, TypeScript, iOS SwiftUI, Android Jetpack Compose).

Adhering strictly to the W3C DTCG Format Module eliminates proprietary tool lock-in, guarantees deterministic parsing across build pipelines, and enables automated static validation via `scripts/validate_dtcg_tokens.py` before any token change merges to main.

---

## 2. File Media Type, Encoding & Root Structure

- **File Extension**: `.tokens` or `.tokens.json` (recommended for universal IDE JSON schema binding and syntax highlighting).
- **MIME Type**: `application/design-tokens+json`.
- **Character Encoding**: UTF-8 without BOM required for cross-platform tooling parity (validators strip UTF-8 BOM defensively when present on Windows).
- **Root Node**: The top-level JSON value MUST be a JSON object (`{}`) representing the root Token Group. A root object MUST NEVER be a leaf token containing `$value`.

---

## 3. Token Object Anatomy

A **Design Token** is any JSON object that contains the reserved `$value` property. Once `$value` is present on an object, that object is a **leaf node** and MUST NOT contain child token or group keys.

| Property | Required | Type | Normative Semantics |
| :--- | :---: | :--- | :--- |
| `$value` | **Yes** | Type-dependent or Alias string | The resolved value of the token (literal primitive, composite object/array, or `{group.token}` alias reference). |
| `$type` | **Effective** | Official DTCG type string | Declares the schema of `$value`. Must be set explicitly on the token OR inherited from an ancestor Token Group. |
| `$description` | No (Recommended) | `string` | Plain-text human-readable intent, usage constraint, or accessibility contract (for example, contrast ratio floor). |
| `$extensions` | No | `object` | Vendor-specific metadata keyed strictly by **reverse-domain notation** (for example, `com.desforge.modes`, `com.desforge.color`, `com.figma.scopes`). |
| `$deprecated` | No | `boolean \| string` | Marks a token as scheduled for removal. Prefer a string explaining the replacement path and target removal version (for example, `"Use {surface.subtle} instead. Removed in v3.0.0."`). |

### Minimal & Complete Token Example

```json
{
  "surface": {
    "$type": "color",
    "$description": "Semantic background surface roles.",
    "canvas": {
      "$value": "{color.neutral.0}",
      "$description": "Primary page background surface.",
      "$extensions": {
        "com.desforge.modes": {
          "dark": "{color.neutral.950}"
        }
      }
    },
    "legacy-bg": {
      "$value": "{color.neutral.50}",
      "$deprecated": "Replaced by {surface.subtle}. Scheduled for removal in v3.0.0."
    }
  }
}
```

---

## 4. Token Groups, `$type` Inheritance & Naming Rules

### 4.1 Token Groups
A **Token Group** is any JSON object that does NOT contain `$value`. Groups organize tokens into hierarchical namespaces and may carry group-level `$type`, `$description`, `$extensions`, and `$deprecated` properties.

- **`$type` Inheritance**: When a group declares `$type`, every descendant token and sub-group inherits that `$type` unless a deeper group or leaf token overrides it explicitly.
- **Explicit Override Precedence**: Closest ancestor wins; a token's own `$type` always takes precedence over inherited group types.
- **No Mixed Token/Group Objects**: An object cannot simultaneously be a leaf token (`$value`) and a parent group containing child tokens. If a base token and variants are needed, use an explicit child key such as `default` (for example, `color.brand.default` alongside `color.brand.hover`).

### 4.2 Forbidden Key Characters (Normative)
Per the W3C DTCG specification, group names and token names MUST NEVER contain any of the following four characters:

| Character | Reason Prohibited |
| :---: | :--- |
| `$` | Reserved prefix for DTCG specification metadata properties (`$value`, `$type`, `$description`, `$extensions`, `$deprecated`). |
| `{` | Reserved opening delimiter for token alias/reference syntax. |
| `}` | Reserved closing delimiter for token alias/reference syntax. |
| `.` | Reserved path separator for traversing nested token groups in alias references. |

### 4.3 Canonical Key Grammar
Beyond the four DTCG forbidden characters, `desforge` enforces strict lowercase kebab-case on every group and token key:

```regex
^[a-z0-9]+(-[a-z0-9]+)*$
```

- **Valid**: `neutral`, `950`, `bg-hover`, `line-height`, `focus-ring-dark`.
- **Invalid**: `bgHover` (camelCase), `bg_hover` (snake_case), `brand.primary` (contains `.`), `$custom` (starts with `$`), `Brand` (uppercase).

---

## 5. Complete Catalog of Official W3C DTCG Types

The W3C DTCG Format Module defines **13 official token types**: **7 Primitive Types** and **6 Composite Types**. Every token in a compliant file MUST resolve to one of these 13 types.

### 5.1 Primitive Types (7)

#### 1. `color`
Represents a 24-bit RGB or 32-bit RGBA hex color string (`#rrggbb` or `#rrggbbaa`) in classic DTCG 1.0 drafts, or a structured color space object in the DTCG Color Module (`colorSpace`, `components`, `alpha`, `hex`). In `desforge`, canonical Tier 1 tokens store `#rrggbb` / `#rrggbbaa` in `$value` for maximum Style Dictionary v4 / Figma / Swift / Compose interoperability and attach exact OKLCH coordinates under `$extensions["com.desforge.color"].oklch`.

```json
{
  "brand-600": {
    "$type": "color",
    "$value": "#4f46e5",
    "$extensions": {
      "com.desforge.color": { "oklch": "oklch(51.1% 0.262 276.97)" }
    }
  }
}
```

#### 2. `dimension`
A numeric distance paired with an explicit unit (`px` or `rem` in strict DTCG; CSS-targeted systems also validate `em`, `%`, `vw`, `vh`). Unitless numbers (other than zero with unit like `0px`) are invalid.

```json
{
  "space-4": {
    "$type": "dimension",
    "$value": "1rem"
  }
}
```

#### 3. `fontFamily`
A single font family name string OR an ordered fallback array of font family strings. Always include a generic CSS fallback (`sans-serif`, `serif`, `monospace`) as the final array element.

```json
{
  "sans": {
    "$type": "fontFamily",
    "$value": ["Inter", "system-ui", "-apple-system", "sans-serif"]
  }
}
```

#### 4. `fontWeight`
An integer in `[1, 1000]` (for example, `400`, `600`, `700`) OR one of the official DTCG weight keywords (`thin`, `hairline`, `extra-light`, `ultra-light`, `light`, `normal`, `regular`, `book`, `medium`, `semi-bold`, `demi-bold`, `bold`, `extra-bold`, `ultra-bold`, `black`, `heavy`, `extra-black`, `ultra-black`). Prefer numeric integers for lossless CSS/Swift/Compose mapping.

```json
{
  "semibold": {
    "$type": "fontWeight",
    "$value": 600
  }
}
```

#### 5. `duration`
A non-negative time measurement in milliseconds (`ms`) or seconds (`s`).

```json
{
  "fast": {
    "$type": "duration",
    "$value": "120ms"
  }
}
```

#### 6. `cubicBezier`
A 4-element numeric array `[P1x, P1y, P2x, P2y]` defining a CSS cubic-bezier easing curve. The x-coordinates `P1x` and `P2x` MUST lie in `[0, 1]`; `P1y` and `P2y` may exceed `[0, 1]` for spring-like overshoot curves.

```json
{
  "standard": {
    "$type": "cubicBezier",
    "$value": [0.2, 0, 0, 1]
  }
}
```

#### 7. `number`
A unitless JSON number (integer or floating-point). Used for unitless `lineHeight` ratios, opacity multipliers, z-index layers, and modular scale ratios. Booleans (`true`/`false`) are strictly rejected.

```json
{
  "line-height-normal": {
    "$type": "number",
    "$value": 1.5
  }
}
```

---

### 5.2 Composite Types (6)

Composite types group structured sub-properties into a single atomic token. Every sub-property may hold either a literal value matching its sub-type OR a `{alias.path}` reference to an existing token of that sub-type.

#### 8. `strokeStyle`
Either a CSS line-style keyword (`solid`, `dashed`, `dotted`, `double`, `groove`, `ridge`, `outset`, `inset`) OR an object with `dashArray` (non-empty array of `dimension` values) and `lineCap` (`round`, `butt`, or `square`).

```json
{
  "dashed-focus": {
    "$type": "strokeStyle",
    "$value": {
      "dashArray": ["0.25rem", "0.25rem"],
      "lineCap": "round"
    }
  }
}
```

#### 9. `border`
Object with three required properties: `color` (`color`), `width` (`dimension`), and `style` (`strokeStyle`).

```json
{
  "control-default": {
    "$type": "border",
    "$value": {
      "color": "{color.neutral.300}",
      "width": "{border-width.thin}",
      "style": "solid"
    }
  }
}
```

#### 10. `transition`
Object with three required properties: `duration` (`duration`), `delay` (`duration`), and `timingFunction` (`cubicBezier`).

```json
{
  "fast": {
    "$type": "transition",
    "$value": {
      "duration": "{motion.duration.fast}",
      "delay": "{motion.duration.instant}",
      "timingFunction": "{motion.easing.standard}"
    }
  }
}
```

#### 11. `shadow`
A single shadow object OR an array of shadow objects (for layered elevation shadows). Each object MUST define `color` (`color`), `offsetX` (`dimension`), `offsetY` (`dimension`), `blur` (`dimension`), and `spread` (`dimension`), plus an optional boolean `inset`.

```json
{
  "md": {
    "$type": "shadow",
    "$value": {
      "color": "{color.alpha.shadow-medium}",
      "offsetX": "0px",
      "offsetY": "4px",
      "blur": "12px",
      "spread": "-2px"
    }
  }
}
```

#### 12. `gradient`
An array of at least two color-stop objects. Each stop MUST define `color` (`color`) and `position` (`number` in `[0, 1]`).

```json
{
  "brand-accent": {
    "$type": "gradient",
    "$value": [
      { "color": "{color.brand.600}", "position": 0 },
      { "color": "{color.brand.400}", "position": 1 }
    ]
  }
}
```

#### 13. `typography`
Object with five required properties: `fontFamily` (`fontFamily`), `fontSize` (`dimension`), `fontWeight` (`fontWeight`), `letterSpacing` (`dimension`), and `lineHeight` (`number` or `dimension`).

```json
{
  "body-md": {
    "$type": "typography",
    "$value": {
      "fontFamily": "{font.family.sans}",
      "fontSize": "{font.size.md}",
      "fontWeight": "{font.weight.regular}",
      "letterSpacing": "{font.letter-spacing.normal}",
      "lineHeight": "{font.line-height.normal}"
    }
  }
}
```

---

## 6. Alias / Reference Syntax & Resolution Algorithm

### 6.1 Reference Grammar
A token alias is a JSON string wrapped in curly braces containing the dot-delimited path from the root group to the target token:

```text
"{group.subgroup.token-name}"
```

- **Full-Value Alias**: The entire `$value` string is `{path.to.token}` (for example, `"$value": "{color.neutral.900}"`).
- **Sub-Property Alias**: Inside a composite token (`typography`, `shadow`, `border`, `transition`, `gradient`), individual sub-fields may reference primitive or semantic tokens (for example, `"fontSize": "{font.size.md}"`).
- **Mode Extension Alias**: Inside `$extensions["com.desforge.modes"]`, theme overrides such as `"dark": "{color.neutral.950}"` MUST also resolve against the merged token graph.

### 6.2 Multi-File Merging & Deterministic Resolution
1. **Load & Merge**: All `.tokens.json` files in a build set are parsed into a single unified namespace tree. Duplicate leaf token paths across files MUST fail validation (unless an explicit theme override layer is intentionally configured in the build tool).
2. **Type Compatibility**: An alias token's effective `$type` MUST match the resolved target token's effective `$type`.
3. **Transitive Chaining**: Aliases may chain across tiers (`button.primary.bg-default -> action.primary.bg -> color.brand.600`). Build outputs such as CSS Custom Properties with `outputReferences: true` preserve these links as `var(--ds-...)` chains so runtime theme switches propagate automatically.
4. **Strict Cycle Prohibition**: The token dependency graph MUST be a Directed Acyclic Graph (DAG). Any cycle (`A -> B -> A` or `A -> A`) is a fatal specification error caught via Depth-First Search (DFS) in `scripts/validate_dtcg_tokens.py`.

---

## 7. Anti-Patterns & Failure Modes

| Anti-Pattern | Failure Mode | Required Remediation |
| :--- | :--- | :--- |
| **Legacy Style Dictionary `value`/`type` keys** | Breaks W3C DTCG interoperability and fails DTCG validators. | Use `$value` and `$type` exclusively, and set `usesDtcg: true` in Style Dictionary v4. |
| **Missing `$type` on both token and ancestor groups** | Compilers cannot determine whether `16` is a `dimension`, `number`, or `fontWeight`, causing silent CSS/iOS/Android corruption. | Declare `$type` on the nearest homogeneous group or explicitly on every leaf token. |
| **Dots or `$` inside token keys (`"space.1.5"`)** | Alias parser splits on `.` and looks up `space -> 1 -> 5`, producing false `BROKEN_ALIAS` errors. | Use hyphenated keys (`space-1-5` or `1-5`) and keep `.` strictly for path traversal. |
| **Mixed group + leaf (`$value` alongside child keys)** | Parsers either drop child tokens or crash during tree traversal. | Separate into sibling keys (`default` alongside `hover`, `active`). |
| **String interpolation inside aliases (`"1px solid {color.border}"`)** | Violates W3C DTCG alias grammar (aliases cannot be concatenated into CSS shorthands) and breaks non-CSS platforms (iOS/Android). | Use the official `border` composite type with discrete `color`, `width`, and `style` fields. |
| **Unnamespaced `$extensions` keys (`"modes": {...}`)** | Collides with future vendor plugins or DTCG spec additions. | Always use reverse-domain keys such as `"com.desforge.modes"` or `"com.figma.scopes"`. |
| **Unvalidated Circular Aliases** | Triggers infinite recursion or stack overflow in Style Dictionary / Figma sync scripts. | Gate every PR with `python -B skills/design-tokens-architecture/scripts/validate_dtcg_tokens.py`. |
