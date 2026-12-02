#!/usr/bin/env python3
"""Deterministic AI Design Slop & Creative Lineage Auditor for desforge.

Audits UI stylesheets, markup, components, design token JSON, and copy files
for quantifiable statistical mode-collapse ("AI Design Slop") across all six
canonical slop domains, and optionally verifies the five research-first
creative direction lineage pillars (--check-lineage).

Uses Python 3 standard library only (zero third-party dependencies). Runs
cleanly on Windows and POSIX with `python -B audit_design_slop.py ...`.
"""

from __future__ import annotations

import argparse
import fnmatch
import json
import math
import os
import re
import sys
import tempfile
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any

# ---------------------------------------------------------------------------
# Constants & Detection Rules
# ---------------------------------------------------------------------------

SUPPORTED_EXTENSIONS: frozenset[str] = frozenset(
    {".css", ".scss", ".html", ".tsx", ".jsx", ".ts", ".js", ".json", ".md"}
)

MARKUP_STYLE_EXTENSIONS: frozenset[str] = frozenset(
    {".css", ".scss", ".html", ".tsx", ".jsx"}
)

SKIP_DIRS: frozenset[str] = frozenset(
    {
        ".git",
        "node_modules",
        "__pycache__",
        ".venv",
        "venv",
        "dist",
        "build",
        ".next",
        ".turbo",
        ".mypy_cache",
        ".pytest_cache",
    }
)

CONFIG_FILENAME = ".desforgerc.json"
DEFAULT_MIN_SCORE = 80
MIN_RATIONALE_CHARS = 12

IGNORE_FILE_PRAGMA = "slop-audit:ignore-file"
IGNORE_LINE_PRAGMA = "slop-audit:ignore-line"

KNOWN_RULE_IDS: frozenset[str] = frozenset(
    {
        "CHROMATIC_CLICHE_PALETTE",
        "CHROMATIC_GRADIENT_TEXT",
        "CHROMATIC_HERO_GLOW_ORB",
        "TYPO_REFLEXIVE_SINGLE_STACK",
        "TYPO_CENTERED_WALL",
        "SURFACE_BLUR_OVERUSE",
        "LAYOUT_ROUNDED_BENTO_SLOP",
        "LAYOUT_SAAS_CLONE_SEQUENCE",
        "ORNAMENTAL_EMOJI",
        "VERBAL_CLICHE",
        "VERBAL_FAKE_TESTIMONIAL",
        "INTERACTION_DECORATIVE_MOTION",
        "INTERACTION_CONIC_BEAM_BORDER",
        "INTERACTION_FLOATING_AI_CHAT",
    }
)

ALLOWED_CONFIG_KEYS: frozenset[str] = frozenset(
    {
        "minScore",
        "mode",
        "ignorePaths",
        "thresholds",
        "allowFonts",
        "allowColors",
        "allowPhrases",
        "ruleOverrides",
    }
)

ALLOWED_THRESHOLD_KEYS: frozenset[str] = frozenset(
    {
        "roundedBentoPerFile",
        "roundedBentoBundleDensity",
        "backdropBlurPerFile",
        "backdropBlurBundleDensity",
        "accentClusterMinHits",
    }
)

ALLOWED_MODES: frozenset[str] = frozenset({"full", "lite"})
ALLOWED_OVERRIDE_ACTIONS: frozenset[str] = frozenset({"off", "warn", "error"})

# Domain 1: Chromatic Slop
CLICHE_ACCENT_HEXES: tuple[str, ...] = (
    "#6366f1",  # Tailwind indigo-500
    "#4f46e5",  # Tailwind indigo-600
    "#818cf8",  # Tailwind indigo-400
    "#8b5cf6",  # Tailwind violet-500
    "#7c3aed",  # Tailwind violet-600
    "#a855f7",  # Tailwind purple-500
    "#9333ea",  # Tailwind purple-600
    "#c084fc",  # Tailwind purple-400
    "#ec4899",  # Tailwind pink-500
    "#d946ef",  # Tailwind fuchsia-500
)

CLICHE_DARK_SLATE_HEXES: tuple[str, ...] = (
    "#0f172a",  # Tailwind slate-900
    "#020617",  # Tailwind slate-950
    "#0b0f19",  # Generic dark AI template bg
    "#09090b",  # Tailwind zinc-950
    "#111827",  # Tailwind gray-900
    "#030712",  # Tailwind gray-950
)

CLICHE_ACCENT_CLASS_RE = re.compile(
    r"\b(?:bg|text|from|via|to|border|ring)-(?:indigo|violet|purple|fuchsia|pink)-(?:400|500|600)\b",
    re.IGNORECASE,
)

CLICHE_DARK_SLATE_CLASS_RE = re.compile(
    r"\b(?:bg|from)-(?:slate|zinc|gray)-(?:900|950)\b",
    re.IGNORECASE,
)

GRADIENT_CLIP_TEXT_RE = re.compile(
    r"(?:-webkit-)?background-clip\s*:\s*text|\bbg-clip-text\b",
    re.IGNORECASE,
)

LINEAR_GRADIENT_RE = re.compile(
    r"\blinear-gradient\s*\(|\bbg-gradient-to-(?:r|l|t|b|tr|tl|br|bl)\b",
    re.IGNORECASE,
)

RADIAL_GLOW_CSS_RE = re.compile(
    r"radial-gradient\s*\([^)]*(?:#6366f1|#8b5cf6|#a855f7|#ec4899|#06b6d4|"
    r"rgba\(\s*(?:99|124|139|168|236|6)\s*,|indigo|violet|purple|fuchsia|cyan)",
    re.IGNORECASE,
)

TAILWIND_GLOW_ORB_RE = re.compile(
    r"(?=.*\bblur-(?:2xl|3xl)\b)(?=.*\brounded-full\b)"
    r"(?=.*\b(?:indigo|violet|purple|fuchsia|pink|cyan)-\d{3}\b)",
    re.IGNORECASE,
)

# Domain 2: Typographic Slop
REFLEXIVE_DEFAULT_FONTS: tuple[str, ...] = (
    "inter",
    "space grotesk",
    "plus jakarta sans",
    "poppins",
    "roboto",
)

FONT_DECLARATION_RE = re.compile(
    r"""(?:font-family\s*:\s*([^;}\n]+)|"(?:fontFamily|font-family|display|ui|body|sans|serif|mono)"\s*:\s*["'\[]\s*([^"'\]]+))""",
    re.IGNORECASE,
)

CONTRASTING_FONT_CUES: tuple[str, ...] = (
    "serif",
    "monospace",
    "ui-monospace",
    "ui-serif",
    "newsreader",
    "fraunces",
    "instrument serif",
    "playfair",
    "garamond",
    "baskerville",
    "georgia",
    "iowan",
    "source serif",
    "ibm plex mono",
    "ibm plex serif",
    "jetbrains mono",
    "fira code",
    "berkeley mono",
    "space mono",
    "sfmono-regular",
    "consolas",
    "menlo",
    "bodoni",
    "caslon",
    "editorial",
    "monument",
    "syne",
    "unbounded",
    "archivo",
)

CENTERED_LONG_P_RE = re.compile(
    r"<p\b[^>]*(?:text-center|text-align\s*:\s*center)[^>]*>(.*?)</p>",
    re.IGNORECASE | re.DOTALL,
)

# Domain 3: Layout & Surface Slop
BACKDROP_BLUR_RE = re.compile(
    r"(?:-webkit-)?backdrop-filter\s*:\s*[^;}\n]*blur\(|\bbackdrop-blur(?:-(?:sm|md|lg|xl|2xl|3xl))?\b",
    re.IGNORECASE,
)

ROUNDED_BENTO_RE = re.compile(
    r"\brounded-(?:2xl|3xl)\b|border-radius\s*:\s*(?:16|20|24)px\b",
    re.IGNORECASE,
)

SAAS_CLONE_MARKERS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("most-popular-tier", re.compile(r"\bmost\s+popular\b", re.IGNORECASE)),
    (
        "trusted-by-logo-strip",
        re.compile(r"\btrusted\s+by\s+\d[\d,+]*\s*(?:teams|companies|brands|users)\b", re.IGNORECASE),
    ),
    (
        "generic-dual-cta",
        re.compile(r"\bget\s+started\s+free\b", re.IGNORECASE),
    ),
    (
        "pill-announcement-badge",
        re.compile(r"\b(?:introducing|announcing)\s+[A-Za-z0-9 ._-]{1,30}\s*(?:v?\d+\.\d+|ai)\b", re.IGNORECASE),
    ),
)

# Domain 4: Ornamental Emoji Slop (ASCII-safe labels for Windows/POSIX terminals)
ORNAMENTAL_EMOJIS: tuple[tuple[str, str], ...] = (
    ("\u2728", "U+2728 (sparkles)"),
    ("\U0001f680", "U+1F680 (rocket)"),
    ("\u26a1", "U+26A1 (lightning)"),
    ("\U0001f525", "U+1F525 (fire)"),
    ("\U0001f4a1", "U+1F4A1 (lightbulb)"),
    ("\U0001f3af", "U+1F3AF (bullseye)"),
)

# Domain 5: Verbal & Copy Slop
VERBAL_CLICHE_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("supercharge", re.compile(r"\bsupercharge(?:d|s|ing)?\b", re.IGNORECASE)),
    ("elevate your", re.compile(r"\belevate\s+your\b", re.IGNORECASE)),
    ("revolutionize", re.compile(r"\brevolutioniz(?:e|ed|es|ing)\b", re.IGNORECASE)),
    ("unlock the power", re.compile(r"\bunlock\s+the\s+power(?:\s+of)?\b", re.IGNORECASE)),
    ("unleash the power", re.compile(r"\bunleash\s+the\s+power(?:\s+of)?\b", re.IGNORECASE)),
    ("harness the power", re.compile(r"\bharness\s+the\s+power(?:\s+of)?\b", re.IGNORECASE)),
    ("seamless", re.compile(r"\bseamless(?:ly)?\b", re.IGNORECASE)),
    ("cutting-edge", re.compile(r"\bcutting[-\s]edge\b", re.IGNORECASE)),
    ("next-generation", re.compile(r"\bnext[-\s]generation\b", re.IGNORECASE)),
    ("game-changing", re.compile(r"\bgame[-\s]chang(?:ing|er)\b", re.IGNORECASE)),
    ("transform your workflow", re.compile(r"\btransform\s+your\s+workflow\b", re.IGNORECASE)),
    ("empowering teams", re.compile(r"\bempower(?:ing|s)?\s+(?:your\s+)?teams?\b", re.IGNORECASE)),
    ("delve into", re.compile(r"\bdelve\s+into\b", re.IGNORECASE)),
    ("tapestry of", re.compile(r"\btapestry\s+of\b", re.IGNORECASE)),
    ("holistic solution", re.compile(r"\bholistic\s+(?:solution|platform|approach|ecosystem)\b", re.IGNORECASE)),
    ("streamline effortlessly", re.compile(r"\b(?:streamline\s+effortlessly|effortlessly\s+streamline)\b", re.IGNORECASE)),
)

FAKE_TESTIMONIAL_RE = re.compile(
    r"\b(?:VP\s+of\s+Innovation|TechCorp|AcmeFlow|NexusAI|Sarah\s+J\.|Alex\s+M\.|"
    r"completely\s+transformed\s+our\s+workflow)\b",
    re.IGNORECASE,
)

