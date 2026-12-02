#!/usr/bin/env python3
"""Deterministic WCAG 2.2 & APCA (W3 0.0.98G-4g) Color Contrast Verifier (Python 3 stdlib only).

Supports:
- Input color formats: #RGB, #RRGGBB, rgb(r, g, b), and oklch(L C H)
- Accurate OKLCH -> OKLab -> linear sRGB -> gamut-mapped sRGB conversion
- Exact WCAG 2.2 relative luminance & contrast ratio (AA/AAA normal, large, UI)
- Exact APCA W3 0.0.98G-4g signed lightness contrast (Lc) & typography tier
- Modes: single pair (--fg/--bg), batch JSON (--palette), internal --self-test
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path
from typing import Any

HEX_RE = re.compile(r"^#([0-9a-fA-F]{3}|[0-9a-fA-F]{6})$")
RGB_RE = re.compile(
    r"^rgb\(\s*([0-9.]+%?)\s*[,\s]\s*([0-9.]+%?)\s*[,\s]\s*([0-9.]+%?)\s*\)$",
    re.IGNORECASE,
)
OKLCH_RE = re.compile(
    r"^oklch\(\s*([0-9.]+%?)\s+([0-9.]+)\s+([0-9.]+(?:deg)?)\s*\)$",
    re.IGNORECASE,
)


def _oklab_to_linear_srgb(L: float, a: float, b: float) -> tuple[float, float, float]:
    """Convert OKLab (L, a, b) to linear sRGB using Björn Ottosson's exact matrices."""
    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b

    l = l_ * l_ * l_
    m = m_ * m_ * m_
    s = s_ * s_ * s_

    r = +4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s
    g = -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s
    b_out = -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s
    return r, g, b_out


def _in_unit_gamut(r: float, g: float, b: float, eps: float = 1e-6) -> bool:
    return (-eps <= r <= 1.0 + eps) and (-eps <= g <= 1.0 + eps) and (-eps <= b <= 1.0 + eps)


def _linear_to_srgb_channel(c: float) -> float:
    c = max(0.0, min(1.0, c))
    if c <= 0.0031308:
        return 12.92 * c
    return 1.055 * (c ** (1.0 / 2.4)) - 0.055


def oklch_to_srgb(L: float, C: float, H_deg: float) -> tuple[tuple[int, int, int], bool]:
    """Convert OKLCH (L in [0,1], C >= 0, H in degrees) to 8-bit sRGB.

    If out of sRGB gamut, performs binary-search chroma reduction preserving L and H.
    Returns ((r, g, b), was_in_srgb_gamut).
    """
    L = max(0.0, min(1.0, L))
    C = max(0.0, C)
    h_rad = math.radians(H_deg % 360.0)
    cos_h = math.cos(h_rad)
    sin_h = math.sin(h_rad)

    r_lin, g_lin, b_lin = _oklab_to_linear_srgb(L, C * cos_h, C * sin_h)
    in_gamut = _in_unit_gamut(r_lin, g_lin, b_lin)

    if not in_gamut:
        lo, hi = 0.0, C
        for _ in range(32):
            mid = 0.5 * (lo + hi)
            rm, gm, bm = _oklab_to_linear_srgb(L, mid * cos_h, mid * sin_h)
            if _in_unit_gamut(rm, gm, bm):
                lo = mid
            else:
                hi = mid
        r_lin, g_lin, b_lin = _oklab_to_linear_srgb(L, lo * cos_h, lo * sin_h)

    r8 = round(_linear_to_srgb_channel(r_lin) * 255)
    g8 = round(_linear_to_srgb_channel(g_lin) * 255)
    b8 = round(_linear_to_srgb_channel(b_lin) * 255)
    return (r8, g8, b8), in_gamut


