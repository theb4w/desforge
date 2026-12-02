#!/usr/bin/env python3
"""Deterministic validator for the desforge Agent Plugin repository.

Uses Python 3 standard library only (zero external dependencies) and runs
cleanly on both Windows and POSIX platforms.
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
# Constants and Canonical Manifest
# ---------------------------------------------------------------------------

EXPECTED_SCHEMA_URL = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"

ROOT_PLUGIN_ALLOWED_KEYS = frozenset(
    {
        "$schema",
        "name",
        "version",
        "description",
        "author",
        "homepage",
        "repository",
        "license",
        "keywords",
    }
)
ROOT_PLUGIN_REQUIRED_KEYS = frozenset(
    {"$schema", "name", "version", "description", "author", "license"}
)

CLAUDE_PLUGIN_ALLOWED_KEYS = frozenset(
    {"name", "version", "description", "author", "license", "keywords"}
)
CLAUDE_PLUGIN_FORBIDDEN_KEYS = frozenset({"$schema", "extensions"})
CLAUDE_PLUGIN_MATCH_KEYS = ("name", "version", "description", "license")

KEBAB_CASE_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SEMVER_RE = re.compile(
    r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?$"
)

MAX_NAME_LENGTH = 64
MAX_DESCRIPTION_LENGTH = 1024
TOKEN_WARN_THRESHOLD = 4000
TOKEN_FAIL_THRESHOLD = 5000

REF_MIN_NON_EMPTY_LINES = 80
REF_MIN_BYTES = 4000

SCAN_EXTENSIONS = frozenset(
    {".md", ".json", ".py", ".ts", ".tsx", ".css", ".mjs", ".svg", ".mmd"}
)
SKIP_DIRS = frozenset(
    {".git", "node_modules", "__pycache__", ".venv", "venv", ".mypy_cache", ".pytest_cache"}
)

PLACEHOLDER_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("[TODO]", re.compile(r"\[TODO\]", re.IGNORECASE)),
    ("[TBD]", re.compile(r"\[TBD\]", re.IGNORECASE)),
    ("[FIXME]", re.compile(r"\[FIXME\]", re.IGNORECASE)),
    ("[PLACEHOLDER]", re.compile(r"\[PLACEHOLDER\]", re.IGNORECASE)),
    ("TODO:", re.compile(r"\bTODO:", re.IGNORECASE)),
    ("TBD:", re.compile(r"\bTBD:", re.IGNORECASE)),
    ("FIXME:", re.compile(r"\bFIXME:", re.IGNORECASE)),
    ("Lorem ipsum", re.compile(r"\bLorem\s+ipsum\b", re.IGNORECASE)),
    ("coming soon", re.compile(r"\bcoming\s+soon\b", re.IGNORECASE)),
)

# Auditing scripts that legitimately encode placeholder regex patterns for detection.
PLACEHOLDER_SCAN_EXEMPT_SCRIPTS = frozenset(
    {
        "skills/creative-direction-anti-slop/scripts/audit_design_slop.py",
    }
)

ALLOWED_LEGAL_CITATIONS_RE = re.compile(
    r"Lei\s+n[º°]\s*13\.709/2018|Lei\s+Geral\s+de\s+Proteção\s+de\s+Dados",
    re.IGNORECASE,
)

PORTUGUESE_TERMS_RE = re.compile(
    r"\b("
    r"você|usuário|usuários|camada|camadas|obrigatório|obrigatória|"
    r"diretrizes|heurísticas|acessibilidade|navegação|formulários|"
    r"validação|versão|botões|cartões|etapas|estratégia|psicologia|"
    r"comportamental|conteúdo|fundações|interação|arquitetura|"
    r"componentes|governança|confiança|privacidade|métricas|"
    r"padrões|critérios"
    r")\b",
    re.IGNORECASE,
)

MARKDOWN_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)\n]+)\)")
INLINE_CODE_RE = re.compile(r"`([^`\n]+)`")
LOCAL_PATH_IN_CODE_RE = re.compile(
    r"(?<![A-Za-z0-9_./-])"
    r"(?:"
    r"(?:\.\./)+[a-z0-9-]+/(?:SKILL\.md|(?:references|scripts|playbooks|assets)/[A-Za-z0-9_./-]+\.[A-Za-z0-9]+)"
    r"|"
    r"(?:\.\./)*(?:skills/|scripts/|references/|playbooks/|assets/)[A-Za-z0-9_./-]+\.[A-Za-z0-9]+"
    r")"
)
EXTERNAL_SCHEME_RE = re.compile(r"^(?:https?://|mailto:|tel:|data:)", re.IGNORECASE)


@dataclass(frozen=True)
class SkillSpec:
    name: str
    layers: tuple[str, ...]
    disciplines: tuple[str, ...]
    playbooks: tuple[str, ...] = ()
    references: tuple[str, ...] = ()
    scripts: tuple[str, ...] = ()
    requires_assets: bool = False


CANONICAL_SKILLS: tuple[SkillSpec, ...] = (
    SkillSpec(
        name="desforge-mode",
        layers=("Cross-Layer Orchestration",),
        disciplines=(),
    ),
    SkillSpec(
        name="design-system-orchestrator",
        layers=("Cross-Layer Orchestration",),
        disciplines=(),
        playbooks=(
            "brand-research-to-creative-direction.md",
            "greenfield-brand-and-ds.md",
            "landing-page-cro-architecture.md",
            "component-spec-to-code.md",
            "ui-ux-full-audit.md",
            "ds-migration-and-governance.md",
            "improve-and-redesign.md",
            "design-exploration-prototype.md",
        ),
    ),
    SkillSpec(
        name="brand-strategy-positioning",
        layers=("Layer 1: Identity & Principles",),
        disciplines=(
            "Brand Architecture & Principles",
            "Positioning & UVP (CXL)",
            "Jobs-to-be-Done (JTBD)",
        ),
        references=(
            "brand-architecture-and-principles.md",
            "positioning-uvp-cxl.md",
            "jobs-to-be-done-jtbd.md",
        ),
        requires_assets=True,
    ),
    SkillSpec(
        name="behavioral-psychology-cro",
        layers=("Layer 1: Identity & Principles",),
        disciplines=(
            "Neuromarketing & Pre-Attentive Processing",
            "Consumer Psychology & Self-Determination Theory",
            "Cognitive Biases & Behavioral Economics",
            "Cognitive Load & Friction Engineering (CRO / TTV)",
        ),
        references=(
            "neuromarketing-preattentive.md",
            "consumer-psychology-sdt.md",
            "cognitive-biases-compendium.md",
            "behavioral-economics-nudge.md",
            "cognitive-load-decision-fatigue.md",
            "friction-engineering-cro-ttv.md",
        ),
        requires_assets=True,
    ),
    SkillSpec(
        name="content-ux-writing-copy",
        layers=("Layer 1: Identity & Principles",),
        disciplines=(
            "Brand Voice & Tone",
            "Direct-Response Copywriting & Visual Storytelling",
            "UX Writing & Microcopy (Baymard)",
        ),
        references=(
            "brand-voice-and-tone.md",
            "direct-response-copywriting.md",
            "ux-writing-microcopy-baymard.md",
            "visual-storytelling-product-evidence.md",
        ),
        requires_assets=True,
    ),
    SkillSpec(
        name="creative-direction-anti-slop",
        layers=("Layer 1: Identity & Principles", "Layer 2: Visual Foundations"),
        disciplines=(
            "Brand Immersion, Reference Deconstruction & Anti-AI-Slop Creative Direction",
        ),
        references=(
            "brand-immersion-and-cultural-study.md",
            "reference-research-and-deconstruction.md",
            "concept-derivation-and-originality.md",
            "ai-slop-taxonomy-and-kill-list.md",
        ),
        scripts=("audit_design_slop.py",),
        requires_assets=True,
    ),
    SkillSpec(
        name="visual-foundations-semiotics",
        layers=("Layer 2: Visual Foundations",),
        disciplines=(
            "Visual Language, Semiotics & Gestalt Principles",
            "Editorial Typography & Modular Scale",
            "Color Theory, OKLCH & Functional Contrast",
            "Grids, Proportion, Elevation & Depth",
        ),
        references=(
            "visual-language-fundamentals.md",
            "visual-semiotics-gestalt.md",
            "editorial-typography-modular-scale.md",
            "color-theory-functional-contrast.md",
            "grids-proportion-negative-space.md",
            "elevation-borders-opacity-depth.md",
        ),
        scripts=(
            "generate_type_scale.py",
            "check_color_contrast.py",
        ),
    ),
    SkillSpec(
        name="design-tokens-architecture",
        layers=("Layer 3: Design Tokens",),
        disciplines=(
            "W3C DTCG Token Architecture & Multi-Theme Pipelines",
        ),
        references=(
            "w3c-dtcg-specification.md",
            "three-tier-token-taxonomy.md",
            "multi-theme-and-modes.md",
            "design-to-code-pipelines.md",
        ),
        scripts=("validate_dtcg_tokens.py",),
        requires_assets=True,
    ),
    SkillSpec(
        name="brand-assets-visual-systems",
        layers=("Layer 4: Brand Assets & Visual Systems",),
        disciplines=(
            "Logo Systems, Iconography & SVG Engineering",
            "Illustration, Photography, Sound & Haptic Systems",
        ),
        references=(
            "logo-systems-and-construction.md",
            "iconography-and-svg-engineering.md",
            "illustration-and-graphics-systems.md",
            "photography-direction-and-art.md",
            "sound-and-haptic-design.md",
        ),
        requires_assets=True,
    ),
    SkillSpec(
        name="interaction-ergonomics-ux-laws",
        layers=("Layer 5: Interaction, Ergonomics & Information Architecture",),
        disciplines=(
            "Laws of UX, Classical HCI & Digital Ergonomics",
        ),
        references=(
            "laws-of-ux-complete.md",
            "classical-hci-heuristics.md",
            "ixd-microinteractions-motion.md",
            "digital-ergonomics-mobile-first.md",
        ),
    ),
    SkillSpec(
        name="information-architecture-patterns",
        layers=("Layer 5: Interaction, Ergonomics & Information Architecture",),
        disciplines=(
            "Information Architecture, Navigation & Forms",
        ),
        references=(
            "information-architecture-mental-models.md",
            "navigation-and-layout-patterns.md",
            "forms-and-validation-patterns.md",
            "screen-states-and-core-flows.md",
        ),
        requires_assets=True,
    ),
    SkillSpec(
        name="ui-components-engineering",
        layers=("Layer 6: UI Components & Engineering",),
        disciplines=(
            "Component Architecture, States, Variants & Storybook",
        ),
        references=(
            "component-taxonomy-and-anatomy.md",
            "states-variants-and-api-design.md",
            "storybook-testing-and-distribution.md",
        ),
        requires_assets=True,
    ),
    SkillSpec(
        name="accessibility-wcag-audit",
        layers=("Layer 7: Quality, Accessibility, Performance & Trust",),
        disciplines=(
            "WCAG 2.2 AA Accessibility & WAI-ARIA Engineering",
        ),
        references=(
            "wcag-2-2-complete-aa.md",
            "wai-aria-and-keyboard-patterns.md",
        ),
        requires_assets=True,
    ),
    SkillSpec(
        name="web-performance-analytics-ab",
        layers=("Layer 7: Quality, Accessibility, Performance & Trust",),
        disciplines=(
            "Core Web Vitals, Privacy-First Analytics & A/B Testing",
        ),
        references=(
            "core-web-vitals-and-ui-perf.md",
            "privacy-first-behavioral-analytics.md",
            "ab-experimentation-cxl-unbounce.md",
        ),
        scripts=("ab_sample_size.py",),
        requires_assets=True,
    ),
    SkillSpec(
        name="trust-privacy-lgpd-engineering",
        layers=("Layer 7: Quality, Accessibility, Performance & Trust",),
        disciplines=(
            "Trust Engineering, LGPD Privacy-by-Design & Anti-Dark-Patterns",
        ),
        references=(
            "trust-and-perceived-security.md",
            "lgpd-privacy-by-design-ui.md",
            "anti-dark-patterns-taxonomy.md",
        ),
        requires_assets=True,
    ),
    SkillSpec(
        name="design-system-governance",
        layers=("Layer 8: Governance, Documentation & Operations",),
        disciplines=(
            "Design System Governance, Versioning & Adoption Metrics",
        ),
        references=(
            "documentation-portal-architecture.md",
            "versioning-contribution-deprecation.md",
            "adoption-and-coverage-metrics.md",
        ),
        requires_assets=True,
    ),
)

CANONICAL_SKILL_MAP: dict[str, SkillSpec] = {s.name: s for s in CANONICAL_SKILLS}

CANONICAL_LAYERS: tuple[str, ...] = (
    "Layer 1: Identity & Principles",
    "Layer 2: Visual Foundations",
    "Layer 3: Design Tokens",
    "Layer 4: Brand Assets & Visual Systems",
    "Layer 5: Interaction, Ergonomics & Information Architecture",
    "Layer 6: UI Components & Engineering",
    "Layer 7: Quality, Accessibility, Performance & Trust",
    "Layer 8: Governance, Documentation & Operations",
)

CANONICAL_DISCIPLINES: tuple[str, ...] = tuple(
    discipline for spec in CANONICAL_SKILLS for discipline in spec.disciplines
)

ROOT_REQUIRED_SCRIPTS: tuple[str, ...] = ("scripts/validate-plugin.py",)


# ---------------------------------------------------------------------------
# Result Tracking
# ---------------------------------------------------------------------------


@dataclass
class CheckResult:
    category: str
    status: str  # "pass" | "fail" | "warn" | "pending"
    target: str
    message: str


@dataclass
class ValidationReport:
    root: str
    mode: str
    checks: list[CheckResult] = field(default_factory=list)

    def add(self, category: str, status: str, target: str, message: str) -> None:
        self.checks.append(
            CheckResult(
                category=category,
                status=status,
                target=target,
                message=message,
            )
        )

    @property
    def passed(self) -> int:
        return sum(1 for c in self.checks if c.status == "pass")

    @property
    def failed(self) -> int:
        return sum(1 for c in self.checks if c.status == "fail")

    @property
    def warnings(self) -> int:
        return sum(1 for c in self.checks if c.status == "warn")

    @property
    def pending(self) -> int:
        return sum(1 for c in self.checks if c.status == "pending")

    @property
    def ok(self) -> bool:
        return self.failed == 0


# ---------------------------------------------------------------------------
# Utility Helpers
# ---------------------------------------------------------------------------


def rel_posix(path: Path, root: Path) -> str:
    try:
        return path.resolve().relative_to(root.resolve()).as_posix()
    except ValueError:
        return path.as_posix()


def read_text_utf8(path: Path) -> str:
    raw = path.read_text(encoding="utf-8-sig")
    return raw.replace("\r\n", "\n").replace("\r", "\n")


def is_non_empty_str(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def estimate_tokens(text: str) -> int:
    return max(len(text) // 4, int(len(text.split()) * 1.33))


# ---------------------------------------------------------------------------
# Stdlib YAML Frontmatter Parser
# ---------------------------------------------------------------------------


class FrontmatterParseError(ValueError):
    """Raised when YAML frontmatter cannot be parsed cleanly."""


def _strip_inline_comment(value: str) -> str:
    """Remove unquoted trailing YAML comment starting with whitespace + '#'."""
    in_single = False
    in_double = False
    escaped = False
    for idx, ch in enumerate(value):
        if escaped:
            escaped = False
            continue
        if ch == "\\" and in_double:
            escaped = True
            continue
        if ch == "'" and not in_double:
            in_single = not in_single
        elif ch == '"' and not in_single:
            in_double = not in_double
        elif ch == "#" and not in_single and not in_double:
            if idx == 0 or value[idx - 1].isspace():
                return value[:idx].rstrip()
    return value.rstrip()


def _parse_yaml_scalar(raw: str) -> Any:
    """Parse a single YAML scalar or inline list."""
    val = _strip_inline_comment(raw.strip())
    if not val:
        return ""

    # Double-quoted string
    if len(val) >= 2 and val[0] == '"' and val[-1] == '"':
        inner = val[1:-1]
        inner = (
            inner.replace(r"\"", '"')
            .replace(r"\n", "\n")
            .replace(r"\t", "\t")
            .replace(r"\\", "\\")
        )
        return inner

    # Single-quoted string
    if len(val) >= 2 and val[0] == "'" and val[-1] == "'":
        return val[1:-1].replace("''", "'")

    # Inline list: [a, b, c]
    if val.startswith("[") and val.endswith("]"):
        inner = val[1:-1].strip()
        if not inner:
            return []
        items: list[Any] = []
        buf: list[str] = []
        in_s = False
        in_d = False
        esc = False
        for ch in inner:
            if esc:
                buf.append(ch)
                esc = False
                continue
            if ch == "\\" and in_d:
                buf.append(ch)
                esc = True
                continue
            if ch == "'" and not in_d:
                in_s = not in_s
                buf.append(ch)
            elif ch == '"' and not in_s:
                in_d = not in_d
                buf.append(ch)
            elif ch == "," and not in_s and not in_d:
                items.append(_parse_yaml_scalar("".join(buf)))
                buf = []
            else:
                buf.append(ch)
        if buf or inner.endswith(","):
            token = "".join(buf).strip()
            if token:
                items.append(_parse_yaml_scalar(token))
        return items

    # Inline mapping: {a: b, c: d}
    if val.startswith("{") and val.endswith("}"):
        inner = val[1:-1].strip()
        if not inner:
            return {}
        mapping: dict[str, Any] = {}
        parts = _split_top_level(inner, ",")
        for part in parts:
            if ":" not in part:
                raise FrontmatterParseError(f"Malformed inline mapping entry: {part!r}")
            k, v = part.split(":", 1)
            mapping[str(_parse_yaml_scalar(k))] = _parse_yaml_scalar(v)
        return mapping

    lowered = val.lower()
    if lowered in ("null", "~"):
        return None
    if lowered == "true":
        return True
    if lowered == "false":
        return False

    return val


def _split_top_level(text: str, sep: str) -> list[str]:
    parts: list[str] = []
    buf: list[str] = []
    in_s = False
    in_d = False
    depth = 0
    for ch in text:
        if ch == "'" and not in_d:
            in_s = not in_s
        elif ch == '"' and not in_s:
            in_d = not in_d
        elif not in_s and not in_d:
            if ch in "[{":
                depth += 1
            elif ch in "]}":
                depth = max(0, depth - 1)
            elif ch == sep and depth == 0:
                parts.append("".join(buf).strip())
                buf = []
                continue
        buf.append(ch)
    tail = "".join(buf).strip()
    if tail:
        parts.append(tail)
    return parts


def _consume_block_scalar(
    lines: list[str], start_idx: int, parent_indent: int, style: str
) -> tuple[str, int]:
    """Consume a YAML literal ('|') or folded ('>') multi-line scalar."""
    folded = style.startswith(">")
    chomp = "clip"
    if style.endswith("-"):
        chomp = "strip"
    elif style.endswith("+"):
        chomp = "keep"

    collected: list[str] = []
    block_indent: int | None = None
    idx = start_idx

    while idx < len(lines):
        line = lines[idx]
        if not line.strip():
            collected.append("")
            idx += 1
            continue
        indent = len(line) - len(line.lstrip(" "))
        if indent <= parent_indent:
            break
        if block_indent is None:
            block_indent = indent
        collected.append(line[block_indent:] if len(line) >= block_indent else line.lstrip(" "))
        idx += 1

    # Strip trailing empty lines according to chomp mode
    trailing_blanks = 0
    while collected and collected[-1] == "":
        collected.pop()
        trailing_blanks += 1

    if folded:
        paragraphs: list[str] = []
        current_para: list[str] = []
        for entry in collected:
            if entry == "":
                if current_para:
                    paragraphs.append(" ".join(current_para))
                    current_para = []
                paragraphs.append("")
            else:
                current_para.append(entry.strip())
        if current_para:
            paragraphs.append(" ".join(current_para))
        text = "\n".join(paragraphs)
    else:
        text = "\n".join(collected)

    if chomp == "keep":
        text += "\n" * (trailing_blanks + (1 if text else 0))
    elif chomp == "clip" and text:
        text += "\n"

    return text.strip() if chomp == "strip" else text.rstrip("\n"), idx


def _parse_yaml_block(
    lines: list[str], start_idx: int, base_indent: int
) -> tuple[Any, int]:
    """Parse a YAML block (mapping or list) starting at start_idx."""
    idx = start_idx
    while idx < len(lines) and (not lines[idx].strip() or lines[idx].lstrip(" ").startswith("#")):
        idx += 1
    if idx >= len(lines):
        return {}, idx

    first_line = lines[idx]
    first_indent = len(first_line) - len(first_line.lstrip(" "))
    if first_indent < base_indent:
        return {}, idx

    stripped_first = first_line.lstrip(" ")
    if stripped_first.startswith("- ") or stripped_first == "-":
        return _parse_yaml_list(lines, idx, first_indent)
    return _parse_yaml_mapping(lines, idx, first_indent)


def _parse_yaml_list(
    lines: list[str], start_idx: int, list_indent: int
) -> tuple[list[Any], int]:
    items: list[Any] = []
    idx = start_idx
    while idx < len(lines):
        line = lines[idx]
        if not line.strip() or line.lstrip(" ").startswith("#"):
            idx += 1
            continue
        indent = len(line) - len(line.lstrip(" "))
        if indent < list_indent:
            break
        if indent > list_indent:
            raise FrontmatterParseError(
                f"Unexpected indentation in YAML list at frontmatter line {idx + 1}: {line!r}"
            )
        stripped = line.lstrip(" ")
        if not (stripped.startswith("- ") or stripped == "-"):
            break
        remainder = stripped[1:].strip()
        if not remainder:
            nested, idx = _parse_yaml_block(lines, idx + 1, list_indent + 1)
            items.append(nested)
        elif remainder in ("|", "|-", "|+", ">", ">-", ">+"):
            scalar, idx = _consume_block_scalar(lines, idx + 1, list_indent, remainder)
            items.append(scalar)
        else:
            items.append(_parse_yaml_scalar(remainder))
            idx += 1
    return items, idx


def _parse_yaml_mapping(
    lines: list[str], start_idx: int, map_indent: int
) -> tuple[dict[str, Any], int]:
    result: dict[str, Any] = {}
    idx = start_idx
    while idx < len(lines):
        line = lines[idx]
        if not line.strip() or line.lstrip(" ").startswith("#"):
            idx += 1
            continue
        indent = len(line) - len(line.lstrip(" "))
        if indent < map_indent:
            break
        if indent > map_indent:
            raise FrontmatterParseError(
                f"Unexpected indentation in YAML mapping at frontmatter line {idx + 1}: {line!r}"
            )
        stripped = line.lstrip(" ")
        if stripped.startswith("- "):
            break

        # Split on first ':' not inside quotes
        colon_idx = _find_mapping_colon(stripped)
        if colon_idx == -1:
            raise FrontmatterParseError(
                f"Expected 'key: value' at frontmatter line {idx + 1}: {line!r}"
            )
        key_raw = stripped[:colon_idx].strip()
        key = str(_parse_yaml_scalar(key_raw))
        val_raw = stripped[colon_idx + 1 :].strip()

        if val_raw in ("|", "|-", "|+", ">", ">-", ">+"):
            scalar, idx = _consume_block_scalar(lines, idx + 1, map_indent, val_raw)
            result[key] = scalar
        elif not val_raw:
            # Peek next non-empty, non-comment line to see if nested block follows
            peek = idx + 1
            while peek < len(lines) and (
                not lines[peek].strip() or lines[peek].lstrip(" ").startswith("#")
            ):
                peek += 1
            if peek < len(lines):
                next_indent = len(lines[peek]) - len(lines[peek].lstrip(" "))
                next_stripped = lines[peek].lstrip(" ")
                if next_indent > map_indent or (
                    next_indent == map_indent and next_stripped.startswith("- ")
                ):
                    nested, idx = _parse_yaml_block(lines, peek, next_indent)
                    result[key] = nested
                    continue
            result[key] = ""
            idx += 1
        else:
            result[key] = _parse_yaml_scalar(val_raw)
            idx += 1
    return result, idx


def _find_mapping_colon(line: str) -> int:
    in_s = False
    in_d = False
    for idx, ch in enumerate(line):
        if ch == "'" and not in_d:
            in_s = not in_s
        elif ch == '"' and not in_s:
            in_d = not in_d
        elif ch == ":" and not in_s and not in_d:
            if idx + 1 == len(line) or line[idx + 1].isspace():
                return idx
    return -1


def parse_frontmatter(content: str) -> tuple[dict[str, Any], str]:
    """Extract and parse YAML frontmatter from a Markdown document."""
    lines = content.split("\n")
    if not lines or lines[0].strip() != "---":
        raise FrontmatterParseError("Missing opening '---' YAML frontmatter delimiter on line 1.")

    end_idx: int | None = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() in ("---", "..."):
            end_idx = idx
            break

    if end_idx is None:
        raise FrontmatterParseError("Missing closing '---' YAML frontmatter delimiter.")

    fm_lines = lines[1:end_idx]
    body = "\n".join(lines[end_idx + 1 :]).lstrip("\n")

    parsed, _ = _parse_yaml_block(fm_lines, 0, 0)
    if not isinstance(parsed, dict):
        raise FrontmatterParseError("YAML frontmatter root must be a key-value mapping.")
    return parsed, body


# ---------------------------------------------------------------------------
# Validation Checks
# ---------------------------------------------------------------------------


def validate_root_plugin_json(root: Path, report: ValidationReport) -> dict[str, Any] | None:
    target = "plugin.json"
    path = root / target
    if not path.is_file():
        report.add("manifest", "fail", target, "Missing root plugin.json.")
        return None

    try:
        data = json.loads(read_text_utf8(path))
    except (OSError, json.JSONDecodeError) as exc:
        report.add("manifest", "fail", target, f"Failed to parse JSON: {exc}")
        return None

    if not isinstance(data, dict):
        report.add("manifest", "fail", target, "Root plugin.json must be a JSON object.")
        return None

    errors: list[str] = []

    extra_keys = sorted(set(data.keys()) - ROOT_PLUGIN_ALLOWED_KEYS)
    if extra_keys:
        errors.append(
            f"Disallowed top-level key(s) under closed schema 1.0.0: {', '.join(extra_keys)}"
        )

    missing_keys = sorted(ROOT_PLUGIN_REQUIRED_KEYS - set(data.keys()))
    if missing_keys:
        errors.append(f"Missing required top-level key(s): {', '.join(missing_keys)}")

    schema_val = data.get("$schema")
    if schema_val != EXPECTED_SCHEMA_URL:
        errors.append(
            f"$schema must equal '{EXPECTED_SCHEMA_URL}', got {schema_val!r}"
        )

    name_val = data.get("name")
    if not is_non_empty_str(name_val):
        errors.append("'name' must be a non-empty string.")
    else:
        if len(name_val) > MAX_NAME_LENGTH:
            errors.append(f"'name' exceeds {MAX_NAME_LENGTH} characters ({len(name_val)}).")
        if "--" in name_val or not KEBAB_CASE_RE.match(name_val):
            errors.append(
                f"'name' must be kebab-case matching ^[a-z0-9]+(-[a-z0-9]+)*$ without '--', got {name_val!r}."
            )

    version_val = data.get("version")
    if not is_non_empty_str(version_val) or not SEMVER_RE.match(version_val):
        errors.append(f"'version' must be a valid SemVer string, got {version_val!r}.")

    if not is_non_empty_str(data.get("description")):
        errors.append("'description' must be a non-empty string.")

    author_val = data.get("author")
    if isinstance(author_val, str):
        if not author_val.strip():
            errors.append("'author' string must be non-empty.")
    elif isinstance(author_val, dict):
        if not is_non_empty_str(author_val.get("name")):
            errors.append("'author' object must contain a non-empty 'name' string.")
    else:
        errors.append("'author' must be a non-empty string or an object with non-empty 'name'.")

    if not is_non_empty_str(data.get("license")):
        errors.append("'license' must be a non-empty string.")

    if "homepage" in data and not is_non_empty_str(data.get("homepage")):
        errors.append("'homepage' must be a non-empty string when present.")

    if "repository" in data:
        repo_val = data.get("repository")
        valid_repo = is_non_empty_str(repo_val) or (
            isinstance(repo_val, dict) and is_non_empty_str(repo_val.get("url"))
        )
        if not valid_repo:
            errors.append(
                "'repository' must be a non-empty string or object with non-empty 'url' when present."
            )

    if "keywords" in data:
        kw = data.get("keywords")
        if (
            not isinstance(kw, list)
            or not kw
            or not all(is_non_empty_str(item) for item in kw)
        ):
            errors.append("'keywords' must be a non-empty list of non-empty strings when present.")

    if errors:
        for err in errors:
            report.add("manifest", "fail", target, err)
    else:
        report.add(
            "manifest",
            "pass",
            target,
            f"Valid closed Agent Plugins 1.0.0 manifest ({name_val}@{version_val}).",
        )
    return data


def validate_claude_plugin_json(
    root: Path, root_data: dict[str, Any] | None, report: ValidationReport
) -> None:
    target = ".claude-plugin/plugin.json"
    path = root / ".claude-plugin" / "plugin.json"

    claude_skills_dir = root / ".claude-plugin" / "skills"
    if claude_skills_dir.exists():
        report.add(
            "manifest",
            "fail",
            ".claude-plugin/skills",
            "Skills must stay in root 'skills/' and must not be duplicated in '.claude-plugin/skills'.",
        )

    if not path.is_file():
        report.add("manifest", "fail", target, "Missing .claude-plugin/plugin.json mirror.")
        return

    try:
        data = json.loads(read_text_utf8(path))
    except (OSError, json.JSONDecodeError) as exc:
        report.add("manifest", "fail", target, f"Failed to parse JSON: {exc}")
        return

    if not isinstance(data, dict):
        report.add("manifest", "fail", target, ".claude-plugin/plugin.json must be a JSON object.")
        return

    errors: list[str] = []

    for forbidden in sorted(CLAUDE_PLUGIN_FORBIDDEN_KEYS):
        if forbidden in data:
            errors.append(f"Forbidden key '{forbidden}' must not appear in .claude-plugin/plugin.json.")

    extra_keys = sorted(
        set(data.keys()) - CLAUDE_PLUGIN_ALLOWED_KEYS - CLAUDE_PLUGIN_FORBIDDEN_KEYS
    )
    if extra_keys:
        errors.append(
            f"Disallowed top-level key(s) in Claude mirror: {', '.join(extra_keys)}"
        )

    for key in CLAUDE_PLUGIN_MATCH_KEYS:
        if key not in data:
            errors.append(f"Missing required mirror key '{key}'.")
        elif root_data is not None and data.get(key) != root_data.get(key):
            errors.append(
                f"Key '{key}' does not match root plugin.json ({data.get(key)!r} != {root_data.get(key)!r})."
            )

    if root_data is not None:
        for opt_key in ("author", "keywords"):
            if opt_key in root_data:
                if opt_key not in data:
                    errors.append(
                        f"Missing mirror key '{opt_key}' which is present in root plugin.json."
                    )
                elif data[opt_key] != root_data[opt_key]:
                    errors.append(
                        f"Key '{opt_key}' does not match root plugin.json."
                    )

    if errors:
        for err in errors:
            report.add("manifest", "fail", target, err)
    else:
        report.add(
            "manifest",
            "pass",
            target,
            "Valid Claude Code mirror manifest matching root plugin.json.",
        )


def validate_root_docs(root: Path, report: ValidationReport) -> None:
    for doc_name in ("README.md", "AGENTS.md"):
        doc_path = root / doc_name
        if not doc_path.is_file():
            report.add("docs", "fail", doc_name, f"Missing required root document {doc_name}.")
            continue
        text = read_text_utf8(doc_path)
        if not text.strip():
            report.add("docs", "fail", doc_name, f"Root document {doc_name} is empty.")
        else:
            report.add(
                "docs",
                "pass",
                doc_name,
                f"Present and non-empty ({len(text.encode('utf-8'))} bytes).",
            )


def _is_non_empty_metadata_value(value: Any) -> bool:
    if isinstance(value, str):
        return bool(value.strip())
    if isinstance(value, list):
        return bool(value) and all(is_non_empty_str(v) for v in value)
    if isinstance(value, (int, float)) and not isinstance(value, bool):
        return True
    return False


def validate_existing_skills(root: Path, report: ValidationReport) -> set[str]:
    skills_dir = root / "skills"
    existing_skill_names: set[str] = set()

    if not skills_dir.is_dir():
        report.add("skills", "fail", "skills/", "Missing 'skills/' directory.")
        return existing_skill_names

    skill_dirs = sorted(
        p for p in skills_dir.iterdir() if p.is_dir() and not p.name.startswith(".")
    )
    if not skill_dirs:
        report.add("skills", "fail", "skills/", "No skill directories found under 'skills/'.")
        return existing_skill_names

    for skill_dir in skill_dirs:
        skill_name = skill_dir.name
        existing_skill_names.add(skill_name)
        skill_md = skill_dir / "SKILL.md"
        target = rel_posix(skill_md, root)

        if not skill_md.is_file():
            report.add("skills", "fail", target, f"Skill '{skill_name}' is missing SKILL.md.")
            continue

        content = read_text_utf8(skill_md)
        if not content.strip():
            report.add("skills", "fail", target, "SKILL.md is empty.")
            continue

        try:
            fm, body = parse_frontmatter(content)
        except FrontmatterParseError as exc:
            report.add("skills", "fail", target, f"Frontmatter parse error: {exc}")
            continue

        errors: list[str] = []

        fm_name = fm.get("name")
        if fm_name != skill_name:
            errors.append(
                f"Frontmatter 'name' ({fm_name!r}) must equal folder name ({skill_name!r})."
            )
        if not is_non_empty_str(fm_name):
            errors.append("Frontmatter 'name' must be a non-empty string.")
        else:
            if len(fm_name) > MAX_NAME_LENGTH:
                errors.append(f"Frontmatter 'name' exceeds {MAX_NAME_LENGTH} characters.")
            if "--" in fm_name or not KEBAB_CASE_RE.match(fm_name):
                errors.append(
                    f"Frontmatter 'name' must match ^[a-z0-9]+(-[a-z0-9]+)*$ without '--', got {fm_name!r}."
                )

        fm_desc = fm.get("description")
        if not is_non_empty_str(fm_desc):
            errors.append("Frontmatter 'description' must be a non-empty string.")
        elif len(fm_desc) > MAX_DESCRIPTION_LENGTH:
            errors.append(
                f"Frontmatter 'description' exceeds {MAX_DESCRIPTION_LENGTH} characters ({len(fm_desc)})."
            )

        fm_meta = fm.get("metadata")
        if not isinstance(fm_meta, dict):
            errors.append("Frontmatter 'metadata' must be a key-value mapping.")
        else:
            for req_meta in ("layer", "disciplines", "version"):
                if req_meta not in fm_meta or not _is_non_empty_metadata_value(fm_meta.get(req_meta)):
                    errors.append(
                        f"Frontmatter 'metadata.{req_meta}' must be present and non-empty."
                    )

        tokens = estimate_tokens(body)
        if tokens >= TOKEN_FAIL_THRESHOLD:
            errors.append(
                f"SKILL.md body token estimate ({tokens}) meets or exceeds hard limit ({TOKEN_FAIL_THRESHOLD})."
            )
        elif tokens > TOKEN_WARN_THRESHOLD:
            report.add(
                "skills",
                "warn",
                target,
                f"SKILL.md body token estimate ({tokens}) exceeds soft target ({TOKEN_WARN_THRESHOLD}).",
            )

        if errors:
            for err in errors:
                report.add("skills", "fail", target, err)
        else:
            report.add(
                "skills",
                "pass",
                target,
                f"Valid agentskills.io frontmatter and body (~{tokens} tokens).",
            )

    return existing_skill_names


def _strip_fenced_code_blocks(text: str) -> list[tuple[int, str]]:
    """Return (1-based line_no, line) pairs outside fenced code blocks."""
    result: list[tuple[int, str]] = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    for idx, line in enumerate(text.split("\n"), start=1):
        stripped = line.lstrip(" ")
        if not in_fence:
            if stripped.startswith("```") or stripped.startswith("~~~"):
                ch = stripped[0]
                count = len(stripped) - len(stripped.lstrip(ch))
                in_fence = True
                fence_char = ch
                fence_len = count
                continue
            result.append((idx, line))
        else:
            if stripped.startswith(fence_char * fence_len) and not stripped.lstrip(fence_char).strip():
                in_fence = False
    return result


def _extract_reference_paths(text: str) -> list[tuple[int, str]]:
    """Extract markdown link targets and backtick-quoted local file paths."""
    found: list[tuple[int, str]] = []
    for line_no, line in _strip_fenced_code_blocks(text):
        # 1. Markdown links [text](target)
        for match in MARKDOWN_LINK_RE.finditer(line):
            raw_target = match.group(1).strip()
            # Drop optional markdown link title: path "title"
            if raw_target:
                token = raw_target.split()[0].strip()
                if token:
                    found.append((line_no, token))

        # 2. Inline backtick-quoted local paths
        for code_match in INLINE_CODE_RE.finditer(line):
            code_span = code_match.group(1)
            for path_match in LOCAL_PATH_IN_CODE_RE.finditer(code_span):
                found.append((line_no, path_match.group(0)))

    return found


def _should_ignore_link(target: str) -> bool:
    if not target or target.startswith("#"):
        return True
    if EXTERNAL_SCHEME_RE.match(target):
        return True
    if any(ch in target for ch in ("<", ">", "*", "{", "}")):
        return True
    return False


def _resolve_target_path(
    root: Path, source_file: Path, raw_target: str
) -> tuple[Path, Path]:
    """Return (resolved_path_relative_to_file, resolved_path_relative_to_root)."""
    clean = raw_target.split("#", 1)[0].split("?", 1)[0].strip()
    rel_to_file = (source_file.parent / clean).resolve()
    rel_to_root = (root / clean).resolve()
    return rel_to_file, rel_to_root


def _extract_skill_dir_from_path(root: Path, candidate: Path) -> str | None:
    """If candidate is inside <root>/skills/<skill-name>/..., return <skill-name>."""
    try:
        rel = candidate.resolve().relative_to(root.resolve())
    except ValueError:
        return None
    parts = rel.parts
    if len(parts) >= 2 and parts[0] == "skills":
        return parts[1]
    return None


def validate_links(
    root: Path, allow_pending: bool, report: ValidationReport
) -> None:
    files_to_scan: list[Path] = []
    for doc_name in ("README.md", "AGENTS.md"):
        p = root / doc_name
        if p.is_file():
            files_to_scan.append(p)

    skills_dir = root / "skills"
    if skills_dir.is_dir():
        files_to_scan.extend(sorted(skills_dir.glob("*/SKILL.md")))
        files_to_scan.extend(sorted(skills_dir.glob("*/playbooks/*.md")))

    checked_count = 0
    pending_count = 0
    failed_count = 0

    for src in files_to_scan:
        src_rel = rel_posix(src, root)
        text = read_text_utf8(src)
        refs = _extract_reference_paths(text)
        seen_on_file: set[tuple[int, str]] = set()

        for line_no, raw_target in refs:
            if _should_ignore_link(raw_target):
                continue
            key = (line_no, raw_target)
            if key in seen_on_file:
                continue
            seen_on_file.add(key)

            clean = raw_target.split("#", 1)[0].split("?", 1)[0].strip()
            if not clean:
                continue

            checked_count += 1
            rel_file_path, rel_root_path = _resolve_target_path(root, src, clean)

            resolved: Path | None = None
            if rel_file_path.exists():
                resolved = rel_file_path
            elif rel_root_path.exists():
                resolved = rel_root_path

            if resolved is not None:
                if resolved.is_file() and resolved.stat().st_size == 0:
                    failed_count += 1
                    report.add(
                        "links",
                        "fail",
                        f"{src_rel}:{line_no}",
                        f"Referenced file '{clean}' exists but is empty.",
                    )
                continue

            # Target does not exist; check if it belongs to a not-yet-written canonical skill in pending mode
            if clean.startswith("skills/"):
                target_skill = _extract_skill_dir_from_path(root, rel_root_path)
            else:
                target_skill = (
                    _extract_skill_dir_from_path(root, rel_file_path)
                    or _extract_skill_dir_from_path(root, rel_root_path)
                )
            if allow_pending and target_skill is not None and target_skill in CANONICAL_SKILL_MAP:
                skill_folder = root / "skills" / target_skill
                if not skill_folder.exists():
                    pending_count += 1
                    report.add(
                        "links",
                        "pending",
                        f"{src_rel}:{line_no}",
                        f"Deferred reference '{clean}' targets pending skill '{target_skill}'.",
                    )
                    continue

            failed_count += 1
            report.add(
                "links",
                "fail",
                f"{src_rel}:{line_no}",
                f"Broken local reference '{clean}'.",
            )

    if failed_count == 0:
        report.add(
            "links",
            "pass",
            "markdown-links",
            f"Verified {checked_count} local references across {len(files_to_scan)} documents ({pending_count} pending).",
        )


def _iter_repo_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
            continue
        files.append(path)
    return files


def validate_content_hygiene(root: Path, report: ValidationReport) -> None:
    self_path = Path(__file__).resolve()

    # 1. No empty files under skills/ or scripts/
    empty_failures = 0
    for base_name in ("skills", "scripts"):
        base_dir = root / base_name
        if not base_dir.is_dir():
            continue
        for file_path in sorted(base_dir.rglob("*")):
            if not file_path.is_file():
                continue
            if any(part in SKIP_DIRS for part in file_path.relative_to(root).parts):
                continue
            rel = rel_posix(file_path, root)
            if file_path.stat().st_size == 0:
                empty_failures += 1
                report.add("hygiene", "fail", rel, "File is 0 bytes (empty).")
            elif file_path.suffix.lower() in SCAN_EXTENSIONS:
                if not read_text_utf8(file_path).strip():
                    empty_failures += 1
                    report.add("hygiene", "fail", rel, "Text file contains only whitespace.")

    if empty_failures == 0:
        report.add("hygiene", "pass", "non-empty", "Zero empty files under skills/ and scripts/.")

    # 2. Reference depth checks (skills/*/references/*.md)
    ref_files = sorted((root / "skills").glob("*/references/*.md")) if (root / "skills").is_dir() else []
    ref_failures = 0
    for ref_path in ref_files:
        rel = rel_posix(ref_path, root)
        byte_size = ref_path.stat().st_size
        text = read_text_utf8(ref_path)
        non_empty_lines = sum(1 for line in text.split("\n") if line.strip())
        if non_empty_lines < REF_MIN_NON_EMPTY_LINES or byte_size < REF_MIN_BYTES:
            ref_failures += 1
            report.add(
                "depth",
                "fail",
                rel,
                f"Reference below depth threshold ({non_empty_lines} non-empty lines, {byte_size} bytes; "
                f"minimum {REF_MIN_NON_EMPTY_LINES} lines and {REF_MIN_BYTES} bytes).",
            )
    if ref_files and ref_failures == 0:
        report.add(
            "depth",
            "pass",
            "references-depth",
            f"All {len(ref_files)} existing reference files meet depth thresholds.",
        )

    # 3. Anti-placeholder and anti-Portuguese scans
    placeholder_hits = 0
    portuguese_hits = 0
    scanned_files = 0

    for file_path in _iter_repo_files(root):
        if file_path.suffix.lower() not in SCAN_EXTENSIONS:
            continue
        if file_path.resolve() == self_path:
            continue
        scanned_files += 1
        rel = rel_posix(file_path, root)
        text = read_text_utf8(file_path)
        skip_placeholder_scan = rel in PLACEHOLDER_SCAN_EXEMPT_SCRIPTS

        for line_no, line in enumerate(text.split("\n"), start=1):
            if not skip_placeholder_scan:
                for label, pattern in PLACEHOLDER_PATTERNS:
                    if pattern.search(line):
                        placeholder_hits += 1
                        report.add(
                            "hygiene",
                            "fail",
                            f"{rel}:{line_no}",
                            f"Disallowed placeholder marker '{label}' detected.",
                        )

            cleaned_line = ALLOWED_LEGAL_CITATIONS_RE.sub("", line)
            pt_match = PORTUGUESE_TERMS_RE.search(cleaned_line)
            if pt_match:
                portuguese_hits += 1
                report.add(
                    "hygiene",
                    "fail",
                    f"{rel}:{line_no}",
                    f"Portuguese prose term detected ('{pt_match.group(0)}'); all plugin files must be in English.",
                )

    if placeholder_hits == 0:
        report.add(
            "hygiene",
            "pass",
            "anti-placeholder",
            f"Zero placeholder markers across {scanned_files} scanned files.",
        )
    if portuguese_hits == 0:
        report.add(
            "hygiene",
            "pass",
            "anti-portuguese",
            f"Zero Portuguese prose terms across {scanned_files} scanned files.",
        )


def validate_python_scripts(root: Path, report: ValidationReport) -> None:
    py_files: list[Path] = []
    scripts_dir = root / "scripts"
    if scripts_dir.is_dir():
        py_files.extend(sorted(scripts_dir.glob("*.py")))
    skills_dir = root / "skills"
    if skills_dir.is_dir():
        py_files.extend(sorted(skills_dir.glob("*/scripts/*.py")))

    if not py_files:
        report.add("python", "fail", "scripts/", "No Python scripts found to compile-check.")
        return

    failures = 0
    for py_path in py_files:
        rel = rel_posix(py_path, root)
        try:
            src = read_text_utf8(py_path)
            compile(src, str(py_path), "exec")
        except (OSError, SyntaxError, ValueError) as exc:
            failures += 1
            report.add("python", "fail", rel, f"Python syntax check failed: {exc}")

    if failures == 0:
        report.add(
            "python",
            "pass",
            "python-syntax",
            f"Compiled {len(py_files)} Python script(s) cleanly in memory.",
        )


def validate_coverage_manifest(
    root: Path, allow_pending: bool, report: ValidationReport
) -> dict[str, Any]:
    skills_present = 0
    playbooks_present = 0
    playbooks_total = sum(len(s.playbooks) for s in CANONICAL_SKILLS)
    refs_present = 0
    refs_total = sum(len(s.references) for s in CANONICAL_SKILLS)
    scripts_present = 0
    scripts_total = len(ROOT_REQUIRED_SCRIPTS) + sum(len(s.scripts) for s in CANONICAL_SKILLS)
    assets_present = 0
    assets_total = sum(1 for s in CANONICAL_SKILLS if s.requires_assets)
    covered_layers: set[str] = set()
    covered_disciplines: set[str] = set()

    # Check root scripts
    for rel_script in ROOT_REQUIRED_SCRIPTS:
        script_path = root / rel_script
        if script_path.is_file() and script_path.stat().st_size > 0:
            scripts_present += 1
        else:
            report.add("coverage", "fail", rel_script, "Missing required root script.")

    for spec in CANONICAL_SKILLS:
        skill_dir = root / "skills" / spec.name
        skill_md = skill_dir / "SKILL.md"
        skill_exists = skill_dir.is_dir()

        if not skill_exists:
            status = "pending" if allow_pending else "fail"
            report.add(
                "coverage",
                status,
                f"skills/{spec.name}/SKILL.md",
                f"Canonical skill '{spec.name}' is not yet present on disk.",
            )
            continue

        # Skill directory exists: all required files inside it MUST exist even in pending mode
        if skill_md.is_file() and skill_md.stat().st_size > 0:
            skills_present += 1
            for layer in spec.layers:
                if layer in CANONICAL_LAYERS:
                    covered_layers.add(layer)
            for disc in spec.disciplines:
                covered_disciplines.add(disc)
        else:
            report.add(
                "coverage",
                "fail",
                f"skills/{spec.name}/SKILL.md",
                f"Skill directory exists but SKILL.md is missing or empty.",
            )

        for pb in spec.playbooks:
            pb_path = skill_dir / "playbooks" / pb
            pb_rel = f"skills/{spec.name}/playbooks/{pb}"
            if pb_path.is_file() and pb_path.stat().st_size > 0:
                playbooks_present += 1
            else:
                report.add("coverage", "fail", pb_rel, "Missing or empty required playbook.")

        for ref in spec.references:
            ref_path = skill_dir / "references" / ref
            ref_rel = f"skills/{spec.name}/references/{ref}"
            if ref_path.is_file() and ref_path.stat().st_size > 0:
                refs_present += 1
            else:
                report.add("coverage", "fail", ref_rel, "Missing or empty required reference.")

        for scr in spec.scripts:
            scr_path = skill_dir / "scripts" / scr
            scr_rel = f"skills/{spec.name}/scripts/{scr}"
            if scr_path.is_file() and scr_path.stat().st_size > 0:
                scripts_present += 1
            else:
                report.add("coverage", "fail", scr_rel, "Missing or empty required skill script.")

        if spec.requires_assets:
            assets_dir = skill_dir / "assets"
            asset_files = (
                [p for p in assets_dir.rglob("*") if p.is_file() and p.stat().st_size > 0]
                if assets_dir.is_dir()
                else []
            )
            if asset_files:
                assets_present += 1
            else:
                report.add(
                    "coverage",
                    "fail",
                    f"skills/{spec.name}/assets/",
                    "Missing or empty required assets directory.",
                )

    # Explicit check confirming delegated worker prompt skills/desforge-mode/worker.md exists and is non-empty
    desforge_mode_dir = root / "skills" / "desforge-mode"
    worker_md = desforge_mode_dir / "worker.md"
    worker_rel = "skills/desforge-mode/worker.md"
    if not desforge_mode_dir.is_dir() and allow_pending:
        report.add(
            "coverage",
            "pending",
            worker_rel,
            "Deferred check for 'skills/desforge-mode/worker.md' while skill 'desforge-mode' is pending.",
        )
    elif worker_md.is_file() and worker_md.stat().st_size > 0 and read_text_utf8(worker_md).strip():
        report.add(
            "coverage",
            "pass",
            worker_rel,
            f"Present and non-empty delegated worker prompt ({worker_md.stat().st_size} bytes).",
        )
    else:
        report.add(
            "coverage",
            "fail",
            worker_rel,
            "Missing or empty required delegated worker prompt 'skills/desforge-mode/worker.md'.",
        )

    # Layer and discipline coverage summary checks
    missing_layers = [layer for layer in CANONICAL_LAYERS if layer not in covered_layers]
    if missing_layers:
        status = "pending" if allow_pending else "fail"
        report.add(
            "coverage",
            status,
            "design-system-layers",
            f"Covered {len(covered_layers)}/{len(CANONICAL_LAYERS)} Design System Layers "
            f"(missing: {len(missing_layers)}).",
        )
    else:
        report.add(
            "coverage",
            "pass",
            "design-system-layers",
            f"All {len(CANONICAL_LAYERS)}/{len(CANONICAL_LAYERS)} Design System Layers covered.",
        )

    total_disciplines = len(CANONICAL_DISCIPLINES)
    missing_disciplines = [
        d for d in CANONICAL_DISCIPLINES if d not in covered_disciplines
    ]
    if missing_disciplines:
        status = "pending" if allow_pending else "fail"
        report.add(
            "coverage",
            status,
            "disciplines",
            f"Covered {len(covered_disciplines)}/{total_disciplines} Disciplines "
            f"(missing: {len(missing_disciplines)}).",
        )
    else:
        report.add(
            "coverage",
            "pass",
            "disciplines",
            f"All {total_disciplines}/{total_disciplines} Disciplines covered.",
        )

    return {
        "skills": {"present": skills_present, "total": len(CANONICAL_SKILLS)},
        "playbooks": {"present": playbooks_present, "total": playbooks_total},
        "references": {"present": refs_present, "total": refs_total},
        "scripts": {"present": scripts_present, "total": scripts_total},
        "assets_skills": {"present": assets_present, "total": assets_total},
        "layers": {"present": len(covered_layers), "total": len(CANONICAL_LAYERS)},
        "disciplines": {"present": len(covered_disciplines), "total": total_disciplines},
    }


# ---------------------------------------------------------------------------
# Output Formatting
# ---------------------------------------------------------------------------


def print_text_report(report: ValidationReport, coverage: dict[str, Any]) -> None:
    print(f"desforge Plugin Validator ({report.mode} mode)")
    print(f"Repository root: {report.root}")
    print("-" * 78)

    failures = [c for c in report.checks if c.status == "fail"]
    warnings = [c for c in report.checks if c.status == "warn"]
    pendings = [c for c in report.checks if c.status == "pending"]

    if failures:
        print("FAILURES:")
        for item in failures:
            print(f"  [FAIL] ({item.category}) {item.target}: {item.message}")
        print()

    if warnings:
        print("WARNINGS:")
        for item in warnings:
            print(f"  [WARN] ({item.category}) {item.target}: {item.message}")
        print()

    if pendings:
        print(f"PENDING ({len(pendings)} informational items):")
        for item in pendings[:25]:
            print(f"  [PEND] ({item.category}) {item.target}: {item.message}")
        if len(pendings) > 25:
            print(f"  ... and {len(pendings) - 25} more pending items.")
        print()

    print("COVERAGE SUMMARY:")
    print(f"  {'Metric':<22} {'Present':>8} {'Total':>8}")
    print(f"  {'-' * 22} {'-' * 8} {'-' * 8}")
    for label, key in (
        ("Skills", "skills"),
        ("Playbooks", "playbooks"),
        ("References", "references"),
        ("Python Scripts", "scripts"),
        ("Asset Bundles", "assets_skills"),
        ("Design System Layers", "layers"),
        ("Disciplines", "disciplines"),
    ):
        stat = coverage[key]
        print(f"  {label:<22} {stat['present']:>8} {stat['total']:>8}")

    print("-" * 78)
    print(
        f"RESULT: {'PASS' if report.ok else 'FAIL'} | "
        f"passed={report.passed} failed={report.failed} "
        f"warnings={report.warnings} pending={report.pending}"
    )


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="validate-plugin.py",
        description=(
            "Deterministic validator for the desforge Agent Plugin repository "
            "(Agent Plugins 1.0.0 schema, Claude Code mirror, agentskills.io frontmatter, "
            "relative links, depth/hygiene gates, Python syntax, and full coverage manifest)."
        ),
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Path to the repository root (defaults to parent directory of scripts/).",
    )
    parser.add_argument(
        "--allow-pending-skills",
        action="store_true",
        help=(
            "Intermediate batch mode: strictly validate all existing files, allow links to "
            "not-yet-created skill directories, and report missing future skills as pending."
        ),
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="json_output",
        help="Emit machine-readable JSON validation report to stdout.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv)

    root = args.root.resolve()
    mode = "allow-pending-skills" if args.allow_pending_skills else "strict"
    report = ValidationReport(root=root.as_posix(), mode=mode)

    root_data = validate_root_plugin_json(root, report)
    validate_claude_plugin_json(root, root_data, report)
    validate_root_docs(root, report)
    validate_existing_skills(root, report)
    validate_links(root, args.allow_pending_skills, report)
    validate_content_hygiene(root, report)
    validate_python_scripts(root, report)
    coverage = validate_coverage_manifest(root, args.allow_pending_skills, report)

    if args.json_output:
        payload = {
            "ok": report.ok,
            "mode": report.mode,
            "root": report.root,
            "summary": {
                "passed": report.passed,
                "failed": report.failed,
                "warnings": report.warnings,
                "pending": report.pending,
            },
            "coverage": coverage,
            "checks": [asdict(c) for c in report.checks],
        }
        print(json.dumps(payload, indent=2))
    else:
        print_text_report(report, coverage)

    return 0 if report.ok else 1


if __name__ == "__main__":
    sys.exit(main())