# Domain 6: Interaction & UX Slop
DECORATIVE_BOUNCE_RE = re.compile(r"\banimate-bounce\b", re.IGNORECASE)
DECORATIVE_PULSE_RE = re.compile(r"\banimate-pulse\b", re.IGNORECASE)
SKELETON_CONTEXT_RE = re.compile(r"\b(?:skeleton|shimmer|loading|placeholder-row)\b", re.IGNORECASE)
INFINITE_FLOAT_KEYFRAME_RE = re.compile(
    r"animation\s*:[^;}\n]*(?:float|bob|bounce)[^;}\n]*infinite",
    re.IGNORECASE,
)
CONIC_ANIMATED_BORDER_RE = re.compile(
    r"conic-gradient\s*\(",
    re.IGNORECASE,
)
FLOATING_AI_CHAT_RE = re.compile(
    r"(?=.*(?:position\s*:\s*fixed|\bfixed\b[^\"'\n]*\bbottom-))"
    r"(?=.*(?:ask\s+ai|ai\s+assistant|ai-chat-bubble|copilot-fab))",
    re.IGNORECASE,
)

# ---------------------------------------------------------------------------
# Data Structures
# ---------------------------------------------------------------------------


@dataclass
class SlopFinding:
    domain: str
    rule_id: str
    severity: str  # "high" | "medium" | "low" | "warning"
    penalty: int
    target: str
    message: str
    evidence: list[str] = field(default_factory=list)


@dataclass
class LineagePillarResult:
    pillar_id: str
    name: str
    passed: bool
    evidence: str
    missing_reason: str = ""


@dataclass
class LineageReport:
    path: str
    files_scanned: list[str]
    ok: bool
    pillars: list[LineagePillarResult]


@dataclass
class ThresholdConfig:
    rounded_bento_per_file: int = 4
    rounded_bento_bundle_density: float = 2.5
    backdrop_blur_per_file: int = 3
    backdrop_blur_bundle_density: float = 1.5
    accent_cluster_min_hits: int = 2


@dataclass
class RuleOverride:
    action: str  # "off" | "warn" | "error"
    rationale: str = ""


@dataclass
class AuditConfig:
    source_path: str | None = None
    base_dir: Path | None = None
    min_score: int | None = None
    mode: str | None = None
    ignore_paths: list[str] = field(default_factory=list)
    thresholds: ThresholdConfig = field(default_factory=ThresholdConfig)
    allow_fonts: dict[str, tuple[str, str]] = field(default_factory=dict)
    allow_colors: dict[str, tuple[str, str]] = field(default_factory=dict)
    allow_phrases: dict[str, tuple[str, str]] = field(default_factory=dict)
    rule_overrides: dict[str, RuleOverride] = field(default_factory=dict)


@dataclass
class AuditReport:
    ok: bool
    score: int | None
    min_score: int
    files_scanned: list[str]
    files_skipped: list[str]
    total_penalty: int
    findings: list[SlopFinding]
    warnings: list[SlopFinding] = field(default_factory=list)
    suppressed: list[dict[str, str]] = field(default_factory=list)
    config_used: str | None = None
    mode: str | None = None
    ignored_lines: int = 0
    lineage: LineageReport | None = None


# ---------------------------------------------------------------------------
# Project Configuration (.desforgerc.json) Discovery & Strict Validation
# ---------------------------------------------------------------------------


class ConfigValidationError(ValueError):
    """Raised when a .desforgerc.json file cannot be parsed or violates schema rules."""


def _is_strict_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _is_strict_number(value: Any) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def _validate_rationale(value: Any, context: str) -> str:
    if not isinstance(value, str):
        raise ConfigValidationError(
            f"{context}: 'rationale' is required and must be a string with at least "
            f"{MIN_RATIONALE_CHARS} non-whitespace characters."
        )
    non_ws_len = len("".join(value.split()))
    if non_ws_len < MIN_RATIONALE_CHARS:
        raise ConfigValidationError(
            f"{context}: 'rationale' must contain at least {MIN_RATIONALE_CHARS} "
            f"non-whitespace characters (got {non_ws_len})."
        )
    return value.strip()


def discover_config_file(raw_paths: list[str]) -> Path | None:
    """Walk upward from the common parent directory of target paths (or cwd) to find .desforgerc.json."""
    candidate_dirs: list[Path] = []
    for raw in raw_paths:
        p = Path(raw)
        if not p.exists():
            continue
        resolved = p.resolve()
        candidate_dirs.append(resolved.parent if resolved.is_file() else resolved)

    if candidate_dirs:
        try:
            start_dir = Path(os.path.commonpath([str(d) for d in candidate_dirs])).resolve()
        except ValueError:
            start_dir = Path.cwd().resolve()
    else:
        start_dir = Path.cwd().resolve()

    current = start_dir
    while True:
        candidate = current / CONFIG_FILENAME
        if candidate.is_file():
            return candidate.resolve()
        parent = current.parent
        if parent == current:
            return None
        current = parent


def _parse_allow_list(
    raw_list: Any,
    section_name: str,
    item_key: str,
    collapse_spaces: bool = False,
) -> dict[str, tuple[str, str]]:
    if not isinstance(raw_list, list):
        raise ConfigValidationError(f"'{section_name}' must be a JSON array of objects.")
    allowed_entry_keys = frozenset({item_key, "rationale"})
    parsed: dict[str, tuple[str, str]] = {}
    for idx, entry in enumerate(raw_list):
        ctx = f"{section_name}[{idx}]"
        if not isinstance(entry, dict):
            raise ConfigValidationError(f"{ctx}: entry must be a JSON object.")
        unknown = sorted(set(entry.keys()) - allowed_entry_keys)
        if unknown:
            raise ConfigValidationError(
                f"{ctx}: unknown key(s) {', '.join(unknown)}; allowed keys: {item_key}, rationale."
            )
        raw_val = entry.get(item_key)
        if not isinstance(raw_val, str) or not raw_val.strip():
            raise ConfigValidationError(f"{ctx}: '{item_key}' must be a non-empty string.")
        rationale = _validate_rationale(entry.get("rationale"), ctx)
        original = raw_val.strip()
        normalized = (
            " ".join(original.lower().split()) if collapse_spaces else original.lower()
        )
        parsed[normalized] = (original, rationale)
    return parsed


def load_config(config_path: Path) -> AuditConfig:
    """Load and strictly validate a .desforgerc.json project configuration file."""
    if not config_path.is_file():
        raise ConfigValidationError(f"Config file not found: '{config_path.as_posix()}'.")

    try:
        raw_text = read_text_utf8(config_path)
        data = json.loads(raw_text)
    except (OSError, json.JSONDecodeError) as exc:
        raise ConfigValidationError(
            f"Failed to parse JSON in '{config_path.as_posix()}': {exc}"
        ) from exc

    if not isinstance(data, dict):
        raise ConfigValidationError(
            f"Config root in '{config_path.as_posix()}' must be a JSON object."
        )

    unknown_top = sorted(set(data.keys()) - ALLOWED_CONFIG_KEYS)
    if unknown_top:
        raise ConfigValidationError(
            f"Unknown top-level key(s) in '{config_path.as_posix()}': {', '.join(unknown_top)}. "
            f"Allowed keys: {', '.join(sorted(ALLOWED_CONFIG_KEYS))}."
        )

    min_score: int | None = None
    if "minScore" in data:
        raw_min = data["minScore"]
        if not _is_strict_int(raw_min) or not (0 <= raw_min <= 100):
            raise ConfigValidationError("'minScore' must be an integer between 0 and 100.")
        min_score = raw_min

    mode: str | None = None
    if "mode" in data:
        raw_mode = data["mode"]
        if not isinstance(raw_mode, str) or raw_mode not in ALLOWED_MODES:
            raise ConfigValidationError(
                f"'mode' must be one of {sorted(ALLOWED_MODES)}, got {raw_mode!r}."
            )
        mode = raw_mode

    ignore_paths: list[str] = []
    if "ignorePaths" in data:
        raw_ignore = data["ignorePaths"]
        if not isinstance(raw_ignore, list) or not all(
            isinstance(item, str) and bool(item.strip()) for item in raw_ignore
        ):
            raise ConfigValidationError("'ignorePaths' must be a list of non-empty glob strings.")
        ignore_paths = [item.strip() for item in raw_ignore]

    thresholds = ThresholdConfig()
    if "thresholds" in data:
        raw_t = data["thresholds"]
        if not isinstance(raw_t, dict):
            raise ConfigValidationError("'thresholds' must be a JSON object.")
        unknown_t = sorted(set(raw_t.keys()) - ALLOWED_THRESHOLD_KEYS)
        if unknown_t:
            raise ConfigValidationError(
                f"Unknown key(s) in 'thresholds': {', '.join(unknown_t)}. "
                f"Allowed keys: {', '.join(sorted(ALLOWED_THRESHOLD_KEYS))}."
            )
        if "roundedBentoPerFile" in raw_t:
            val = raw_t["roundedBentoPerFile"]
            if not _is_strict_int(val) or val < 1:
                raise ConfigValidationError("'thresholds.roundedBentoPerFile' must be an integer >= 1.")
            thresholds.rounded_bento_per_file = val
        if "roundedBentoBundleDensity" in raw_t:
            val = raw_t["roundedBentoBundleDensity"]
            if not _is_strict_number(val) or val <= 0:
                raise ConfigValidationError(
                    "'thresholds.roundedBentoBundleDensity' must be a positive number."
                )
            thresholds.rounded_bento_bundle_density = float(val)
        if "backdropBlurPerFile" in raw_t:
            val = raw_t["backdropBlurPerFile"]
            if not _is_strict_int(val) or val < 1:
                raise ConfigValidationError("'thresholds.backdropBlurPerFile' must be an integer >= 1.")
            thresholds.backdrop_blur_per_file = val
        if "backdropBlurBundleDensity" in raw_t:
            val = raw_t["backdropBlurBundleDensity"]
            if not _is_strict_number(val) or val <= 0:
                raise ConfigValidationError(
                    "'thresholds.backdropBlurBundleDensity' must be a positive number."
                )
            thresholds.backdrop_blur_bundle_density = float(val)
        if "accentClusterMinHits" in raw_t:
            val = raw_t["accentClusterMinHits"]
            if not _is_strict_int(val) or val < 1:
                raise ConfigValidationError("'thresholds.accentClusterMinHits' must be an integer >= 1.")
            thresholds.accent_cluster_min_hits = val

    allow_fonts: dict[str, tuple[str, str]] = {}
    if "allowFonts" in data:
        allow_fonts = _parse_allow_list(data["allowFonts"], "allowFonts", "font")

    allow_colors: dict[str, tuple[str, str]] = {}
    if "allowColors" in data:
        allow_colors = _parse_allow_list(data["allowColors"], "allowColors", "value")

    allow_phrases: dict[str, tuple[str, str]] = {}
    if "allowPhrases" in data:
        allow_phrases = _parse_allow_list(
            data["allowPhrases"], "allowPhrases", "phrase", collapse_spaces=True
        )

    rule_overrides: dict[str, RuleOverride] = {}
    if "ruleOverrides" in data:
        raw_overrides = data["ruleOverrides"]
        if not isinstance(raw_overrides, dict):
            raise ConfigValidationError("'ruleOverrides' must be a JSON object mapping rule IDs.")
        allowed_override_keys = frozenset({"action", "rationale"})
        for rule_id, spec in raw_overrides.items():
            if rule_id not in KNOWN_RULE_IDS:
                raise ConfigValidationError(
                    f"ruleOverrides: unknown rule ID '{rule_id}'. "
                    f"Valid rule IDs: {', '.join(sorted(KNOWN_RULE_IDS))}."
                )
            ctx = f"ruleOverrides.{rule_id}"
            if not isinstance(spec, dict):
                raise ConfigValidationError(f"{ctx}: override must be a JSON object.")
            unknown_ov = sorted(set(spec.keys()) - allowed_override_keys)
            if unknown_ov:
                raise ConfigValidationError(
                    f"{ctx}: unknown key(s) {', '.join(unknown_ov)}; allowed keys: action, rationale."
                )
            action = spec.get("action")
            if not isinstance(action, str) or action not in ALLOWED_OVERRIDE_ACTIONS:
                raise ConfigValidationError(
                    f"{ctx}: 'action' must be one of {sorted(ALLOWED_OVERRIDE_ACTIONS)}, got {action!r}."
                )
            if action in ("off", "warn"):
                rationale = _validate_rationale(spec.get("rationale"), ctx)
            else:
                raw_rat = spec.get("rationale", "")
                if not isinstance(raw_rat, str):
                    raise ConfigValidationError(f"{ctx}: 'rationale' must be a string.")
                rationale = raw_rat.strip()
            rule_overrides[rule_id] = RuleOverride(action=action, rationale=rationale)

    resolved_cfg = config_path.resolve()
    return AuditConfig(
        source_path=config_path.as_posix(),
        base_dir=resolved_cfg.parent,
        min_score=min_score,
        mode=mode,
        ignore_paths=ignore_paths,
        thresholds=thresholds,
        allow_fonts=allow_fonts,
        allow_colors=allow_colors,
        allow_phrases=allow_phrases,
        rule_overrides=rule_overrides,
    )