def parse_color(spec: str) -> dict[str, Any]:
    """Parse #RGB, #RRGGBB, rgb(r, g, b), or oklch(L C H) into normalized sRGB."""
    raw = spec.strip()

    m_hex = HEX_RE.match(raw)
    if m_hex:
        digits = m_hex.group(1)
        if len(digits) == 3:
            digits = "".join(ch * 2 for ch in digits)
        r = int(digits[0:2], 16)
        g = int(digits[2:4], 16)
        b = int(digits[4:6], 16)
        return {
            "input": raw,
            "format": "hex",
            "rgb": (r, g, b),
            "hex": f"#{r:02X}{g:02X}{b:02X}",
            "in_srgb_gamut": True,
        }

    m_rgb = RGB_RE.match(raw)
    if m_rgb:
        channels: list[int] = []
        for token in m_rgb.groups():
            if token.endswith("%"):
                val = round(float(token[:-1]) / 100.0 * 255.0)
            else:
                val = round(float(token))
            if not (0 <= val <= 255):
                raise ValueError(f"RGB channel out of range [0, 255] in '{raw}'.")
            channels.append(val)
        r, g, b = channels
        return {
            "input": raw,
            "format": "rgb",
            "rgb": (r, g, b),
            "hex": f"#{r:02X}{g:02X}{b:02X}",
            "in_srgb_gamut": True,
        }

    m_oklch = OKLCH_RE.match(raw)
    if m_oklch:
        l_str, c_str, h_str = m_oklch.groups()
        L = float(l_str[:-1]) / 100.0 if l_str.endswith("%") else float(l_str)
        C = float(c_str)
        H = float(h_str[:-3]) if h_str.lower().endswith("deg") else float(h_str)
        if not (0.0 <= L <= 1.0):
            raise ValueError(f"OKLCH lightness must be in [0, 1] or [0%, 100%] in '{raw}'.")
        (r, g, b), in_gamut = oklch_to_srgb(L, C, H)
        return {
            "input": raw,
            "format": "oklch",
            "rgb": (r, g, b),
            "hex": f"#{r:02X}{g:02X}{b:02X}",
            "in_srgb_gamut": in_gamut,
        }

    raise ValueError(
        f"Unsupported color format '{raw}'. Supported: #RGB, #RRGGBB, rgb(r, g, b), oklch(L C H)."
    )


def wcag_relative_luminance(rgb: tuple[int, int, int]) -> float:
    """Compute WCAG 2.1/2.2 relative luminance L in [0, 1]."""
    def linearize(channel_8bit: int) -> float:
        c = channel_8bit / 255.0
        if c <= 0.04045:
            return c / 12.92
        return ((c + 0.055) / 1.055) ** 2.4

    r, g, b = rgb
    return 0.2126 * linearize(r) + 0.7152 * linearize(g) + 0.0722 * linearize(b)


def wcag_contrast_ratio(fg_rgb: tuple[int, int, int], bg_rgb: tuple[int, int, int]) -> float:
    """Compute exact WCAG 2.2 contrast ratio in [1.0, 21.0]."""
    l1 = wcag_relative_luminance(fg_rgb)
    l2 = wcag_relative_luminance(bg_rgb)
    lighter, darker = (l1, l2) if l1 >= l2 else (l2, l1)
    return (lighter + 0.05) / (darker + 0.05)


def apca_contrast_lc(fg_rgb: tuple[int, int, int], bg_rgb: tuple[int, int, int]) -> float:
    """Compute APCA W3 0.0.98G-4g signed lightness contrast Lc.

    Positive Lc: dark text on light background (BoW).
    Negative Lc: light text on dark background (WoB).
    """
    main_trc = 2.4
    s_rco = 0.2126729
    s_gco = 0.7151522
    s_bco = 0.0721750

    blk_thrs = 0.022
    blk_clmp = 1.414
    delta_y_min = 0.0005

    norm_bg = 0.56
    norm_txt = 0.57
    rev_txt = 0.62
    rev_bg = 0.65

    scale_bow = 1.14
    scale_wob = 1.14
    lo_bow_offset = 0.027
    lo_wob_offset = 0.027
    lo_clip = 0.1

    def apca_y(rgb: tuple[int, int, int]) -> float:
        r, g, b = rgb
        y = (
            ((r / 255.0) ** main_trc) * s_rco
            + ((g / 255.0) ** main_trc) * s_gco
            + ((b / 255.0) ** main_trc) * s_bco
        )
        if y < blk_thrs:
            y += (blk_thrs - y) ** blk_clmp
        return y

    y_txt = apca_y(fg_rgb)
    y_bg = apca_y(bg_rgb)

    if abs(y_bg - y_txt) < delta_y_min:
        return 0.0

    if y_bg > y_txt:
        sapc = ((y_bg ** norm_bg) - (y_txt ** norm_txt)) * scale_bow
        if sapc < lo_clip:
            return 0.0
        return (sapc - lo_bow_offset) * 100.0
    else:
        sapc = ((y_bg ** rev_bg) - (y_txt ** rev_txt)) * scale_wob
        if sapc > -lo_clip:
            return 0.0
        return (sapc + lo_wob_offset) * 100.0


def apca_tier(lc: float) -> str:
    """Return recommended APCA legibility tier for a given signed Lc value."""
    abs_lc = abs(lc)
    if abs_lc >= 90.0:
        return "preferred-body (>=90: fluent 14-16px regular)"
    if abs_lc >= 75.0:
        return "minimum-body (>=75: 16px regular / 14px medium)"
    if abs_lc >= 60.0:
        return "content-text (>=60: 18px regular / 14-16px bold)"
    if abs_lc >= 45.0:
        return "large-headline-ui (>=45: >=24px bold / UI icons)"
    if abs_lc >= 30.0:
        return "non-text-spot (>=30: disabled / placeholder only)"
    return "fail (<30: insufficient perceptual contrast)"


