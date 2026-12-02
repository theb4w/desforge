#!/usr/bin/env python3
"""Deterministic W3C DTCG Design Token Validator for desforge.

Validates W3C Design Tokens Community Group (DTCG) JSON files using Python 3
standard library only (zero external dependencies). Runs cleanly on Windows
and POSIX via `python -B validate_dtcg_tokens.py ...`.

Checks performed:
1. Valid UTF-8 JSON object root.
2. Forbidden characters in group/token keys (`$`, `{`, `}`, `.`).
3. Strict kebab-case key naming (`^[a-z0-9]+(-[a-z0-9]+)*$`) when enabled or default.
4. Every leaf token defines `$value` and has a valid effective W3C DTCG `$type`
   (either explicit on the token or inherited from an ancestor group).
5. Composite `$value` schema validation for `shadow`, `border`, `typography`,
   `transition`, `cubicBezier`, `strokeStyle`, and `gradient`.
6. Full alias/reference resolution (`{group.token}`) across all loaded files,
   including references nested inside composite `$value` sub-fields and
   `$extensions["com.desforge.modes"]`.
7. Zero circular alias references via Depth-First Search (DFS) with full cycle
   path reporting.
8. Optional 3-tier DAG dependency verification (`--check-tiers`):
   - Tier 1 (`primitives*.tokens.json`): raw values or intra-tier references only.
   - Tier 2 (`semantic*.tokens.json`): aliases Tier 1 (or Tier 2); no raw colors.
   - Tier 3 (`component*.tokens.json`): aliases ONLY Tier 2 semantic tokens.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

# ---------------------------------------------------------------------------
# W3C DTCG Constants & Schemas
# ---------------------------------------------------------------------------

VALID_DTCG_TYPES: frozenset[str] = frozenset(
    {
        # Primitive types
        "color",
        "dimension",
        "fontFamily",
        "fontWeight",
        "duration",
        "cubicBezier",
        "number",
        # Composite types
        "strokeStyle",
        "border",
        "transition",
        "shadow",
        "gradient",
        "typography",
    }
)

RESERVED_META_KEYS: frozenset[str] = frozenset(
    {"$value", "$type", "$description", "$extensions", "$deprecated"}
)

FORBIDDEN_KEY_CHARS: tuple[str, ...] = ("$", "{", "}", ".")

ALIAS_FULL_RE = re.compile(r"^\{([^{}]+)\}$")
KEBAB_CASE_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
DIMENSION_RE = re.compile(r"^-?(?:\d+(?:\.\d+)?|\.\d+)(?:px|rem|em|%|vw|vh)$")
DURATION_RE = re.compile(r"^(?:\d+(?:\.\d+)?|\.\d+)(?:ms|s)$")
VALID_STROKE_KEYWORDS: frozenset[str] = frozenset(
    {"solid", "dashed", "dotted", "double", "groove", "ridge", "outset", "inset"}
)
VALID_LINE_CAPS: frozenset[str] = frozenset({"round", "butt", "square"})
VALID_FONT_WEIGHT_KEYWORDS: frozenset[str] = frozenset(
    {
        "thin",
        "hairline",
        "extra-light",
        "ultra-light",
        "light",
        "normal",
        "regular",
        "book",
        "medium",
        "semi-bold",
        "demi-bold",
        "bold",
        "extra-bold",
        "ultra-bold",
        "black",
        "heavy",
        "extra-black",
        "ultra-black",
    }
)


# ---------------------------------------------------------------------------
# Data Structures
# ---------------------------------------------------------------------------


@dataclass
class TokenRecord:
    path: str
    file: str
    tier: int | None  # 1=primitives, 2=semantic, 3=component, None=unknown
    token_type: str | None
    value: Any
    extensions: dict[str, Any] = field(default_factory=dict)
    aliases: list[tuple[str, str]] = field(default_factory=list)  # (target_path, context)


@dataclass
class ValidationIssue:
    severity: str  # "error" | "warning"
    code: str
    file: str
    token_path: str
    message: str


@dataclass
class ValidationSummary:
    ok: bool
    files_checked: list[str]
    tokens_checked: int
    aliases_checked: int
    error_count: int
    warning_count: int
    issues: list[ValidationIssue]


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def infer_tier(file_path: Path) -> int | None:
    name = file_path.name.lower()
    if "primitive" in name or "core" in name or "global" in name:
        return 1
    if "semantic" in name or "alias" in name or "system" in name:
        return 2
    if "component" in name:
        return 3
    return None


def is_alias_string(value: Any) -> str | None:
    if isinstance(value, str):
        match = ALIAS_FULL_RE.match(value.strip())
        if match:
            return match.group(1)
    return None


def collect_aliases_from_value(value: Any, context: str) -> list[tuple[str, str]]:
    found: list[tuple[str, str]] = []
    alias = is_alias_string(value)
    if alias is not None:
        found.append((alias, context))
    elif isinstance(value, dict):
        for key, subval in value.items():
            found.extend(collect_aliases_from_value(subval, f"{context}.{key}"))
    elif isinstance(value, list):
        for idx, item in enumerate(value):
            found.extend(collect_aliases_from_value(item, f"{context}[{idx}]"))
    return found


def discover_token_files(raw_paths: list[str], script_dir: Path) -> list[Path]:
    if not raw_paths:
        default_assets = script_dir.parent / "assets"
        return sorted(default_assets.glob("*.tokens.json"))

    discovered: list[Path] = []
    for raw in raw_paths:
        p = Path(raw)
        if p.is_dir():
            discovered.extend(sorted(p.rglob("*.tokens.json")))
        elif p.is_file():
            discovered.append(p)
        else:
            discovered.append(p)
    # Deduplicate preserving order
    seen: set[Path] = set()
    unique: list[Path] = []
    for item in discovered:
        resolved = item.resolve()
        if resolved not in seen:
            seen.add(resolved)
            unique.append(item)
    return unique


# ---------------------------------------------------------------------------
# Type & Composite Value Validation
# ---------------------------------------------------------------------------


def validate_typed_value(
    token_type: str,
    value: Any,
    file_label: str,
    token_path: str,
    issues: list[ValidationIssue],
) -> None:
    # A pure alias string defers type checking to the referenced token
    if is_alias_string(value) is not None:
        return

    if token_type == "color":
        if not isinstance(value, str) or not value.strip():
            issues.append(
                ValidationIssue(
                    "error",
                    "INVALID_COLOR",
                    file_label,
                    token_path,
                    "Color $value must be a non-empty color string or alias.",
                )
            )
        return

    if token_type == "dimension":
        if not isinstance(value, str) or not DIMENSION_RE.match(value.strip()):
            issues.append(
                ValidationIssue(
                    "error",
                    "INVALID_DIMENSION",
                    file_label,
                    token_path,
                    f"Dimension $value {value!r} must include a valid CSS unit (px, rem, em, %, vw, vh).",
                )
            )
        return

    if token_type == "duration":
        if not isinstance(value, str) or not DURATION_RE.match(value.strip()):
            issues.append(
                ValidationIssue(
                    "error",
                    "INVALID_DURATION",
                    file_label,
                    token_path,
                    f"Duration $value {value!r} must use 'ms' or 's' units (e.g., '200ms').",
                )
            )
        return

    if token_type == "number":
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            issues.append(
                ValidationIssue(
                    "error",
                    "INVALID_NUMBER",
                    file_label,
                    token_path,
                    f"Number $value must be a JSON number, got {type(value).__name__}.",
                )
            )
        return

    if token_type == "fontFamily":
        if isinstance(value, str) and value.strip():
            return
        if isinstance(value, list) and value and all(isinstance(x, str) and x.strip() for x in value):
            return
        issues.append(
            ValidationIssue(
                "error",
                "INVALID_FONT_FAMILY",
                file_label,
                token_path,
                "fontFamily $value must be a non-empty string or array of font-family strings.",
            )
        )
        return

    if token_type == "fontWeight":
        if not isinstance(value, bool) and isinstance(value, int) and 1 <= value <= 1000:
            return
        if isinstance(value, str) and value.lower() in VALID_FONT_WEIGHT_KEYWORDS:
            return
        issues.append(
            ValidationIssue(
                "error",
                "INVALID_FONT_WEIGHT",
                file_label,
                token_path,
                f"fontWeight $value {value!r} must be an integer 1..1000 or standard DTCG weight keyword.",
            )
        )
        return

    if token_type == "cubicBezier":
        if (
            not isinstance(value, list)
            or len(value) != 4
            or any(isinstance(n, bool) or not isinstance(n, (int, float)) for n in value)
        ):
            issues.append(
                ValidationIssue(
                    "error",
                    "INVALID_CUBIC_BEZIER",
                    file_label,
                    token_path,
                    "cubicBezier $value must be a 4-number array [P1x, P1y, P2x, P2y].",
                )
            )
            return
        if not (0 <= value[0] <= 1 and 0 <= value[2] <= 1):
            issues.append(
                ValidationIssue(
                    "error",
                    "INVALID_CUBIC_BEZIER_RANGE",
                    file_label,
                    token_path,
                    f"cubicBezier x-coordinates P1x ({value[0]}) and P2x ({value[2]}) must be in [0, 1].",
                )
            )
        return

    if token_type == "strokeStyle":
        if isinstance(value, str) and value in VALID_STROKE_KEYWORDS:
            return
        if isinstance(value, dict):
            dash = value.get("dashArray")
            cap = value.get("lineCap")
            if isinstance(dash, list) and dash and cap in VALID_LINE_CAPS:
                return
        issues.append(
            ValidationIssue(
                "error",
                "INVALID_STROKE_STYLE",
                file_label,
                token_path,
                "strokeStyle $value must be a DTCG stroke keyword or {dashArray, lineCap} object.",
            )
        )
        return

    if token_type == "border":
        required = ("color", "width", "style")
        if not isinstance(value, dict) or not all(k in value for k in required):
            issues.append(
                ValidationIssue(
                    "error",
                    "INVALID_BORDER",
                    file_label,
                    token_path,
                    "border composite $value must be an object containing color, width, and style.",
                )
            )
        return

    if token_type == "transition":
        required = ("duration", "delay", "timingFunction")
        if not isinstance(value, dict) or not all(k in value for k in required):
            issues.append(
                ValidationIssue(
                    "error",
                    "INVALID_TRANSITION",
                    file_label,
                    token_path,
                    "transition composite $value must contain duration, delay, and timingFunction.",
                )
            )
        return

    if token_type == "shadow":
        layers = value if isinstance(value, list) else [value]
        required = ("color", "offsetX", "offsetY", "blur", "spread")
        if not layers:
            issues.append(
                ValidationIssue(
                    "error",
                    "INVALID_SHADOW",
                    file_label,
                    token_path,
                    "shadow composite $value must not be an empty array.",
                )
            )
            return
        for idx, layer in enumerate(layers):
            if is_alias_string(layer) is not None:
                continue
            if not isinstance(layer, dict) or not all(k in layer for k in required):
                issues.append(
                    ValidationIssue(
                        "error",
                        "INVALID_SHADOW",
                        file_label,
                        f"{token_path}[{idx}]" if isinstance(value, list) else token_path,
                        "shadow composite object must contain color, offsetX, offsetY, blur, and spread.",
                    )
                )
        return

    if token_type == "gradient":
        if not isinstance(value, list) or len(value) < 2:
            issues.append(
                ValidationIssue(
                    "error",
                    "INVALID_GRADIENT",
                    file_label,
                    token_path,
                    "gradient composite $value must be an array of at least 2 color stops.",
                )
            )
            return
        for idx, stop in enumerate(value):
            if (
                not isinstance(stop, dict)
                or "color" not in stop
                or "position" not in stop
                or isinstance(stop["position"], bool)
                or not isinstance(stop["position"], (int, float))
                or not (0 <= stop["position"] <= 1)
            ):
                issues.append(
                    ValidationIssue(
                        "error",
                        "INVALID_GRADIENT_STOP",
                        file_label,
                        f"{token_path}[{idx}]",
                        "Each gradient stop must have 'color' and numeric 'position' in [0, 1].",
                    )
                )
        return

    if token_type == "typography":
        required = ("fontFamily", "fontSize", "fontWeight", "letterSpacing", "lineHeight")
        if not isinstance(value, dict) or not all(k in value for k in required):
            issues.append(
                ValidationIssue(
                    "error",
                    "INVALID_TYPOGRAPHY",
                    file_label,
                    token_path,
                    "typography composite $value must contain fontFamily, fontSize, fontWeight, letterSpacing, and lineHeight.",
                )
            )
        return


# ---------------------------------------------------------------------------
# Recursive Tree Walker
# ---------------------------------------------------------------------------


def walk_dtcg_node(
    node: dict[str, Any],
    path_parts: list[str],
    inherited_type: str | None,
    file_label: str,
    tier: int | None,
    strict_naming: bool,
    tokens: dict[str, TokenRecord],
    issues: list[ValidationIssue],
) -> None:
    current_type = inherited_type
    if "$type" in node:
        declared_type = node["$type"]
        if not isinstance(declared_type, str) or declared_type not in VALID_DTCG_TYPES:
            issues.append(
                ValidationIssue(
                    "error",
                    "INVALID_TYPE",
                    file_label,
                    ".".join(path_parts) or "<root>",
                    f"Unsupported W3C DTCG $type {declared_type!r}.",
                )
            )
        else:
            current_type = declared_type

    # Detect token object (has $value)
    if "$value" in node:
        token_path = ".".join(path_parts)
        if not token_path:
            issues.append(
                ValidationIssue(
                    "error",
                    "ROOT_TOKEN",
                    file_label,
                    "<root>",
                    "Root JSON object cannot itself be a leaf token with $value.",
                )
            )
            return

        # Check for non-meta child keys inside a leaf token
        non_meta = [k for k in node.keys() if not k.startswith("$")]
        if non_meta:
            issues.append(
                ValidationIssue(
                    "error",
                    "MIXED_TOKEN_GROUP",
                    file_label,
                    token_path,
                    f"Leaf token with $value cannot also contain child keys: {non_meta}.",
                )
            )

        if current_type is None:
            issues.append(
                ValidationIssue(
                    "error",
                    "MISSING_TYPE",
                    file_label,
                    token_path,
                    "Token has no explicit $type and inherits no $type from ancestor groups.",
                )
            )
        else:
            validate_typed_value(current_type, node["$value"], file_label, token_path, issues)

        extensions = node.get("$extensions", {})
        if "$extensions" in node and not isinstance(extensions, dict):
            issues.append(
                ValidationIssue(
                    "error",
                    "INVALID_EXTENSIONS",
                    file_label,
                    token_path,
                    "$extensions must be a JSON object keyed by reverse-domain vendor namespaces.",
                )
            )
            extensions = {}

        aliases = collect_aliases_from_value(node["$value"], "$value")
        modes = extensions.get("com.desforge.modes")
        if isinstance(modes, dict):
            for mode_name, mode_val in modes.items():
                aliases.extend(collect_aliases_from_value(mode_val, f"$extensions.com.desforge.modes.{mode_name}"))

        if token_path in tokens:
            issues.append(
                ValidationIssue(
                    "error",
                    "DUPLICATE_TOKEN",
                    file_label,
                    token_path,
                    f"Duplicate token path {token_path!r} (previously defined in {tokens[token_path].file}).",
                )
            )
        else:
            tokens[token_path] = TokenRecord(
                path=token_path,
                file=file_label,
                tier=tier,
                token_type=current_type,
                value=node["$value"],
                extensions=extensions,
                aliases=aliases,
            )
        return

    # Otherwise this node is a Token Group
    for key, child in node.items():
        if key.startswith("$"):
            if key not in RESERVED_META_KEYS:
                issues.append(
                    ValidationIssue(
                        "error",
                        "FORBIDDEN_KEY_CHAR",
                        file_label,
                        ".".join(path_parts + [key]),
                        f"Key {key!r} starts with '$' but is not a reserved W3C DTCG property.",
                    )
                )
            continue

        # Forbidden characters in token/group names
        bad_chars = [ch for ch in FORBIDDEN_KEY_CHARS if ch in key]
        if bad_chars:
            issues.append(
                ValidationIssue(
                    "error",
                    "FORBIDDEN_KEY_CHAR",
                    file_label,
                    ".".join(path_parts + [key]),
                    f"Key {key!r} contains forbidden DTCG character(s): {bad_chars}.",
                )
            )
            continue

        if strict_naming and not KEBAB_CASE_RE.match(key):
            issues.append(
                ValidationIssue(
                    "error",
                    "INVALID_NAMING",
                    file_label,
                    ".".join(path_parts + [key]),
                    f"Key {key!r} violates lowercase kebab-case convention ^[a-z0-9]+(-[a-z0-9]+)*$.",
                )
            )

        if not isinstance(child, dict):
            issues.append(
                ValidationIssue(
                    "error",
                    "MALFORMED_NODE",
                    file_label,
                    ".".join(path_parts + [key]),
                    f"Token or group {key!r} must be a JSON object (missing $value wrapper?).",
                )
            )
            continue

        walk_dtcg_node(
            child,
            path_parts + [key],
            current_type,
            file_label,
            tier,
            strict_naming,
            tokens,
            issues,
        )


# ---------------------------------------------------------------------------
# Graph Checks: Reference Resolution, DFS Cycle Detection & Tier DAG
# ---------------------------------------------------------------------------


def validate_aliases_and_cycles(
    tokens: dict[str, TokenRecord],
    check_tiers: bool,
    issues: list[ValidationIssue],
) -> int:
    total_aliases = 0
    adjacency: dict[str, list[str]] = {path: [] for path in tokens}

    for path, record in tokens.items():
        for target, context in record.aliases:
            total_aliases += 1
            if target not in tokens:
                issues.append(
                    ValidationIssue(
                        "error",
                        "BROKEN_ALIAS",
                        record.file,
                        path,
                        f"Unresolved alias '{{{target}}}' in {context}.",
                    )
                )
                continue

            adjacency[path].append(target)

            if check_tiers and record.tier is not None:
                target_rec = tokens[target]
                if target_rec.tier is not None:
                    if record.tier == 1 and target_rec.tier > 1:
                        issues.append(
                            ValidationIssue(
                                "error",
                                "TIER_VIOLATION",
                                record.file,
                                path,
                                f"Tier 1 primitive cannot reference Tier {target_rec.tier} token '{{{target}}}'.",
                            )
                        )
                    elif record.tier == 2 and target_rec.tier == 3:
                        issues.append(
                            ValidationIssue(
                                "error",
                                "TIER_VIOLATION",
                                record.file,
                                path,
                                f"Tier 2 semantic token cannot reference Tier 3 component token '{{{target}}}'.",
                            )
                        )
                    elif record.tier == 3 and target_rec.tier != 2:
                        issues.append(
                            ValidationIssue(
                                "error",
                                "TIER_VIOLATION",
                                record.file,
                                path,
                                f"Tier 3 component token must alias Tier 2 semantic tokens only; found Tier {target_rec.tier} '{{{target}}}'.",
                            )
                        )

        # Tier 2/3 raw color check when --check-tiers is enabled
        if check_tiers and record.tier in (2, 3) and record.token_type == "color":
            if is_alias_string(record.value) is None:
                issues.append(
                    ValidationIssue(
                        "error",
                        "RAW_VALUE_IN_UPPER_TIER",
                        record.file,
                        path,
                        f"Tier {record.tier} color token must alias a lower-tier token instead of hardcoding {record.value!r}.",
                    )
                )

    # DFS cycle detection with full cycle trace
    # 0 = unvisited, 1 = visiting (in stack), 2 = visited
    state: dict[str, int] = {path: 0 for path in tokens}
    reported_cycles: set[tuple[str, ...]] = set()

    def dfs(node: str, stack: list[str]) -> None:
        state[node] = 1
        stack.append(node)
        for neighbor in adjacency.get(node, []):
            n_state = state.get(neighbor, 0)
            if n_state == 1:
                cycle_start = stack.index(neighbor)
                cycle = stack[cycle_start:] + [neighbor]
                canonical = tuple(sorted(set(cycle)))
                if canonical not in reported_cycles:
                    reported_cycles.add(canonical)
                    cycle_str = " -> ".join(cycle)
                    rec = tokens[node]
                    issues.append(
                        ValidationIssue(
                            "error",
                            "CIRCULAR_ALIAS",
                            rec.file,
                            node,
                            f"Circular token alias detected: {cycle_str}",
                        )
                    )
            elif n_state == 0:
                dfs(neighbor, stack)
        stack.pop()
        state[node] = 2

    for token_path in sorted(tokens.keys()):
        if state[token_path] == 0:
            dfs(token_path, [])

    return total_aliases


# ---------------------------------------------------------------------------
# Entrypoint
# ---------------------------------------------------------------------------


def validate_files(
    file_paths: list[Path],
    check_tiers: bool = False,
    strict_naming: bool = True,
) -> ValidationSummary:
    tokens: dict[str, TokenRecord] = {}
    issues: list[ValidationIssue] = []
    checked_labels: list[str] = []

    if not file_paths:
        issues.append(
            ValidationIssue(
                "error",
                "NO_FILES",
                "<cli>",
                "<root>",
                "No .tokens.json files found to validate.",
            )
        )
        return ValidationSummary(
            ok=False,
            files_checked=[],
            tokens_checked=0,
            aliases_checked=0,
            error_count=1,
            warning_count=0,
            issues=issues,
        )

    for path in file_paths:
        label = path.as_posix()
        checked_labels.append(label)
        if not path.is_file():
            issues.append(
                ValidationIssue(
                    "error",
                    "FILE_NOT_FOUND",
                    label,
                    "<root>",
                    f"Token file does not exist: {label}",
                )
            )
            continue

        try:
            raw_text = path.read_text(encoding="utf-8-sig")
            data = json.loads(raw_text)
        except (OSError, json.JSONDecodeError) as exc:
            issues.append(
                ValidationIssue(
                    "error",
                    "INVALID_JSON",
                    label,
                    "<root>",
                    f"Failed to parse JSON: {exc}",
                )
            )
            continue

        if not isinstance(data, dict):
            issues.append(
                ValidationIssue(
                    "error",
                    "ROOT_NOT_OBJECT",
                    label,
                    "<root>",
                    "W3C DTCG token file root must be a JSON object.",
                )
            )
            continue

        walk_dtcg_node(
            node=data,
            path_parts=[],
            inherited_type=None,
            file_label=label,
            tier=infer_tier(path),
            strict_naming=strict_naming,
            tokens=tokens,
            issues=issues,
        )

    aliases_checked = validate_aliases_and_cycles(tokens, check_tiers=check_tiers, issues=issues)
    error_count = sum(1 for i in issues if i.severity == "error")
    warning_count = sum(1 for i in issues if i.severity == "warning")

    return ValidationSummary(
        ok=error_count == 0,
        files_checked=checked_labels,
        tokens_checked=len(tokens),
        aliases_checked=aliases_checked,
        error_count=error_count,
        warning_count=warning_count,
        issues=issues,
    )


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Validate W3C DTCG design token JSON files (stdlib-only)."
    )
    parser.add_argument(
        "paths",
        nargs="*",
        help="Token files or directories containing *.tokens.json (defaults to ../assets).",
    )
    parser.add_argument(
        "--files",
        nargs="+",
        default=[],
        help="Explicit list of token files or directories to validate.",
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="Validate the bundled skill assets/*.tokens.json with --check-tiers and --strict-naming.",
    )
    parser.add_argument(
        "--check-tiers",
        action="store_true",
        help="Enforce 3-tier DAG dependency rules (Tier 3 -> Tier 2 -> Tier 1).",
    )
    parser.add_argument(
        "--strict-naming",
        action="store_true",
        default=True,
        help="Enforce lowercase kebab-case token and group names (enabled by default).",
    )
    parser.add_argument(
        "--no-strict-naming",
        action="store_false",
        dest="strict_naming",
        help="Disable strict kebab-case naming check (still enforces DTCG forbidden chars).",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="Output machine-readable JSON report.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv)
    script_dir = Path(__file__).resolve().parent

    raw_inputs = list(args.paths) + list(args.files)
    check_tiers = args.check_tiers or args.self_test
    strict_naming = args.strict_naming

    file_paths = discover_token_files(raw_inputs, script_dir)
    summary = validate_files(
        file_paths=file_paths,
        check_tiers=check_tiers,
        strict_naming=strict_naming,
    )

    if args.as_json:
        payload = {
            "ok": summary.ok,
            "files_checked": summary.files_checked,
            "tokens_checked": summary.tokens_checked,
            "aliases_checked": summary.aliases_checked,
            "error_count": summary.error_count,
            "warning_count": summary.warning_count,
            "issues": [asdict(issue) for issue in summary.issues],
        }
        print(json.dumps(payload, indent=2))
    else:
        status = "PASS" if summary.ok else "FAIL"
        print(
            f"[{status}] W3C DTCG Validation: {summary.tokens_checked} tokens, "
            f"{summary.aliases_checked} aliases across {len(summary.files_checked)} file(s) "
            f"({summary.error_count} error(s), {summary.warning_count} warning(s))"
        )
        for issue in summary.issues:
            print(
                f"  - [{issue.severity.upper()}] {issue.code} | {issue.file} :: "
                f"{issue.token_path} -> {issue.message}"
            )

    return 0 if summary.ok else 1


if __name__ == "__main__":
    sys.exit(main())