# ---------------------------------------------------------------------------
# File Discovery & Reading Helpers
# ---------------------------------------------------------------------------


def read_text_utf8(path: Path) -> str:
    raw = path.read_text(encoding="utf-8-sig", errors="replace")
    return raw.replace("\r\n", "\n").replace("\r", "\n")


def _normalize_glob_pattern(pattern: str) -> str:
    cleaned = pattern.strip().replace("\\", "/")
    while cleaned.startswith("./"):
        cleaned = cleaned[2:]
    return cleaned


def _matches_ignore_pattern(rel_posix_path: str, pattern: str) -> bool:
    rel = rel_posix_path.replace("\\", "/")
    while rel.startswith("./"):
        rel = rel[2:]
    pat = _normalize_glob_pattern(pattern)
    if not pat:
        return False
    if fnmatch.fnmatchcase(rel, pat):
        return True
    if pat.startswith("**/") and fnmatch.fnmatchcase(rel, pat[3:]):
        return True
    if pat.endswith("/**"):
        prefix = pat[:-3]
        if rel == prefix or rel.startswith(prefix + "/"):
            return True
    return False


def _is_ignored_by_config(
    file_path: Path,
    config: AuditConfig | None,
    scan_root: Path | None = None,
) -> bool:
    if config is None or not config.ignore_paths:
        return False

    resolved = file_path.resolve()
    candidate_rel_paths: list[str] = []
    bases: list[Path] = []
    if config.base_dir is not None:
        bases.append(config.base_dir.resolve())
    if scan_root is not None:
        bases.append(scan_root.resolve())
    bases.append(Path.cwd().resolve())

    for base in bases:
        try:
            rel = resolved.relative_to(base).as_posix()
        except ValueError:
            continue
        if rel not in candidate_rel_paths:
            candidate_rel_paths.append(rel)

    for rel in candidate_rel_paths:
        for pattern in config.ignore_paths:
            if _matches_ignore_pattern(rel, pattern):
                return True
    return False


def _is_meta_slop_doc(path: Path, text: str, explicit_file: bool) -> bool:
    if IGNORE_FILE_PRAGMA in text[:1024]:
        return True
    if explicit_file:
        return False
    posix = path.as_posix().lower()
    if "ai-slop-taxonomy" in posix:
        return True
    if "/creative-direction-anti-slop/references/" in posix:
        return True
    if posix.endswith("/creative-direction-anti-slop/skill.md"):
        return True
    return False


def discover_audit_files(
    raw_paths: list[str],
    strict_all: bool = False,
    config: AuditConfig | None = None,
) -> tuple[list[Path], list[str], list[str]]:
    """Return (files_to_audit, skipped_files, missing_inputs)."""
    collected: list[Path] = []
    skipped: list[str] = []
    missing: list[str] = []
    seen: set[Path] = set()

    active_config_resolved: Path | None = None
    if config is not None and config.source_path is not None:
        active_config_resolved = Path(config.source_path).resolve()

    for raw in raw_paths:
        p = Path(raw)
        if not p.exists():
            missing.append(raw)
            continue
        if p.is_file():
            resolved = p.resolve()
            if resolved in seen:
                continue
            seen.add(resolved)
            if p.suffix.lower() not in SUPPORTED_EXTENSIONS:
                skipped.append(p.as_posix())
                continue
            if resolved == active_config_resolved or (
                not strict_all and p.name == CONFIG_FILENAME
            ):
                skipped.append(p.as_posix())
                continue
            if _is_ignored_by_config(p, config=config, scan_root=None):
                skipped.append(p.as_posix())
                continue
            text = read_text_utf8(p)
            if not strict_all and _is_meta_slop_doc(p, text, explicit_file=True):
                skipped.append(p.as_posix())
                continue
            collected.append(p)
        elif p.is_dir():
            for child in sorted(p.rglob("*")):
                if not child.is_file():
                    continue
                if any(part in SKIP_DIRS for part in child.relative_to(p).parts):
                    continue
                if child.suffix.lower() not in SUPPORTED_EXTENSIONS:
                    continue
                resolved = child.resolve()
                if resolved in seen:
                    continue
                seen.add(resolved)
                if resolved == active_config_resolved or child.name == CONFIG_FILENAME:
                    skipped.append(child.as_posix())
                    continue
                if _is_ignored_by_config(child, config=config, scan_root=p):
                    skipped.append(child.as_posix())
                    continue
                text = read_text_utf8(child)
                if not strict_all and _is_meta_slop_doc(child, text, explicit_file=False):
                    skipped.append(child.as_posix())
                    continue
                collected.append(child)

    return collected, skipped, missing


# ---------------------------------------------------------------------------
# Slop Detection Engine
# ---------------------------------------------------------------------------


def _line_snippet(line: str, limit: int = 96) -> str:
    compact = " ".join(line.strip().split())
    if len(compact) <= limit:
        return compact
    return compact[: limit - 3] + "..."


def _match_allowed_color(
    token: str, allowed_colors: dict[str, tuple[str, str]]
) -> tuple[str, str, str] | None:
    """Return (normalized_key, original_value, rationale) if token is exempted by allowColors."""
    if not allowed_colors:
        return None
    low = token.strip().lower()
    if low in allowed_colors:
        orig, rationale = allowed_colors[low]
        return low, orig, rationale
    if not low.startswith("#"):
        for key, (orig, rationale) in allowed_colors.items():
            if not key.startswith("#") and low.endswith("-" + key):
                return key, orig, rationale
    return None


def _prioritize_hotspot_evidence(
    hits: list[str], counts_by_file: dict[str, int], limit: int = 5
) -> list[str]:
    if not hits or not counts_by_file:
        return hits[:limit]
    hotspot_file = max(counts_by_file.items(), key=lambda item: item[1])[0]
    hotspot_hits = [h for h in hits if h.startswith(hotspot_file + ":")]
    other_hits = [h for h in hits if not h.startswith(hotspot_file + ":")]
    return (hotspot_hits + other_hits)[:limit]