def evaluate_pair(fg_spec: str, bg_spec: str, name: str | None = None, role: str | None = None) -> dict[str, Any]:
    """Evaluate a foreground/background pair under both WCAG 2.2 and APCA."""
    fg = parse_color(fg_spec)
    bg = parse_color(bg_spec)

    ratio = wcag_contrast_ratio(fg["rgb"], bg["rgb"])
    lc = apca_contrast_lc(fg["rgb"], bg["rgb"])
    polarity = "dark-on-light" if lc > 0 else ("light-on-dark" if lc < 0 else "equal")

    wcag_checks = {
        "AA_normal": ratio >= 4.5,
        "AA_large": ratio >= 3.0,
        "AA_ui": ratio >= 3.0,
        "AAA_normal": ratio >= 7.0,
        "AAA_large": ratio >= 4.5,
    }

    result: dict[str, Any] = {
        "fg": fg,
        "bg": bg,
        "wcag": {
            "contrast_ratio": round(ratio, 2),
            "exact_ratio": round(ratio, 4),
            "fg_luminance": round(wcag_relative_luminance(fg["rgb"]), 5),
            "bg_luminance": round(wcag_relative_luminance(bg["rgb"]), 5),
            "passes": wcag_checks,
        },
        "apca": {
            "lc": round(lc, 2),
            "abs_lc": round(abs(lc), 2),
            "polarity": polarity,
            "tier": apca_tier(lc),
        },
    }
    if name is not None:
        result["name"] = name
    if role is not None:
        role_norm = role.strip().lower()
        result["role"] = role_norm
        if role_norm == "body":
            result["role_pass"] = wcag_checks["AA_normal"]
        elif role_norm == "large":
            result["role_pass"] = wcag_checks["AA_large"]
        elif role_norm == "ui":
            result["role_pass"] = wcag_checks["AA_ui"]
        else:
            result["role_pass"] = wcag_checks["AA_normal"]
    return result


def run_self_test() -> dict[str, Any]:
    """Run deterministic internal verification against canonical WCAG & APCA vectors."""
    checks: list[dict[str, Any]] = []

    def assert_close(label: str, actual: float, expected: float, tol: float) -> None:
        ok = abs(actual - expected) <= tol
        checks.append(
            {
                "test": label,
                "actual": round(actual, 4),
                "expected": expected,
                "tolerance": tol,
                "pass": ok,
            }
        )

    # 1. Black on White: WCAG 21.0:1, APCA +106.04
    bw = evaluate_pair("#000000", "#FFFFFF")
    assert_close("wcag_black_on_white", bw["wcag"]["exact_ratio"], 21.0, 0.01)
    assert_close("apca_black_on_white", bw["apca"]["lc"], 106.04, 0.15)

    # 2. White on Black: WCAG 21.0:1, APCA -107.88
    wb = evaluate_pair("#FFFFFF", "#000000")
    assert_close("wcag_white_on_black", wb["wcag"]["exact_ratio"], 21.0, 0.01)
    assert_close("apca_white_on_black", wb["apca"]["lc"], -107.88, 0.15)

    # 3. Canonical AA boundary #767676 on #FFFFFF -> 4.54:1
    aa_edge = evaluate_pair("#767676", "#FFFFFF")
    assert_close("wcag_767676_on_white", aa_edge["wcag"]["contrast_ratio"], 4.54, 0.02)

    # 4. #RGB shorthand & rgb() parity
    short_pair = evaluate_pair("#000", "rgb(255, 255, 255)")
    assert_close("shorthand_and_rgb_parity", short_pair["wcag"]["exact_ratio"], 21.0, 0.01)

    # 5. OKLCH pure white / pure black conversion accuracy
    oklch_bw = evaluate_pair("oklch(0 0 0)", "oklch(1 0 0)")
    assert_close("oklch_endpoints", oklch_bw["wcag"]["exact_ratio"], 21.0, 0.01)

    # 6. OKLCH mid-blue (approx #2563EB) against white passes AA normal
    oklch_blue = evaluate_pair("oklch(0.505 0.210 263)", "#FFFFFF")
    checks.append(
        {
            "test": "oklch_blue_passes_aa_normal",
            "actual": oklch_blue["wcag"]["contrast_ratio"],
            "expected": ">= 4.5",
            "pass": oklch_blue["wcag"]["passes"]["AA_normal"],
        }
    )

    all_passed = all(c["pass"] for c in checks)
    return {"all_passed": all_passed, "checks": checks}


