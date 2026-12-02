#!/usr/bin/env python3
"""Deterministic Modular & Fluid Typography Scale Generator (Python 3 stdlib only).

Generates modular typographic scales with:
- Exact px and rem values
- 4px (configurable) baseline-snapped line-height and unitless line-height ratio
- Size-compensated optical letter-spacing (em)
- WCAG 1.4.4-verified fluid CSS clamp(minRem, interceptRem + slopeVw, maxRem)
- Output formats: css, json, dtcg (W3C Design Tokens Community Group), or all
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from typing import Any

RATIO_PRESETS: dict[str, float] = {
    "minor-second": 1.067,
    "major-second": 1.125,
    "minor-third": 1.200,
    "major-third": 1.250,
    "perfect-fourth": 1.333,
    "augmented-fourth": 1.414,
    "perfect-fifth": 1.500,
    "golden-ratio": 1.618,
}

STEP_NAMES_DOWN = ["xs", "2xs", "3xs", "4xs"]
STEP_NAMES_UP = ["base", "lg", "xl", "2xl", "3xl", "4xl", "5xl", "6xl", "7xl", "8xl"]


def parse_ratio(value: str) -> float:
    """Parse a numeric ratio or named musical/classical ratio preset."""
    key = value.strip().lower()
    if key in RATIO_PRESETS:
        return RATIO_PRESETS[key]
    try:
        numeric = float(key)
    except ValueError as exc:
        valid = ", ".join(RATIO_PRESETS.keys())
        raise argparse.ArgumentTypeError(
            f"Invalid ratio '{value}'. Provide a positive number > 1.0 or preset: {valid}"
        ) from exc
    if numeric <= 1.0 or numeric > 3.0:
        raise argparse.ArgumentTypeError(
            f"Ratio must be strictly between 1.0 and 3.0 (got {numeric})."
        )
    return numeric


def step_name(step: int) -> str:
    """Return canonical token step name for an integer offset from base (0)."""
    if step == 0:
        return "base"
    if step < 0:
        idx = abs(step) - 1
        if idx < len(STEP_NAMES_DOWN):
            return STEP_NAMES_DOWN[idx]
        return f"down-{abs(step)}"
    if step < len(STEP_NAMES_UP):
        return STEP_NAMES_UP[step]
    return f"up-{step}"


def compute_line_height_px(font_size_px: float, grid_px: float) -> tuple[float, float]:
    """Compute optically scaled, baseline-grid-snapped line height.

    Small text requires generous leading (~1.5-1.6); large display text tightens
    smoothly toward ~1.1-1.2 to preserve headline cohesion.
    """
    if font_size_px <= 14.0:
        target_ratio = 1.55
    elif font_size_px <= 18.0:
        target_ratio = 1.50
    elif font_size_px <= 24.0:
        target_ratio = 1.35
    elif font_size_px <= 36.0:
        target_ratio = 1.22
    else:
        target_ratio = 1.12

    raw_lh = font_size_px * target_ratio
    if grid_px > 0:
        snapped_lh = math.ceil(raw_lh / grid_px) * grid_px
        # Ensure minimum readable breathing room (>= 1.08x font size)
        if snapped_lh < font_size_px * 1.08:
            snapped_lh += grid_px
    else:
        snapped_lh = raw_lh

    unitless = round(snapped_lh / font_size_px, 4)
    return round(snapped_lh, 2), unitless


def compute_letter_spacing_em(font_size_px: float) -> float:
    """Compute size-compensated optical tracking in em.

    Negative tracking tightens large display glyphs; subtle positive tracking
    opens micro-labels for legibility.
    """
    if font_size_px <= 12.0:
        return 0.02
    if font_size_px <= 14.0:
        return 0.01
    if font_size_px <= 20.0:
        return 0.0
    if font_size_px <= 32.0:
        return -0.015
    if font_size_px <= 48.0:
        return -0.025
    return -0.03


def compute_fluid_clamp(
    min_px: float,
    max_px: float,
    min_vw: float,
    max_vw: float,
    root_px: float = 16.0,
) -> dict[str, Any]:
    """Compute CSS clamp(minRem, interceptRem + slopeVw, maxRem) and verify WCAG 1.4.4.

    WCAG 1.4.4 (Resize Text) requires text to scale to at least 200% when browser
    zoom / root font size doubles. Pure vw units do not scale with root font-size
    zoom, so the linear equation must include a sufficient rem intercept and avoid
    extreme max/min ratios that cap zoom below 200%.
    """
    min_rem = min_px / root_px
    max_rem = max_px / root_px

    if abs(max_px - min_px) < 0.05 or max_vw <= min_vw:
        return {
            "clamp": f"{round(max_rem, 4)}rem",
            "min_rem": round(min_rem, 4),
            "max_rem": round(max_rem, 4),
            "intercept_rem": round(max_rem, 4),
            "slope_vw": 0.0,
            "wcag_1_4_4_pass": True,
            "zoom_200_ratio_min_vw": 2.0,
        }

    # Ensure min_px <= max_px for valid CSS clamp ordering
    low_px, high_px = (min_px, max_px) if min_px <= max_px else (max_px, min_px)
    low_rem = low_px / root_px
    high_rem = high_px / root_px

    slope = (high_px - low_px) / (max_vw - min_vw)
    slope_vw = slope * 100.0
    intercept_px = low_px - slope * min_vw
    intercept_rem = intercept_px / root_px

    # WCAG 1.4.4 (Resize Text) fluid typography verification (Adrian Bece / Maxwell Barvian):
    # 1. Under browser page zoom (up to 500% in Chromium), a desktop viewport of max_vw
    #    shrinks to <= min_vw where clamp() floors at low_px, yielding physical size 5 * low_px.
    #    Reaching >= 200% of the 100%-zoom desktop size (high_px) requires:
    #        5 * low_px >= 2 * high_px   <==>   high_px <= 2.5 * low_px.
    # 2. Under 200% text-only zoom (root_px -> 2 * root_px), clamp() lower bound doubles to
    #    2 * low_px, guaranteeing >= 200% of mobile baseline as long as intercept_rem >= 0.
    zoom_500_vs_desktop = (5.0 * low_px) / high_px if high_px > 0 else 2.5
    wcag_pass = (high_px <= 2.5 * low_px + 1e-6) and (intercept_rem >= -1e-6)

    sign = "+" if intercept_rem >= 0 else "-"
    abs_intercept = abs(intercept_rem)
    if abs_intercept < 0.0001:
        preferred_expr = f"{slope_vw:.4f}vw"
    else:
        preferred_expr = (
            f"{intercept_rem:.4f}rem + {slope_vw:.4f}vw"
            if sign == "+"
            else f"{slope_vw:.4f}vw - {abs_intercept:.4f}rem"
        )

    clamp_str = f"clamp({low_rem:.4f}rem, {preferred_expr}, {high_rem:.4f}rem)"
    return {
        "clamp": clamp_str,
        "min_rem": round(low_rem, 4),
        "max_rem": round(high_rem, 4),
        "intercept_rem": round(intercept_rem, 4),
        "slope_vw": round(slope_vw, 4),
        "max_to_min_ratio": round(high_px / low_px, 3) if low_px > 0 else 1.0,
        "zoom_500_vs_desktop": round(zoom_500_vs_desktop, 3),
        "wcag_1_4_4_pass": wcag_pass,
    }


def generate_scale(
    base_px: float,
    ratio: float,
    mobile_ratio: float | None,
    steps_down: int,
    steps_up: int,
    min_vw: float,
    max_vw: float,
    grid_px: float,
) -> dict[str, Any]:
    """Generate the complete modular + fluid typographic scale payload."""
    effective_mobile_ratio = mobile_ratio if mobile_ratio is not None else round(
        1.0 + (ratio - 1.0) * 0.65, 4
    )
    if effective_mobile_ratio <= 1.0:
        effective_mobile_ratio = ratio

    root_px = 16.0
    entries: list[dict[str, Any]] = []

    for step in range(-steps_down, steps_up + 1):
        name = step_name(step)
        desktop_px = round(base_px * (ratio ** step), 2)
        mobile_px = round(base_px * (effective_mobile_ratio ** step), 2)
        # Keep downward steps from growing larger on mobile than desktop
        if step < 0:
            mobile_px = min(mobile_px, desktop_px)
        else:
            mobile_px = min(mobile_px, desktop_px)

        desktop_rem = round(desktop_px / root_px, 4)
        mobile_rem = round(mobile_px / root_px, 4)
        lh_px, lh_ratio = compute_line_height_px(desktop_px, grid_px)
        tracking_em = compute_letter_spacing_em(desktop_px)
        fluid = compute_fluid_clamp(mobile_px, desktop_px, min_vw, max_vw, root_px)

        entries.append(
            {
                "step": step,
                "token": name,
                "desktop_px": desktop_px,
                "desktop_rem": desktop_rem,
                "mobile_px": mobile_px,
                "mobile_rem": mobile_rem,
                "line_height_px": lh_px,
                "line_height_ratio": lh_ratio,
                "letter_spacing_em": tracking_em,
                "fluid": fluid,
            }
        )

    wcag_all_pass = all(e["fluid"]["wcag_1_4_4_pass"] for e in entries)
    return {
        "config": {
            "base_px": base_px,
            "ratio": ratio,
            "mobile_ratio": effective_mobile_ratio,
            "steps_down": steps_down,
            "steps_up": steps_up,
            "min_vw_px": min_vw,
            "max_vw_px": max_vw,
            "baseline_grid_px": grid_px,
            "wcag_1_4_4_all_pass": wcag_all_pass,
        },
        "scale": entries,
    }


def render_css(data: dict[str, Any]) -> str:
    """Render CSS custom properties for static and fluid type tokens."""
    cfg = data["config"]
    lines = [
        "/* Generated by desforge generate_type_scale.py */",
        f"/* Base: {cfg['base_px']}px | Desktop Ratio: {cfg['ratio']} | Mobile Ratio: {cfg['mobile_ratio']} | Grid: {cfg['baseline_grid_px']}px */",
        ":root {",
    ]
    for item in data["scale"]:
        tok = item["token"]
        lines.append(f"  --font-size-{tok}: {item['fluid']['clamp']}; /* {item['mobile_px']}px -> {item['desktop_px']}px */")
        lines.append(f"  --line-height-{tok}: {item['line_height_ratio']}; /* {item['line_height_px']}px */")
        lines.append(f"  --letter-spacing-{tok}: {item['letter_spacing_em']}em;")
    lines.append("}")
    return "\n".join(lines)


def render_dtcg(data: dict[str, Any]) -> dict[str, Any]:
    """Render W3C Design Tokens Community Group (DTCG) compliant JSON structure."""
    font_size: dict[str, Any] = {"$type": "dimension"}
    line_height: dict[str, Any] = {"$type": "number"}
    letter_spacing: dict[str, Any] = {"$type": "dimension"}

    for item in data["scale"]:
        tok = item["token"]
        font_size[tok] = {
            "$value": f"{item['desktop_rem']}rem",
            "$description": f"Step {item['step']}: {item['desktop_px']}px desktop, fluid {item['fluid']['clamp']}",
        }
        line_height[tok] = {
            "$value": item["line_height_ratio"],
            "$description": f"Snapped to {item['line_height_px']}px baseline grid",
        }
        letter_spacing[tok] = {
            "$value": f"{item['letter_spacing_em']}em",
            "$description": f"Optical tracking for {item['desktop_px']}px",
        }

    return {
        "typography": {
            "fontSize": font_size,
            "lineHeight": line_height,
            "letterSpacing": letter_spacing,
        }
    }


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Generate deterministic modular and WCAG-1.4.4-checked fluid typography scales."
    )
    parser.add_argument(
        "--base",
        type=float,
        default=16.0,
        help="Base body font size in px (default: 16.0).",
    )
    parser.add_argument(
        "--ratio",
        type=parse_ratio,
        default=1.25,
        help=(
            "Desktop modular ratio as float or preset "
            f"({', '.join(RATIO_PRESETS.keys())}; default: 1.25)."
        ),
    )
    parser.add_argument(
        "--mobile-ratio",
        type=parse_ratio,
        default=None,
        help="Optional mobile modular ratio for fluid clamp() calculation (default: 65%% of desktop ratio delta).",
    )
    parser.add_argument(
        "--steps-down",
        type=int,
        default=2,
        help="Number of scale steps below base (default: 2).",
    )
    parser.add_argument(
        "--steps-up",
        type=int,
        default=6,
        help="Number of scale steps above base (default: 6).",
    )
    parser.add_argument(
        "--min-vw",
        type=float,
        default=375.0,
        help="Minimum viewport width in px for fluid clamp() (default: 375).",
    )
    parser.add_argument(
        "--max-vw",
        type=float,
        default=1440.0,
        help="Maximum viewport width in px for fluid clamp() (default: 1440).",
    )
    parser.add_argument(
        "--grid",
        type=float,
        default=4.0,
        help="Baseline grid increment in px for line-height snapping (default: 4).",
    )
    parser.add_argument(
        "--format",
        choices=("css", "json", "dtcg", "all"),
        default="all",
        help="Output format: css, json, dtcg, or all (default: all).",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.base <= 0:
        parser.error("--base must be > 0.")
    if args.steps_down < 0 or args.steps_up < 0:
        parser.error("--steps-down and --steps-up must be >= 0.")
    if args.min_vw <= 0 or args.max_vw <= args.min_vw:
        parser.error("--max-vw must be strictly greater than --min-vw > 0.")
    if args.grid < 0:
        parser.error("--grid must be >= 0.")

    data = generate_scale(
        base_px=args.base,
        ratio=args.ratio,
        mobile_ratio=args.mobile_ratio,
        steps_down=args.steps_down,
        steps_up=args.steps_up,
        min_vw=args.min_vw,
        max_vw=args.max_vw,
        grid_px=args.grid,
    )

    if args.format == "css":
        print(render_css(data))
    elif args.format == "json":
        print(json.dumps(data, indent=2))
    elif args.format == "dtcg":
        print(json.dumps(render_dtcg(data), indent=2))
    else:
        print(render_css(data))
        print("\n--- SCALE TABLE ---")
        header = f"{'Token':<8} {'Desktop':>10} {'Mobile':>10} {'LineH':>12} {'Track':>8} {'WCAG1.4.4':>10}  Fluid Clamp"
        print(header)
        print("-" * len(header))
        for item in data["scale"]:
            status = "PASS" if item["fluid"]["wcag_1_4_4_pass"] else "WARN"
            print(
                f"{item['token']:<8} {item['desktop_px']:>7.2f}px {item['mobile_px']:>7.2f}px "
                f"{item['line_height_px']:>6.1f}px/{item['line_height_ratio']:<4.2f} "
                f"{item['letter_spacing_em']:>+6.3f}em {status:>10}  {item['fluid']['clamp']}"
            )
    return 0


if __name__ == "__main__":
    sys.exit(main())