def audit_files(
    file_paths: list[Path],
    min_score: int = DEFAULT_MIN_SCORE,
    skipped_files: list[str] | None = None,
    config: AuditConfig | None = None,
    strict_all: bool = False,
) -> AuditReport:
    thresholds = config.thresholds if config is not None else ThresholdConfig()
    allowed_fonts = config.allow_fonts if config is not None else {}
    allowed_colors = config.allow_colors if config is not None else {}
    allowed_phrases = config.allow_phrases if config is not None else {}
    rule_overrides = config.rule_overrides if config is not None else {}

    raw_findings: list[SlopFinding] = []
    scanned_labels: list[str] = []
    ignored_lines_count = 0

    markup_style_files = max(
        1,
        sum(1 for p in file_paths if p.suffix.lower() in MARKUP_STYLE_EXTENSIONS),
    )

    # Cross-file aggregators for structural and chromatic co-occurrence rules
    accent_hits: list[str] = []
    dark_slate_hits: list[str] = []
    gradient_text_hits: list[str] = []
    glow_orb_hits: list[str] = []

    reflexive_fonts_seen: set[str] = set()
    reflexive_font_locs: list[str] = []
    contrasting_fonts_seen: set[str] = set()
    centered_p_hits: list[str] = []

    backdrop_blur_hits: list[str] = []
    backdrop_blur_by_file: dict[str, int] = {}
    rounded_bento_hits: list[str] = []
    rounded_bento_by_file: dict[str, int] = {}
    saas_clone_signals: dict[str, str] = {}

    emoji_hits: list[str] = []
    verbal_hits_by_phrase: dict[str, list[str]] = {}
    fake_testimonial_hits: list[str] = []

    decorative_motion_hits: list[str] = []
    conic_border_hits: list[str] = []
    floating_ai_chat_hits: list[str] = []

    # Documented exemption trackers for transparent audit reporting
    exempt_fonts: dict[str, dict[str, Any]] = {}
    exempt_colors: dict[str, dict[str, Any]] = {}
    exempt_phrases: dict[str, dict[str, Any]] = {}

    for path in file_paths:
        label = path.as_posix()
        scanned_labels.append(label)
        text = read_text_utf8(path)
        raw_lines = text.split("\n")

        # Apply line-level ignore pragma while preserving exact 1-based line numbers
        lines: list[str] = []
        for raw_line in raw_lines:
            if not strict_all and IGNORE_LINE_PRAGMA in raw_line:
                ignored_lines_count += 1
                lines.append("")
            else:
                lines.append(raw_line)
        effective_text = "\n".join(lines)
        lower_text = effective_text.lower()

        # Check file-level gradient text co-occurrence
        has_bg_clip_text = bool(GRADIENT_CLIP_TEXT_RE.search(effective_text))
        has_linear_grad = bool(LINEAR_GRADIENT_RE.search(effective_text))
        if has_bg_clip_text and has_linear_grad:
            for idx, line in enumerate(lines, start=1):
                if GRADIENT_CLIP_TEXT_RE.search(line):
                    gradient_text_hits.append(f"{label}:{idx}: {_line_snippet(line)}")
                    break

        # Check file-level animated conic border
        if CONIC_ANIMATED_BORDER_RE.search(effective_text) and (
            "@keyframes" in lower_text or "animation:" in lower_text or "animation :" in lower_text
        ):
            for idx, line in enumerate(lines, start=1):
                if CONIC_ANIMATED_BORDER_RE.search(line):
                    conic_border_hits.append(f"{label}:{idx}: {_line_snippet(line)}")
                    break

        # Check centered long <p> paragraphs (HTML/JSX/TSX)
        for match in CENTERED_LONG_P_RE.finditer(effective_text):
            inner_plain = re.sub(r"<[^>]+>", " ", match.group(1))
            inner_plain = " ".join(inner_plain.split())
            if len(inner_plain) > 160:
                line_no = effective_text.count("\n", 0, match.start()) + 1
                centered_p_hits.append(
                    f"{label}:{line_no}: centered paragraph ({len(inner_plain)} chars)"
                )

        # Check SaaS clone structural markers
        for marker_name, marker_re in SAAS_CLONE_MARKERS:
            if marker_name not in saas_clone_signals:
                m = marker_re.search(effective_text)
                if m:
                    line_no = effective_text.count("\n", 0, m.start()) + 1
                    saas_clone_signals[marker_name] = f"{label}:{line_no}: {m.group(0)}"

        # Line-by-line scans
        for idx, line in enumerate(lines, start=1):
            if not line:
                continue
            lower_line = line.lower()

            # 1A. Chromatic cliché hexes and Tailwind classes
            for hx in CLICHE_ACCENT_HEXES:
                if hx in lower_line:
                    color_ex = _match_allowed_color(hx, allowed_colors)
                    if color_ex is not None:
                        c_key, c_orig, c_rat = color_ex
                        rec = exempt_colors.setdefault(
                            c_key,
                            {"value": c_orig, "rationale": c_rat, "count": 0, "first": f"{label}:{idx}"},
                        )
                        rec["count"] += 1
                    else:
                        accent_hits.append(f"{label}:{idx}: {hx}")
            for m in CLICHE_ACCENT_CLASS_RE.finditer(line):
                cls_val = m.group(0)
                color_ex = _match_allowed_color(cls_val, allowed_colors)
                if color_ex is not None:
                    c_key, c_orig, c_rat = color_ex
                    rec = exempt_colors.setdefault(
                        c_key,
                        {"value": c_orig, "rationale": c_rat, "count": 0, "first": f"{label}:{idx}"},
                    )
                    rec["count"] += 1
                else:
                    accent_hits.append(f"{label}:{idx}: {cls_val}")

            for hx in CLICHE_DARK_SLATE_HEXES:
                if hx in lower_line:
                    color_ex = _match_allowed_color(hx, allowed_colors)
                    if color_ex is not None:
                        c_key, c_orig, c_rat = color_ex
                        rec = exempt_colors.setdefault(
                            c_key,
                            {"value": c_orig, "rationale": c_rat, "count": 0, "first": f"{label}:{idx}"},
                        )
                        rec["count"] += 1
                    else:
                        dark_slate_hits.append(f"{label}:{idx}: {hx}")
            for m in CLICHE_DARK_SLATE_CLASS_RE.finditer(line):
                cls_val = m.group(0)
                color_ex = _match_allowed_color(cls_val, allowed_colors)
                if color_ex is not None:
                    c_key, c_orig, c_rat = color_ex
                    rec = exempt_colors.setdefault(
                        c_key,
                        {"value": c_orig, "rationale": c_rat, "count": 0, "first": f"{label}:{idx}"},
                    )
                    rec["count"] += 1
                else:
                    dark_slate_hits.append(f"{label}:{idx}: {cls_val}")

            # 1B. Hero glow orb
            if RADIAL_GLOW_CSS_RE.search(line) or TAILWIND_GLOW_ORB_RE.search(line):
                glow_orb_hits.append(f"{label}:{idx}: {_line_snippet(line)}")

            # 2A. Typography font family analysis
            for fm in FONT_DECLARATION_RE.finditer(line):
                raw_stack = (fm.group(1) or fm.group(2) or "").lower()
                stack_without_sans_serif = re.sub(r"\bsans-serif\b", "", raw_stack)
                for default_font in REFLEXIVE_DEFAULT_FONTS:
                    if re.search(rf"\b{re.escape(default_font)}\b", raw_stack):
                        if default_font in allowed_fonts:
                            f_orig, f_rat = allowed_fonts[default_font]
                            rec = exempt_fonts.setdefault(
                                default_font,
                                {"font": f_orig, "rationale": f_rat, "count": 0, "first": f"{label}:{idx}"},
                            )
                            rec["count"] += 1
                        else:
                            reflexive_fonts_seen.add(default_font)
                            reflexive_font_locs.append(f"{label}:{idx}: {default_font}")
                for contrast_cue in CONTRASTING_FONT_CUES:
                    if re.search(rf"\b{re.escape(contrast_cue)}\b", stack_without_sans_serif):
                        contrasting_fonts_seen.add(contrast_cue)

            # 3C. Backdrop blur frequency (per-file + bundle)
            for _ in BACKDROP_BLUR_RE.finditer(line):
                backdrop_blur_hits.append(f"{label}:{idx}: {_line_snippet(line)}")
                backdrop_blur_by_file[label] = backdrop_blur_by_file.get(label, 0) + 1

            # 3D. Uniform rounded-2xl / rounded-3xl bento density (per-file + bundle)
            for _ in ROUNDED_BENTO_RE.finditer(line):
                rounded_bento_hits.append(f"{label}:{idx}: {_line_snippet(line)}")
                rounded_bento_by_file[label] = rounded_bento_by_file.get(label, 0) + 1

            # 4A. Ornamental emojis
            for emoji_char, emoji_label in ORNAMENTAL_EMOJIS:
                if emoji_char in line:
                    emoji_hits.append(f"{label}:{idx}: {emoji_label}")

            # 5A. Verbal clichés
            for phrase_label, phrase_re in VERBAL_CLICHE_PATTERNS:
                pm = phrase_re.search(line)
                if pm:
                    label_low = phrase_label.lower()
                    matched_low = " ".join(pm.group(0).strip().lower().split())
                    phrase_ex_key: str | None = None
                    if label_low in allowed_phrases:
                        phrase_ex_key = label_low
                    elif matched_low in allowed_phrases:
                        phrase_ex_key = matched_low
                    if phrase_ex_key is not None:
                        p_orig, p_rat = allowed_phrases[phrase_ex_key]
                        rec = exempt_phrases.setdefault(
                            phrase_ex_key,
                            {"phrase": p_orig, "rationale": p_rat, "count": 0, "first": f"{label}:{idx}"},
                        )
                        rec["count"] += 1
                    else:
                        verbal_hits_by_phrase.setdefault(phrase_label, []).append(
                            f"{label}:{idx}: {_line_snippet(line)}"
                        )

            # 5C. Fake testimonials
            if FAKE_TESTIMONIAL_RE.search(line):
                fake_testimonial_hits.append(f"{label}:{idx}: {_line_snippet(line)}")

            # 6A. Decorative bounce/pulse/float
            if DECORATIVE_BOUNCE_RE.search(line):
                decorative_motion_hits.append(f"{label}:{idx}: animate-bounce")
            elif DECORATIVE_PULSE_RE.search(line) and not SKELETON_CONTEXT_RE.search(line):
                decorative_motion_hits.append(f"{label}:{idx}: decorative animate-pulse")
            elif INFINITE_FLOAT_KEYFRAME_RE.search(line):
                decorative_motion_hits.append(f"{label}:{idx}: infinite float animation")

            # 6C. Floating AI chat bubble
            if FLOATING_AI_CHAT_RE.search(line):
                floating_ai_chat_hits.append(f"{label}:{idx}: {_line_snippet(line)}")

    # --- Assemble Weighted Findings ---

    # Domain 1: Chromatic
    if accent_hits and dark_slate_hits:
        raw_findings.append(
            SlopFinding(
                domain="chromatic",
                rule_id="CHROMATIC_CLICHE_PALETTE",
                severity="high",
                penalty=18,
                target="bundle",
                message=(
                    f"Reflexive Indigo/Violet/Pink accent ({len(accent_hits)} hit(s)) paired with "
                    f"generic dark slate surface ({len(dark_slate_hits)} hit(s))."
                ),
                evidence=(accent_hits[:3] + dark_slate_hits[:3]),
            )
        )
    elif len(accent_hits) >= thresholds.accent_cluster_min_hits:
        raw_findings.append(
            SlopFinding(
                domain="chromatic",
                rule_id="CHROMATIC_CLICHE_PALETTE",
                severity="medium",
                penalty=8,
                target="bundle",
                message=(
                    f"Cluster of default Tailwind Indigo/Violet/Pink cliché accents ({len(accent_hits)} hit(s), "
                    f"threshold >= {thresholds.accent_cluster_min_hits}) without documented chromatic differentiation."
                ),
                evidence=accent_hits[:5],
            )
        )

    if gradient_text_hits:
        raw_findings.append(
            SlopFinding(
                domain="chromatic",
                rule_id="CHROMATIC_GRADIENT_TEXT",
                severity="high",
                penalty=10,
                target=gradient_text_hits[0].split(":", 1)[0],
                message="Gradient-clipped headline text (`background-clip: text` + `linear-gradient`) detected.",
                evidence=gradient_text_hits[:5],
            )
        )

    if glow_orb_hits:
        raw_findings.append(
            SlopFinding(
                domain="chromatic",
                rule_id="CHROMATIC_HERO_GLOW_ORB",
                severity="medium",
                penalty=8,
                target=glow_orb_hits[0].split(":", 1)[0],
                message="Unmotivated radial purple/indigo/cyan hero glow orb detected.",
                evidence=glow_orb_hits[:5],
            )
        )

    # Domain 2: Typographic
    if reflexive_fonts_seen and not contrasting_fonts_seen:
        font_list = ", ".join(sorted(reflexive_fonts_seen))
        raw_findings.append(
            SlopFinding(
                domain="typographic",
                rule_id="TYPO_REFLEXIVE_SINGLE_STACK",
                severity="medium",
                penalty=10,
                target="bundle",
                message=(
                    f"Reflexive default sans stack ({font_list}) declared without contrasting "
                    "editorial serif, display, or technical monospace pairing."
                ),
                evidence=reflexive_font_locs[:5],
            )
        )

    if centered_p_hits:
        penalty = min(12, 6 * len(centered_p_hits))
        raw_findings.append(
            SlopFinding(
                domain="typographic",
                rule_id="TYPO_CENTERED_WALL",
                severity="medium",
                penalty=penalty,
                target=centered_p_hits[0].split(":", 1)[0],
                message=f"Center-aligned long body paragraph (> 160 chars) detected ({len(centered_p_hits)} hit(s)).",
                evidence=centered_p_hits[:5],
            )
        )

    # Domain 3: Surface & Layout (calibrated per-file + bundle-density thresholds)
    max_blur_per_file = max(backdrop_blur_by_file.values(), default=0)
    blur_bundle_density = len(backdrop_blur_hits) / markup_style_files
    if max_blur_per_file >= thresholds.backdrop_blur_per_file or (
        len(backdrop_blur_hits) >= 3
        and blur_bundle_density >= thresholds.backdrop_blur_bundle_density
    ):
        raw_findings.append(
            SlopFinding(
                domain="layout",
                rule_id="SURFACE_BLUR_OVERUSE",
                severity="medium",
                penalty=10,
                target="bundle",
                message=(
                    f"High-frequency glassmorphism blur detected ({len(backdrop_blur_hits)} hit(s) across "
                    f"{markup_style_files} markup/style file(s); peak {max_blur_per_file}/file vs limit "
                    f"{thresholds.backdrop_blur_per_file}, density {blur_bundle_density:.2f}/file vs limit "
                    f"{thresholds.backdrop_blur_bundle_density:.2f})."
                ),
                evidence=_prioritize_hotspot_evidence(backdrop_blur_hits, backdrop_blur_by_file, limit=5),
            )
        )

    max_bento_per_file = max(rounded_bento_by_file.values(), default=0)
    bento_bundle_density = len(rounded_bento_hits) / markup_style_files
    if max_bento_per_file >= thresholds.rounded_bento_per_file or (
        len(rounded_bento_hits) >= 4
        and bento_bundle_density >= thresholds.rounded_bento_bundle_density
    ):
        raw_findings.append(
            SlopFinding(
                domain="layout",
                rule_id="LAYOUT_ROUNDED_BENTO_SLOP",
                severity="medium",
                penalty=8,
                target="bundle",
                message=(
                    f"Repetitive uniform rounded-2xl/3xl (16px-24px) bento density detected "
                    f"({len(rounded_bento_hits)} hit(s) across {markup_style_files} markup/style file(s); "
                    f"peak {max_bento_per_file}/file vs limit {thresholds.rounded_bento_per_file}, "
                    f"density {bento_bundle_density:.2f}/file vs limit "
                    f"{thresholds.rounded_bento_bundle_density:.2f})."
                ),
                evidence=_prioritize_hotspot_evidence(rounded_bento_hits, rounded_bento_by_file, limit=5),
            )
        )

    if len(saas_clone_signals) >= 3 or (
        len(saas_clone_signals) >= 2 and len(rounded_bento_hits) >= 3 and bool(gradient_text_hits)
    ):
        raw_findings.append(
            SlopFinding(
                domain="layout",
                rule_id="LAYOUT_SAAS_CLONE_SEQUENCE",
                severity="high",
                penalty=10,
                target="bundle",
                message=(
                    f"Canonical LLM SaaS clone sequence detected ({len(saas_clone_signals)} template markers)."
                ),
                evidence=list(saas_clone_signals.values())[:5],
            )
        )

    # Domain 4: Ornamental Emojis
    if emoji_hits:
        penalty = min(16, 4 * len(emoji_hits))
        raw_findings.append(
            SlopFinding(
                domain="ornamental",
                rule_id="ORNAMENTAL_EMOJI",
                severity="high" if len(emoji_hits) >= 3 else "medium",
                penalty=penalty,
                target=emoji_hits[0].split(":", 1)[0],
                message=f"Raw ornamental emojis used in UI/copy ({len(emoji_hits)} hit(s)).",
                evidence=emoji_hits[:6],
            )
        )

    # Domain 5: Verbal Copy Slop
    if verbal_hits_by_phrase:
        unique_count = len(verbal_hits_by_phrase)
        penalty = min(24, 4 * unique_count)
        sample_evidence = [locs[0] for locs in list(verbal_hits_by_phrase.values())[:6]]
        matched_phrases = ", ".join(sorted(verbal_hits_by_phrase.keys()))
        raw_findings.append(
            SlopFinding(
                domain="verbal",
                rule_id="VERBAL_CLICHE",
                severity="high" if unique_count >= 3 else "medium",
                penalty=penalty,
                target="bundle",
                message=(
                    f"Hollow LLM marketing clichés detected ({unique_count} distinct phrase(s): "
                    f"{matched_phrases})."
                ),
                evidence=sample_evidence,
            )
        )

    if fake_testimonial_hits:
        raw_findings.append(
            SlopFinding(
                domain="verbal",
                rule_id="VERBAL_FAKE_TESTIMONIAL",
                severity="high",
                penalty=12,
                target=fake_testimonial_hits[0].split(":", 1)[0],
                message="Synthetic placeholder testimonial persona or cliché praise detected.",
                evidence=fake_testimonial_hits[:5],
            )
        )

    # Domain 6: Interaction & UX Slop
    if decorative_motion_hits:
        raw_findings.append(
            SlopFinding(
                domain="interaction",
                rule_id="INTERACTION_DECORATIVE_MOTION",
                severity="medium",
                penalty=8,
                target=decorative_motion_hits[0].split(":", 1)[0],
                message=(
                    f"Gratuitous decorative bounce/pulse/float animation detected "
                    f"({len(decorative_motion_hits)} hit(s))."
                ),
                evidence=decorative_motion_hits[:5],
            )
        )

    if conic_border_hits:
        raw_findings.append(
            SlopFinding(
                domain="interaction",
                rule_id="INTERACTION_CONIC_BEAM_BORDER",
                severity="medium",
                penalty=8,
                target=conic_border_hits[0].split(":", 1)[0],
                message="Animated rotating conic-gradient neon card border detected.",
                evidence=conic_border_hits[:5],
            )
        )

    if floating_ai_chat_hits:
        raw_findings.append(
            SlopFinding(
                domain="interaction",
                rule_id="INTERACTION_FLOATING_AI_CHAT",
                severity="medium",
                penalty=8,
                target=floating_ai_chat_hits[0].split(":", 1)[0],
                message="Unrequested fixed floating AI chat-assistant bubble detected.",
                evidence=floating_ai_chat_hits[:5],
            )
        )

    # --- Apply ruleOverrides & Transparently Record Suppressed Exceptions ---
    findings: list[SlopFinding] = []
    warnings: list[SlopFinding] = []
    suppressed: list[dict[str, str]] = []

    for key in sorted(exempt_fonts.keys()):
        rec = exempt_fonts[key]
        suppressed.append(
            {
                "rule_id": "TYPO_REFLEXIVE_SINGLE_STACK",
                "reason": rec["rationale"],
                "detail": (
                    f"Allowed font '{rec['font']}' exempted via allowFonts "
                    f"({rec['count']} occurrence(s), first at {rec['first']})."
                ),
            }
        )

    for key in sorted(exempt_colors.keys()):
        rec = exempt_colors[key]
        suppressed.append(
            {
                "rule_id": "CHROMATIC_CLICHE_PALETTE",
                "reason": rec["rationale"],
                "detail": (
                    f"Allowed color '{rec['value']}' exempted via allowColors "
                    f"({rec['count']} occurrence(s), first at {rec['first']})."
                ),
            }
        )

    for key in sorted(exempt_phrases.keys()):
        rec = exempt_phrases[key]
        suppressed.append(
            {
                "rule_id": "VERBAL_CLICHE",
                "reason": rec["rationale"],
                "detail": (
                    f"Allowed phrase '{rec['phrase']}' exempted via allowPhrases "
                    f"({rec['count']} occurrence(s), first at {rec['first']})."
                ),
            }
        )

    for finding in raw_findings:
        override = rule_overrides.get(finding.rule_id)
        if override is None or override.action == "error":
            findings.append(finding)
        elif override.action == "warn":
            warnings.append(
                SlopFinding(
                    domain=finding.domain,
                    rule_id=finding.rule_id,
                    severity="warning",
                    penalty=0,
                    target=finding.target,
                    message=f"{finding.message} [override=warn: {override.rationale}]",
                    evidence=list(finding.evidence),
                )
            )
        elif override.action == "off":
            suppressed.append(
                {
                    "rule_id": finding.rule_id,
                    "reason": override.rationale,
                    "detail": finding.message,
                }
            )

    total_penalty = sum(f.penalty for f in findings)
    score = max(0, 100 - total_penalty)
    return AuditReport(
        ok=score >= min_score,
        score=score,
        min_score=min_score,
        files_scanned=scanned_labels,
        files_skipped=list(skipped_files or []),
        total_penalty=total_penalty,
        findings=findings,
        warnings=warnings,
        suppressed=suppressed,
        config_used=config.source_path if config is not None else None,
        mode=config.mode if config is not None else None,
        ignored_lines=ignored_lines_count,
    )