def format_human_pair(res: dict[str, Any]) -> str:
    wcag = res["wcag"]
    apca = res["apca"]
    p = wcag["passes"]
    title = f"[{res['name']}] " if "name" in res else ""
    gamut_note = ""
    if not res["fg"]["in_srgb_gamut"] or not res["bg"]["in_srgb_gamut"]:
        gamut_note = " (gamut-mapped to sRGB)"
    lines = [
        f"{title}{res['fg']['input']} ({res['fg']['hex']}) on {res['bg']['input']} ({res['bg']['hex']}){gamut_note}",
        f"  WCAG 2.2 : {wcag['contrast_ratio']:.2f}:1 | "
        f"AA-norm={'PASS' if p['AA_normal'] else 'FAIL'} "
        f"AA-large/UI={'PASS' if p['AA_large'] else 'FAIL'} "
        f"AAA-norm={'PASS' if p['AAA_normal'] else 'FAIL'}",
        f"  APCA Lc  : {apca['lc']:+.2f} ({apca['polarity']}) -> {apca['tier']}",
    ]
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Verify WCAG 2.2 contrast ratios and APCA (W3 0.0.98G-4g) Lc for hex, rgb(), and oklch() colors."
    )
    parser.add_argument("--fg", help="Foreground color (#RGB, #RRGGBB, rgb(...), oklch(...)).")
    parser.add_argument("--bg", help="Background color (#RGB, #RRGGBB, rgb(...), oklch(...)).")
    parser.add_argument(
        "--palette",
        help="Path to JSON file containing {\"pairs\": [{\"name\": ..., \"fg\": ..., \"bg\": ..., \"role\": \"body|large|ui\"}]}.",
    )
    parser.add_argument(
        "--min-wcag",
        type=float,
        default=None,
        help="Optional minimum WCAG contrast ratio gate (exits 1 if below).",
    )
    parser.add_argument(
        "--min-apca",
        type=float,
        default=None,
        help="Optional minimum APCA |Lc| gate (exits 1 if below).",
    )
    parser.add_argument(
        "--self-test",
        action="store_true",
        help="Run internal deterministic verification against canonical WCAG and APCA vectors.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Emit machine-readable JSON output.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.self_test:
        report = run_self_test()
        if args.json:
            print(json.dumps(report, indent=2))
        else:
            for chk in report["checks"]:
                status = "PASS" if chk["pass"] else "FAIL"
                print(f"[{status}] {chk['test']}: actual={chk['actual']} expected={chk['expected']}")
            print(f"Self-test result: {'ALL PASSED' if report['all_passed'] else 'FAILED'}")
        return 0 if report["all_passed"] else 1

    if args.palette:
        palette_path = Path(args.palette)
        if not palette_path.is_file():
            print(f"Error: palette file not found: {palette_path}", file=sys.stderr)
            return 2
        try:
            payload = json.loads(palette_path.read_text(encoding="utf-8"))
            pairs = payload.get("pairs", [])
            if not isinstance(pairs, list) or not pairs:
                raise ValueError("JSON must contain a non-empty 'pairs' array.")
        except Exception as exc:
            print(f"Error reading palette JSON: {exc}", file=sys.stderr)
            return 2

        results = []
        all_ok = True
        for idx, item in enumerate(pairs):
            try:
                res = evaluate_pair(
                    fg_spec=item["fg"],
                    bg_spec=item["bg"],
                    name=item.get("name", f"pair-{idx + 1}"),
                    role=item.get("role", "body"),
                )
            except Exception as exc:
                print(f"Error in pair #{idx + 1}: {exc}", file=sys.stderr)
                return 2
            gate_ok = bool(res.get("role_pass", True))
            if args.min_wcag is not None and res["wcag"]["contrast_ratio"] < args.min_wcag:
                gate_ok = False
            if args.min_apca is not None and res["apca"]["abs_lc"] < args.min_apca:
                gate_ok = False
            res["gate_pass"] = gate_ok
            if not gate_ok:
                all_ok = False
            results.append(res)

        if args.json:
            print(json.dumps({"all_passed": all_ok, "results": results}, indent=2))
        else:
            for res in results:
                print(format_human_pair(res))
                print(f"  Gate     : {'PASS' if res['gate_pass'] else 'FAIL'} (role={res.get('role', 'body')})")
        return 0 if all_ok else 1

    if args.fg and args.bg:
        try:
            res = evaluate_pair(args.fg, args.bg)
        except ValueError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 2

        gate_ok = True
        if args.min_wcag is not None and res["wcag"]["contrast_ratio"] < args.min_wcag:
            gate_ok = False
        if args.min_apca is not None and res["apca"]["abs_lc"] < args.min_apca:
            gate_ok = False
        res["gate_pass"] = gate_ok

        if args.json:
            print(json.dumps(res, indent=2))
        else:
            print(format_human_pair(res))
            if args.min_wcag is not None or args.min_apca is not None:
                print(f"  Gate     : {'PASS' if gate_ok else 'FAIL'}")
        return 0 if gate_ok else 1

    parser.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