# ---------------------------------------------------------------------------
# Research-First Creative Lineage Gate (--check-lineage)
# ---------------------------------------------------------------------------

CROSS_DOMAIN_DISCIPLINE_CUES: tuple[str, ...] = (
    "non-saas",
    "cross-domain",
    "architecture",
    "architectural",
    "cartography",
    "topographic",
    "print editorial",
    "print publishing",
    "industrial design",
    "metrology",
    "wayfinding",
    "oscilloscope",
    "horology",
    "cinema",
    "editorial monograph",
    "transit",
    "unigrid",
    "braun",
    "leica",
    "museum",
    "botanical",
    "packaging",
    "editorial",
)

TERRITORY_LABELS_RE = re.compile(
    r"\b(?:territory|direction|concept|option)\s+(?:[A-C1-3])\b",
    re.IGNORECASE,
)


def _extract_markdown_sections(text: str) -> list[tuple[str, str]]:
    """Return list of (heading_text, section_body) tuples from a Markdown doc."""
    sections: list[tuple[str, str]] = []
    current_heading = "__preamble__"
    buf: list[str] = []
    for line in text.split("\n"):
        if re.match(r"^#{1,4}\s+\S", line):
            sections.append((current_heading, "\n".join(buf).strip()))
            current_heading = re.sub(r"^#+\s*", "", line).strip()
            buf = []
        else:
            buf.append(line)
    sections.append((current_heading, "\n".join(buf).strip()))
    return sections


def _count_table_data_rows(text: str) -> int:
    rows = 0
    for line in text.split("\n"):
        stripped = line.strip()
        if stripped.startswith("|") and stripped.endswith("|"):
            # Skip markdown alignment separator lines like | :--- | :---: |
            if re.match(r"^\|[\s:\-|]+\|$", stripped):
                continue
            rows += 1
    return max(0, rows - 1)  # Subtract header row


def check_lineage(target_path: Path) -> LineageReport:
    md_files: list[Path] = []
    if target_path.is_file():
        md_files = [target_path]
    elif target_path.is_dir():
        md_files = sorted(
            p
            for p in target_path.rglob("*.md")
            if not any(part in SKIP_DIRS for part in p.relative_to(target_path).parts)
        )

    if not md_files:
        empty_pillars = [
            LineagePillarResult(
                pillar_id=f"P{i}",
                name=name,
                passed=False,
                evidence="",
                missing_reason=f"No markdown files found at '{target_path.as_posix()}'.",
            )
            for i, name in enumerate(
                (
                    "Brand Immersion & Cultural Study",
                    "Category Visual Saturation / Competitor Cliché Audit",
                    "Cross-Domain Reference Deconstruction",
                    "Divergent Exploration (3 Orthogonal Territories)",
                    "Concept-to-Token Decision Lineage Mapping",
                ),
                start=1,
            )
        ]
        return LineageReport(
            path=target_path.as_posix(),
            files_scanned=[],
            ok=False,
            pillars=empty_pillars,
        )

    combined_chunks: list[str] = []
    all_sections: list[tuple[str, str, str]] = []  # (file, heading, body)
    file_labels: list[str] = []

    for md in md_files:
        lbl = md.as_posix()
        file_labels.append(lbl)
        txt = read_text_utf8(md)
        combined_chunks.append(txt)
        for heading, body in _extract_markdown_sections(txt):
            all_sections.append((lbl, heading, body))

    combined_text = "\n\n".join(combined_chunks)
    combined_lower = combined_text.lower()

    pillars: list[LineagePillarResult] = []

    # Pillar 1: Brand Immersion & Cultural Study
    p1_re = re.compile(
        r"brand\s+immersion|cultural\s+(?:study|codes)|brand\s+essence|creative\s+tension|domain\s+artifact",
        re.IGNORECASE,
    )
    p1_matches = [
        (f, h, b)
        for f, h, b in all_sections
        if p1_re.search(h) and len(b.split()) >= 25
    ]
    if p1_matches:
        f, h, b = p1_matches[0]
        pillars.append(
            LineagePillarResult(
                pillar_id="P1",
                name="Brand Immersion & Cultural Study",
                passed=True,
                evidence=f"{f} -> '{h}' ({len(b.split())} words)",
            )
        )
    else:
        pillars.append(
            LineagePillarResult(
                pillar_id="P1",
                name="Brand Immersion & Cultural Study",
                passed=False,
                evidence="",
                missing_reason=(
                    "Missing substantive section (>= 25 words) documenting Brand Immersion, "
                    "Cultural Codes, Brand Essence, or Creative Tension."
                ),
            )
        )

    # Pillar 2: Category Visual Saturation / Competitor Cliché Audit
    p2_re = re.compile(
        r"visual\s+saturation|competitor\s+(?:audit|clich[eé]|matrix|saturation)|category\s+(?:saturation|clich[eé]|visual)",
        re.IGNORECASE,
    )
    p2_matches = [
        (f, h, b)
        for f, h, b in all_sections
        if p2_re.search(h) and (len(b.split()) >= 25 or _count_table_data_rows(b) >= 3)
    ]
    if p2_matches:
        f, h, b = p2_matches[0]
        rows = _count_table_data_rows(b)
        pillars.append(
            LineagePillarResult(
                pillar_id="P2",
                name="Category Visual Saturation / Competitor Cliché Audit",
                passed=True,
                evidence=f"{f} -> '{h}' ({rows} table row(s), {len(b.split())} words)",
            )
        )
    else:
        pillars.append(
            LineagePillarResult(
                pillar_id="P2",
                name="Category Visual Saturation / Competitor Cliché Audit",
                passed=False,
                evidence="",
                missing_reason=(
                    "Missing substantive Category Visual Saturation / Competitor Cliché Audit "
                    "section mapping category incumbents and occupied tropes."
                ),
            )
        )

    # Pillar 3: Cross-Domain Reference Deconstruction (non-SaaS disciplines required)
    p3_re = re.compile(
        r"reference\s+deconstruction|deconstruction\s+(?:board|entries|analysis)|cross[-\s]domain\s+reference|structural\s+(?:deconstruction|axes)",
        re.IGNORECASE,
    )
    p3_sections = [
        (f, h, b)
        for f, h, b in all_sections
        if p3_re.search(h) or (re.search(r"\bREF-0?[1-9]\b", h) and len(b.split()) >= 20)
    ]
    cross_domain_hits = sorted(
        {cue for cue in CROSS_DOMAIN_DISCIPLINE_CUES if re.search(rf"\b{re.escape(cue)}\b", combined_lower)}
    )
    if p3_sections and len(cross_domain_hits) >= 2:
        f, h, _ = p3_sections[0]
        pillars.append(
            LineagePillarResult(
                pillar_id="P3",
                name="Cross-Domain Reference Deconstruction",
                passed=True,
                evidence=(
                    f"{f} -> '{h}' (cross-domain disciplines: {', '.join(cross_domain_hits[:5])})"
                ),
            )
        )
    else:
        pillars.append(
            LineagePillarResult(
                pillar_id="P3",
                name="Cross-Domain Reference Deconstruction",
                passed=False,
                evidence="",
                missing_reason=(
                    "Missing Cross-Domain Reference Deconstruction with explicit non-SaaS "
                    "disciplines (architecture, print editorial, industrial design, cartography, wayfinding)."
                ),
            )
        )

    # Pillar 4: Divergent Exploration (3 Orthogonal Territories)
    p4_re = re.compile(
        r"divergent\s+exploration|creative\s+territor(?:y|ies)|orthogonal\s+territor(?:y|ies)|creative\s+directions|territory\s+deep\s+profiles",
        re.IGNORECASE,
    )
    p4_sections = [
        (f, h, b)
        for f, h, b in all_sections
        if p4_re.search(h) and len(b.split()) >= 25
    ]
    distinct_territories = sorted(
        {m.group(0).strip().lower() for m in TERRITORY_LABELS_RE.finditer(combined_text)}
    )
    if p4_sections and len(distinct_territories) >= 3:
        f, h, _ = p4_sections[0]
        pillars.append(
            LineagePillarResult(
                pillar_id="P4",
                name="Divergent Exploration (3 Orthogonal Territories)",
                passed=True,
                evidence=(
                    f"{f} -> '{h}' (detected {len(distinct_territories)} territories: "
                    f"{', '.join(distinct_territories[:3])})"
                ),
            )
        )
    else:
        pillars.append(
            LineagePillarResult(
                pillar_id="P4",
                name="Divergent Exploration (3 Orthogonal Territories)",
                passed=False,
                evidence="",
                missing_reason=(
                    "Missing Divergent Exploration section comparing at least 3 explicitly "
                    "labeled creative territories (e.g., Territory A, Territory B, Territory C)."
                ),
            )
        )

    # Pillar 5: Concept-to-Token Decision Lineage Mapping
    p5_re = re.compile(
        r"concept[-\s]to[-\s]token|decision\s+lineage|lineage\s+traceability",
        re.IGNORECASE,
    )
    p5_sections = [
        (f, h, b)
        for f, h, b in all_sections
        if p5_re.search(h)
        and (
            _count_table_data_rows(b) >= 3
            or (
                len(b.split()) >= 40
                and bool(re.search(r"oklch|font\.family|color\.|border\.|radius\.|--[a-z]+-", b, re.IGNORECASE))
            )
        )
    ]
    if p5_sections:
        f, h, b = p5_sections[0]
        rows = _count_table_data_rows(b)
        pillars.append(
            LineagePillarResult(
                pillar_id="P5",
                name="Concept-to-Token Decision Lineage Mapping",
                passed=True,
                evidence=f"{f} -> '{h}' ({rows} mapped row(s), {len(b.split())} words)",
            )
        )
    else:
        pillars.append(
            LineagePillarResult(
                pillar_id="P5",
                name="Concept-to-Token Decision Lineage Mapping",
                passed=False,
                evidence="",
                missing_reason=(
                    "Missing Concept-to-Token Decision Lineage table/mapping (>= 3 mapped decisions "
                    "linking Brand Truth, Reference Cue, Academic Principle, and concrete tokens)."
                ),
            )
        )

    return LineageReport(
        path=target_path.as_posix(),
        files_scanned=file_labels,
        ok=all(p.passed for p in pillars),
        pillars=pillars,
    )


# ---------------------------------------------------------------------------
# Built-In Deterministic Self-Test Suite (--self-test)
# ---------------------------------------------------------------------------

SYNTHETIC_SLOP_CSS = """
.hero {
  background-color: #0f172a;
  font-family: "Inter", sans-serif;
}
.hero-orb {
  background: radial-gradient(circle, rgba(139, 92, 246, 0.35), rgba(6, 182, 212, 0.1));
}
.hero-title {
  background: linear-gradient(90deg, #6366f1, #a855f7, #ec4899);
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
}
.glass-card-1 { backdrop-filter: blur(16px); border-radius: 24px; }
.glass-card-2 { backdrop-filter: blur(16px); border-radius: 24px; }
.glass-card-3 { backdrop-filter: blur(16px); border-radius: 24px; }
.glass-card-4 { border-radius: 24px; }
.neon-border {
  background: conic-gradient(from 0deg, #6366f1, #ec4899, #6366f1);
  animation: spinBorder 4s linear infinite;
}
"""

SYNTHETIC_SLOP_TSX = """
export function Hero() {
  return (
    <section className="bg-slate-950 text-white">
      <span>\u2728 Introducing NovaFlow AI 2.0</span>
      <h1>\U0001f680 Supercharge Your Team With Next-Generation Workflows</h1>
      <p className="text-center">
        Unlock the power of our seamless, cutting-edge, game-changing platform to elevate your
        business, transform your workflow, and streamline effortlessly with empowering teams everywhere.
      </p>
      <button>Get Started Free</button>
      <p>Trusted by 10,000+ teams worldwide</p>
      <div className="rounded-2xl backdrop-blur-md"><span>\u26a1</span> Most Popular</div>
      <blockquote>"Completely transformed our workflow!" - Sarah J., VP of Innovation at TechCorp</blockquote>
      <button className="fixed bottom-6 right-6 animate-bounce">\u2728 Ask AI Assistant</button>
    </section>
  );
}
"""

SYNTHETIC_ORIGINAL_CSS = """
:root {
  --surface-canvas: oklch(0.972 0.008 85);
  --surface-recessed: oklch(0.942 0.010 85);
  --ink-primary: oklch(0.185 0.012 255);
  --brand-primary: oklch(0.280 0.045 248);
  --brand-signal: oklch(0.560 0.185 34);
  --font-display: "Newsreader", Georgia, serif;
  --font-ui: "IBM Plex Sans", -apple-system, sans-serif;
  --font-mono: "IBM Plex Mono", ui-monospace, monospace;
}
body {
  background-color: var(--surface-canvas);
  color: var(--ink-primary);
  font-family: var(--font-ui);
}
.hero-heading {
  font-family: var(--font-display);
  font-size: clamp(2.5rem, 4.4vw, 3.75rem);
  line-height: 1.08;
  letter-spacing: -0.025em;
}
.telemetry-cell {
  font-family: var(--font-mono);
  font-variant-numeric: tabular-nums;
  border-bottom: 1px solid oklch(0.840 0.010 85);
}
.ledger-row {
  border-radius: 2px;
  transition: background-color 120ms cubic-bezier(0.2, 0, 0, 1);
}
@media (prefers-reduced-motion: reduce) {
  .ledger-row { transition: none; }
}
"""

SYNTHETIC_ORIGINAL_TSX = """
export function BridgeTelemetryHero() {
  return (
    <section className="survey-hero" aria-labelledby="span-heading">
      <p className="eyebrow-index">ISO 18649 TELEMETRY // SPAN 04-N</p>
      <h1 id="span-heading" className="hero-heading">
        Continuous load telemetry for steel and concrete bridges.
      </h1>
      <p className="hero-lead">
        Stream 1,000 Hz fiber-optic strain gauges directly into AASHTO inspection logs.
        Cut span load-rating preparation from 14 hours to 22 minutes.
      </p>
      <table className="telemetry-table">
        <tbody>
          <tr className="ledger-row">
            <td className="telemetry-cell">SG-104</td>
            <td className="telemetry-cell">412.6 kN</td>
            <td className="telemetry-cell">14.82 MPa</td>
          </tr>
        </tbody>
      </table>
    </section>
  );
}
"""

INCOMPLETE_LINEAGE_STUB = """
# Quick Brand Notes

## Brand Immersion
Short note only.
"""

COMPLETE_LINEAGE_DOSSIER = """
# Creative Direction Master Dossier

## 1. Brand Immersion & Cultural Study
Cairn Structural translates live bridge physics into legally defensible engineering records for
licensed civil engineers inspecting outdoor highway structures in direct sunlight and compiling
official regulatory filings under ISO 18649 and AASHTO load-rating rules. Cultural codes root
in Swiss civil drafting, waterproof field logbooks, and anodized metrology housings rather than
dark neon consumer dashboards.

## 2. Category Visual Saturation Audit Matrix
| Competitor | Polarity | Typography | Layout | Copy Clichés |
| :--- | :--- | :--- | :--- | :--- |
| StructuraAI | Dark slate + indigo | Solo Inter | 10-block clone | Supercharge AI |
| BridgePulse | Sterile white + blue | Roboto | Card grid | Seamless cloud |
| InfraTwin | Pitch black + violet | Space Grotesk | Bento pricing | Unlock digital twins |
| CivilMon | Dated gray | Arial | Legacy portal | Bureaucratic jargon |
| GridSense | Dark charcoal + lime | Plus Jakarta Sans | Rounded bento | Holistic ecosystem |

## 3. Cross-Domain Reference Deconstruction Board
Synthesized five non-SaaS cross-domain references spanning cartography (Swisstopo topographic
sheets), industrial design (Braun T1000 and Leica optical metrology), print editorial (DETAIL
architectural review), transit wayfinding (JNR technical timetables), and Vignelli Unigrid
institutional grid systems to extract glare-free daylight ground and tabular alignment rules.

## 4. Divergent Exploration: Creative Territories
Three orthogonal creative directions diverging across all six structural axes:
- **Territory A (Cartographic Field Ledger)**: Warm mineral paper ground, Newsreader editorial
  serif display paired with IBM Plex Sans and IBM Plex Mono, 2px hairline grid partitions.
- **Territory B (Optical Bench Instrument)**: Cool anodized slate + darkroom waveform bay,
  neo-grotesk and industrial monospace, rigid 4px docked instrument rail.
- **Territory C (Monolithic Datum & Brass)**: Sunlit travertine canvas, warm incised serif,
  Golden-Ratio modular architecture, tactile matte surfaces.

## 5. Concept-to-Token Decision Lineage Mapping
| Decision Domain | Brand Truth | Reference Cue | Academic Principle | Concrete Token | Rejected Slop |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Canvas Polarity | Outdoor sunlight field tablet usage | Swisstopo warm parchment | OKLCH L=0.972 C=0.008 H=85 | `color.surface.canvas: oklch(0.972 0.008 85)` | Dark slate `#0f172a` |
| Display Type | 100-year civic structural permanence | DETAIL architectural print | Typographic contrast 3.5x | `font.family.display: Newsreader, serif` | Solo Inter gradient text |
| Telemetry Digits | 50-row decimal load alignment | JNR railway timetables | Gestalt vertical alignment | `font.family.mono: IBM Plex Mono` + tabular-nums | Proportional table jitter |
"""


def run_self_test(script_dir: Path, as_json: bool = False) -> int:
    results: list[dict[str, Any]] = []
    all_passed = True

    with tempfile.TemporaryDirectory(prefix="desforge_slop_selftest_") as tmp:
        tmp_path = Path(tmp)

        # Case A: Synthetic AI-slop SaaS hero + CSS must score < 50 and return exit code 1
        slop_dir = tmp_path / "slop_case"
        slop_dir.mkdir()
        (slop_dir / "hero.css").write_text(SYNTHETIC_SLOP_CSS, encoding="utf-8")
        (slop_dir / "Hero.tsx").write_text(SYNTHETIC_SLOP_TSX, encoding="utf-8")
        slop_files, _, _ = discover_audit_files([str(slop_dir)])
        slop_report = audit_files(slop_files, min_score=80)
        slop_exit = 0 if slop_report.ok else 1
        triggered_rules = {f.rule_id for f in slop_report.findings}
        case_a_ok = (
            slop_report.score is not None
            and slop_report.score < 50
            and slop_exit == 1
            and len(slop_report.findings) >= 10
            and "TYPO_REFLEXIVE_SINGLE_STACK" in triggered_rules
            and "CHROMATIC_CLICHE_PALETTE" in triggered_rules
            and "VERBAL_CLICHE" in triggered_rules
            and "ORNAMENTAL_EMOJI" in triggered_rules
        )
        all_passed = all_passed and case_a_ok
        results.append(
            {
                "case": "A_synthetic_ai_slop_fails",
                "passed": case_a_ok,
                "score": slop_report.score,
                "exit_code": slop_exit,
                "findings_count": len(slop_report.findings),
                "rules_triggered": sorted({f.rule_id for f in slop_report.findings}),
            }
        )

        # Case B: Original reference-grounded editorial/industrial sample must score >= 90 and return exit code 0
        orig_dir = tmp_path / "original_case"
        orig_dir.mkdir()
        (orig_dir / "ledger.css").write_text(SYNTHETIC_ORIGINAL_CSS, encoding="utf-8")
        (orig_dir / "BridgeHero.tsx").write_text(SYNTHETIC_ORIGINAL_TSX, encoding="utf-8")
        orig_files, _, _ = discover_audit_files([str(orig_dir)])
        orig_report = audit_files(orig_files, min_score=80)
        orig_exit = 0 if orig_report.ok else 1
        case_b_ok = (
            orig_report.score is not None
            and orig_report.score >= 90
            and orig_exit == 0
            and len(orig_report.findings) == 0
        )
        all_passed = all_passed and case_b_ok
        results.append(
            {
                "case": "B_original_editorial_industrial_passes",
                "passed": case_b_ok,
                "score": orig_report.score,
                "exit_code": orig_exit,
                "findings_count": len(orig_report.findings),
            }
        )

        # Case C: --check-lineage fails on incomplete stub (exit code 1)
        stub_md = tmp_path / "incomplete_lineage.md"
        stub_md.write_text(INCOMPLETE_LINEAGE_STUB, encoding="utf-8")
        stub_lineage = check_lineage(stub_md)
        stub_exit = 0 if stub_lineage.ok else 1
        missing_count = sum(1 for p in stub_lineage.pillars if not p.passed)
        case_c_ok = (not stub_lineage.ok) and stub_exit == 1 and missing_count == 5
        all_passed = all_passed and case_c_ok
        results.append(
            {
                "case": "C_incomplete_lineage_stub_fails",
                "passed": case_c_ok,
                "exit_code": stub_exit,
                "pillars_missing": missing_count,
            }
        )

        # Case D: --check-lineage passes on complete creative direction dossier (exit code 0)
        full_md = tmp_path / "complete_lineage.md"
        full_md.write_text(COMPLETE_LINEAGE_DOSSIER, encoding="utf-8")
        full_lineage = check_lineage(full_md)
        full_exit = 0 if full_lineage.ok else 1
        passed_count = sum(1 for p in full_lineage.pillars if p.passed)
        case_d_ok = full_lineage.ok and full_exit == 0 and passed_count == 5
        all_passed = all_passed and case_d_ok
        results.append(
            {
                "case": "D_complete_lineage_dossier_passes",
                "passed": case_d_ok,
                "exit_code": full_exit,
                "pillars_passed": passed_count,
            }
        )

        # Case E: Bundled skill assets directory passes --check-lineage cleanly when present
        bundled_assets = script_dir.parent / "assets"
        if bundled_assets.is_dir():
            assets_lineage = check_lineage(bundled_assets)
            assets_exit = 0 if assets_lineage.ok else 1
            assets_passed_count = sum(1 for p in assets_lineage.pillars if p.passed)
            case_e_ok = assets_lineage.ok and assets_exit == 0 and assets_passed_count == 5
            all_passed = all_passed and case_e_ok
            results.append(
                {
                    "case": "E_bundled_assets_lineage_passes",
                    "passed": case_e_ok,
                    "exit_code": assets_exit,
                    "pillars_passed": assets_passed_count,
                    "files_checked": len(assets_lineage.files_scanned),
                }
            )

        # Case F: Large multi-file codebase density calibration avoids false positives
        large_dir = tmp_path / "large_codebase"
        large_dir.mkdir()
        (large_dir / "tokens.css").write_text(SYNTHETIC_ORIGINAL_CSS, encoding="utf-8")
        (large_dir / "layout.css").write_text(
            ".shell { display: grid; grid-template-columns: 16rem 1fr; gap: 1.5rem; }\n",
            encoding="utf-8",
        )
        for idx in range(1, 5):
            (large_dir / f"Dialog0{idx}.tsx").write_text(
                f'export function Dialog0{idx}() {{\n'
                f'  return <dialog className="rounded-2xl p-6">Inspection record {idx}</dialog>;\n'
                f'}}\n',
                encoding="utf-8",
            )
        for idx in range(5, 8):
            (large_dir / f"Toolbar0{idx}.tsx").write_text(
                f'export function Toolbar0{idx}() {{\n'
                f'  return <header className="sticky top-0 backdrop-blur-md">Span toolbar {idx}</header>;\n'
                f'}}\n',
                encoding="utf-8",
            )
        (large_dir / "BridgeSummary08.tsx").write_text(SYNTHETIC_ORIGINAL_TSX, encoding="utf-8")
        large_files, _, _ = discover_audit_files([str(large_dir)])
        large_report = audit_files(large_files, min_score=80)
        large_exit = 0 if large_report.ok else 1
        case_f_ok = (
            large_report.score == 100
            and large_exit == 0
            and len(large_report.findings) == 0
            and len(large_report.files_scanned) == 10
        )
        all_passed = all_passed and case_f_ok
        results.append(
            {
                "case": "F_large_codebase_density_no_false_positive",
                "passed": case_f_ok,
                "score": large_report.score,
                "exit_code": large_exit,
                "files_scanned": len(large_report.files_scanned),
                "findings_count": len(large_report.findings),
            }
        )

        # Case G: .desforgerc.json auto-discovery, ignorePaths, justified exceptions, warn/off overrides, ignore-line
        cfg_dir = tmp_path / "configured_project"
        cfg_dir.mkdir()
        (cfg_dir / "legacy").mkdir()
        cfg_payload = {
            "minScore": 85,
            "mode": "full",
            "ignorePaths": ["legacy/**"],
            "thresholds": {
                "roundedBentoPerFile": 4,
                "roundedBentoBundleDensity": 2.5,
                "backdropBlurPerFile": 3,
                "backdropBlurBundleDensity": 1.5,
                "accentClusterMinHits": 2,
            },
            "allowFonts": [
                {
                    "font": "Inter",
                    "rationale": "Clinical telemetry UI retains Inter tabular numerals for legacy EHR parity.",
                }
            ],
            "allowColors": [
                {
                    "value": "#4f46e5",
                    "rationale": "Registered trademark cobalt-indigo mark preserved from 2018 print manual.",
                }
            ],
            "allowPhrases": [
                {
                    "phrase": "seamless",
                    "rationale": "ASTM A106 Grade B seamless carbon steel pipe is a literal metallurgical term.",
                }
            ],
            "ruleOverrides": {
                "LAYOUT_ROUNDED_BENTO_SLOP": {
                    "action": "warn",
                    "rationale": "Gallery container cards are transitioning to concentric radii in Q3 release.",
                },
                "INTERACTION_DECORATIVE_MOTION": {
                    "action": "off",
                    "rationale": "Live hardware heartbeat badge approved with prefers-reduced-motion fallback.",
                },
            },
        }
        (cfg_dir / CONFIG_FILENAME).write_text(json.dumps(cfg_payload, indent=2), encoding="utf-8")
        (cfg_dir / "Gallery.css").write_text(
            '.brand-ui { font-family: "Inter", sans-serif; color: #4f46e5; border-color: #4f46e5; }\n',
            encoding="utf-8",
        )
        (cfg_dir / "Gallery.tsx").write_text(
            "export function PipeGallery() {\n"
            "  return (\n"
            '    <section className="pipe-gallery">\n'
            "      <h1>ASTM A106 Grade B seamless carbon steel piping ledger</h1>\n"
            '      <div className="rounded-2xl p-4">Lot 01</div>\n'
            '      <div className="rounded-2xl p-4">Lot 02</div>\n'
            '      <div className="rounded-2xl p-4">Lot 03</div>\n'
            '      <div className="rounded-2xl p-4">Lot 04</div>\n'
            '      <div className="rounded-2xl p-4">Lot 05</div>\n'
            '      <span className="animate-pulse">Gateway heartbeat</span>\n'
            '      <span className="animate-bounce">Arrow</span> {/* slop-audit:ignore-line */}\n'
            "    </section>\n"
            "  );\n"
            "}\n",
            encoding="utf-8",
        )
        (cfg_dir / "legacy" / "old.tsx").write_text(SYNTHETIC_SLOP_TSX, encoding="utf-8")

        discovered_cfg = discover_config_file([str(cfg_dir)])
        loaded_cfg = load_config(discovered_cfg) if discovered_cfg is not None else None
        cfg_files, cfg_skipped, _ = discover_audit_files([str(cfg_dir)], config=loaded_cfg)
        cfg_min_score = (
            loaded_cfg.min_score
            if loaded_cfg is not None and loaded_cfg.min_score is not None
            else DEFAULT_MIN_SCORE
        )
        cfg_report = audit_files(
            cfg_files, min_score=cfg_min_score, skipped_files=cfg_skipped, config=loaded_cfg
        )
        cfg_exit = 0 if cfg_report.ok else 1

        # Verify that without config the same directory fails
        nocfg_files, nocfg_skipped, _ = discover_audit_files([str(cfg_dir)], config=None)
        nocfg_report = audit_files(nocfg_files, min_score=80, skipped_files=nocfg_skipped, config=None)

        legacy_skipped = any(s.endswith("legacy/old.tsx") for s in cfg_report.files_skipped) and not any(
            s.endswith("legacy/old.tsx") for s in cfg_report.files_scanned
        )
        case_g_ok = (
            discovered_cfg == (cfg_dir / CONFIG_FILENAME).resolve()
            and cfg_exit == 0
            and cfg_report.score == 100
            and cfg_report.min_score == 85
            and len(cfg_report.findings) == 0
            and len(cfg_report.warnings) == 1
            and cfg_report.warnings[0].rule_id == "LAYOUT_ROUNDED_BENTO_SLOP"
            and cfg_report.warnings[0].severity == "warning"
            and cfg_report.warnings[0].penalty == 0
            and len(cfg_report.suppressed) >= 4
            and cfg_report.ignored_lines == 1
            and legacy_skipped
            and (not nocfg_report.ok)
        )
        all_passed = all_passed and case_g_ok
        results.append(
            {
                "case": "G_desforgerc_justified_exceptions_work",
                "passed": case_g_ok,
                "score": cfg_report.score,
                "exit_code": cfg_exit,
                "warnings_count": len(cfg_report.warnings),
                "suppressed_count": len(cfg_report.suppressed),
                "legacy_skipped": legacy_skipped,
                "unconfigured_score": nocfg_report.score,
            }
        )

        # Case H: Invalid .desforgerc.json configs (missing/short rationale, unknown key, unknown rule) rejected
        bad_dir = tmp_path / "bad_configs"
        bad_dir.mkdir()
        invalid_payloads: list[tuple[str, str]] = [
            (
                "short_rationale.json",
                json.dumps({"allowFonts": [{"font": "Inter", "rationale": "too short"}]}),
            ),
            (
                "blank_override_rationale.json",
                json.dumps(
                    {
                        "ruleOverrides": {
                            "SURFACE_BLUR_OVERUSE": {"action": "off", "rationale": "            "}
                        }
                    }
                ),
            ),
            (
                "unknown_key.json",
                json.dumps({"minScore": 80, "unknownOption": True}),
            ),
            (
                "unknown_rule.json",
                json.dumps(
                    {
                        "ruleOverrides": {
                            "NONEXISTENT_RULE": {
                                "action": "warn",
                                "rationale": "Sufficiently long rationale for unknown rule test.",
                            }
                        }
                    }
                ),
            ),
            ("malformed_json.json", "{ invalid json "),
        ]
        rejected_count = 0
        for fname, raw_body in invalid_payloads:
            bad_path = bad_dir / fname
            bad_path.write_text(raw_body, encoding="utf-8")
            try:
                load_config(bad_path)
            except ConfigValidationError:
                rejected_count += 1

        case_h_exit = 1 if rejected_count == len(invalid_payloads) else 0
        case_h_ok = rejected_count == len(invalid_payloads) and case_h_exit == 1
        all_passed = all_passed and case_h_ok
        results.append(
            {
                "case": "H_desforgerc_missing_rationale_rejected",
                "passed": case_h_ok,
                "exit_code": case_h_exit,
                "invalid_configs_rejected": f"{rejected_count}/{len(invalid_payloads)}",
            }
        )

    if as_json:
        print(json.dumps({"ok": all_passed, "self_test": results}, indent=2))
    else:
        status = "PASS" if all_passed else "FAIL"
        print(f"[{status}] desforge AI Design Slop Auditor Self-Test ({len(results)} cases)")
        print("-" * 74)
        for item in results:
            tag = "PASS" if item["passed"] else "FAIL"
            detail_parts = [
                f"{k}={v}"
                for k, v in item.items()
                if k not in ("case", "passed", "rules_triggered")
            ]
            print(f"  [{tag}] {item['case']} ({', '.join(detail_parts)})")
            if "rules_triggered" in item:
                print(f"         rules: {', '.join(item['rules_triggered'])}")
        print("-" * 74)

    return 0 if all_passed else 1


# ---------------------------------------------------------------------------
# CLI Entry Point
# ---------------------------------------------------------------------------


def build_arg_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=(
            "Audit UI code, CSS, HTML, tokens, and copy for AI Design Slop and verify "
            "research-first creative direction lineage (Python 3 stdlib only)."
        )
    )
    parser.add_argument(
        "paths",
        nargs="*",
        help="File or directory paths to scan (.css, .scss, .html, .tsx, .jsx, .ts, .js, .json, .md).",
    )
    parser.add_argument(
        "--check-lineage",
        dest="lineage_path",
        default=None,
        help="Markdown file or directory of creative-direction docs to check against the 5 lineage pillars.",
    )
    cfg_group = parser.add_mutually_exclusive_group()
    cfg_group.add_argument(
        "--config",
        dest="config_path",
        default=None,
        help="Explicit path to a .desforgerc.json project calibration file.",
    )
    cfg_group.add_argument(
        "--no-config",
        action="store_true",
        help="Disable automatic upward discovery of .desforgerc.json.",
    )
    parser.add_argument(
        "--min-score",
        type=int,
        default=None,
        help="Minimum passing Originality & Anti-Slop Score from 0 to 100 (overrides .desforgerc.json minScore; default: 80).",
    )
    parser.add_argument(
        "--strict-all",
        action="store_true",
        help="Audit all matching files and lines, bypassing reference auto-skips and ignore pragmas.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="Emit machine-readable JSON output.",
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="Run built-in deterministic verification tests proving slop rejection, craft pass, density calibration, config validation, and lineage gating.",
    )
    return parser


def print_text_report(report: AuditReport) -> None:
    overall = "PASS" if report.ok else "FAIL"
    print(f"[{overall}] desforge Originality & Anti-Slop Audit")
    print("-" * 74)

    if report.config_used:
        mode_suffix = f" (mode={report.mode})" if report.mode else ""
        print(f"Config            : {report.config_used}{mode_suffix}")
    else:
        print("Config            : None (built-in defaults)")

    if report.score is not None:
        print(
            f"Originality Score : {report.score} / 100 "
            f"(threshold >= {report.min_score}, penalties = -{report.total_penalty})"
        )
        print(
            f"Files Audited     : {len(report.files_scanned)} "
            f"(skipped: {len(report.files_skipped)}, ignored lines: {report.ignored_lines})"
        )
        if report.findings:
            print("\nSLOP FINDINGS:")
            for f in report.findings:
                print(
                    f"  - [{f.severity.upper()} | -{f.penalty:02d}] {f.rule_id} ({f.domain}): {f.message}"
                )
                for ev in f.evidence[:4]:
                    print(f"      -> {ev}")
        else:
            print("\nSLOP FINDINGS: None detected.")

        if report.warnings:
            print(f"\nWARNINGS (advisory, 0 penalty, {len(report.warnings)} item(s)):")
            for w in report.warnings:
                print(f"  - [WARNING | -00] {w.rule_id} ({w.domain}): {w.message}")
                for ev in w.evidence[:4]:
                    print(f"      -> {ev}")

        if report.suppressed:
            print(f"\nSUPPRESSED VIA CONFIG ({len(report.suppressed)} documented exception(s)):")
            for item in report.suppressed:
                print(f"  - [SUPPRESSED] {item['rule_id']}: {item['detail']}")
                print(f"      rationale: {item['reason']}")

    if report.lineage is not None:
        lin = report.lineage
        lin_status = "PASS" if lin.ok else "FAIL"
        print(f"\nCREATIVE LINEAGE GATE [{lin_status}] ({lin.path}, {len(lin.files_scanned)} doc(s)):")
        for p in lin.pillars:
            tag = "PASS" if p.passed else "FAIL"
            detail = p.evidence if p.passed else p.missing_reason
            print(f"  - [{tag}] {p.pillar_id} {p.name}: {detail}")

    print("-" * 74)


def _emit_error(err_msg: str, as_json: bool) -> int:
    if as_json:
        print(json.dumps({"ok": False, "error": err_msg}, indent=2))
    else:
        print(f"[FAIL] {err_msg}", file=sys.stderr)
    return 1


def main(argv: list[str] | None = None) -> int:
    parser = build_arg_parser()
    args = parser.parse_args(argv)
    script_dir = Path(__file__).resolve().parent

    if args.self_test:
        return run_self_test(script_dir=script_dir, as_json=args.as_json)

    if not args.paths and not args.lineage_path:
        parser.error("Provide at least one target path, --check-lineage <path>, or --self-test.")

    if args.min_score is not None and not (0 <= args.min_score <= 100):
        parser.error("--min-score must be between 0 and 100.")

    # Load and strictly validate .desforgerc.json if explicit or auto-discovered
    config: AuditConfig | None = None
    try:
        if args.config_path is not None:
            config = load_config(Path(args.config_path))
        elif not args.no_config:
            discovered = discover_config_file(args.paths)
            if discovered is not None:
                config = load_config(discovered)
    except ConfigValidationError as exc:
        return _emit_error(f"Config validation failed: {exc}", args.as_json)

    if args.min_score is not None:
        effective_min_score = args.min_score
    elif config is not None and config.min_score is not None:
        effective_min_score = config.min_score
    else:
        effective_min_score = DEFAULT_MIN_SCORE

    report: AuditReport
    if args.paths:
        files, skipped, missing = discover_audit_files(
            args.paths, strict_all=args.strict_all, config=config
        )
        if missing:
            return _emit_error(f"Target path(s) not found: {', '.join(missing)}", args.as_json)
        if not files:
            return _emit_error(
                "No supported auditable files found in the provided path(s).", args.as_json
            )
        report = audit_files(
            files,
            min_score=effective_min_score,
            skipped_files=skipped,
            config=config,
            strict_all=args.strict_all,
        )
    else:
        report = AuditReport(
            ok=True,
            score=None,
            min_score=effective_min_score,
            files_scanned=[],
            files_skipped=[],
            total_penalty=0,
            findings=[],
            warnings=[],
            suppressed=[],
            config_used=config.source_path if config is not None else None,
            mode=config.mode if config is not None else None,
            ignored_lines=0,
        )

    if args.lineage_path:
        lineage_target = Path(args.lineage_path)
        if not lineage_target.exists():
            return _emit_error(f"Lineage path not found: {args.lineage_path}", args.as_json)
        report.lineage = check_lineage(lineage_target)
        report.ok = report.ok and report.lineage.ok

    if args.as_json:
        payload: dict[str, Any] = {
            "ok": report.ok,
            "score": report.score,
            "min_score": report.min_score,
            "config_used": report.config_used,
            "mode": report.mode,
            "ignored_lines": report.ignored_lines,
            "total_penalty": report.total_penalty,
            "files_scanned": report.files_scanned,
            "files_skipped": report.files_skipped,
            "findings": [asdict(f) for f in report.findings],
            "warnings": [asdict(w) for w in report.warnings],
            "suppressed": list(report.suppressed),
            "lineage": (
                {
                    "path": report.lineage.path,
                    "files_scanned": report.lineage.files_scanned,
                    "ok": report.lineage.ok,
                    "pillars": [asdict(p) for p in report.lineage.pillars],
                }
                if report.lineage is not None
                else None
            ),
        }
        print(json.dumps(payload, indent=2))
    else:
        print_text_report(report)

    return 0 if report.ok else 1


if __name__ == "__main__":
    sys.exit(main())
