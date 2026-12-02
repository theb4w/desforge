#!/usr/bin/env python3
"""Deterministic A/B Test Sample Size Calculator & Sample Ratio Mismatch (SRM) Checker.

Uses Python 3 standard library only (zero external dependencies: math + statistics.NormalDist).
Runs cleanly on Windows and POSIX via `python -B ab_sample_size.py ...`.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from dataclasses import asdict, dataclass
from statistics import NormalDist
from typing import Sequence

STD_NORMAL = NormalDist(0.0, 1.0)
SRM_ALPHA_THRESHOLD = 0.001


# ---------------------------------------------------------------------------
# Mathematical Helpers (Pure Python Stdlib)
# ---------------------------------------------------------------------------


def parse_rate(raw: str) -> float:
    """Parse a proportion written as decimal ('0.05') or percentage ('5%')."""
    text = raw.strip()
    if text.endswith("%"):
        value = float(text[:-1].strip()) / 100.0
    else:
        value = float(text)
    return value


def _regularized_gamma_p_series(a: float, x: float) -> float:
    """Compute regularized lower incomplete gamma P(a, x) via series expansion (x < a + 1)."""
    if x <= 0.0:
        return 0.0
    ap = a
    term = 1.0 / a
    total = term
    for _ in range(500):
        ap += 1.0
        term *= x / ap
        total += term
        if abs(term) <= abs(total) * 1e-14:
            break
    return total * math.exp(-x + a * math.log(x) - math.lgamma(a))


def _regularized_gamma_q_cf(a: float, x: float) -> float:
    """Compute regularized upper incomplete gamma Q(a, x) via modified Lentz continued fraction."""
    fpmin = 1e-300
    b = x + 1.0 - a
    c = 1.0 / fpmin
    d = 1.0 / b if abs(b) > fpmin else 1.0 / fpmin
    h = d
    for i in range(1, 500):
        an = -i * (i - a)
        b += 2.0
        d = an * d + b
        if abs(d) < fpmin:
            d = fpmin
        c = b + an / c
        if abs(c) < fpmin:
            c = fpmin
        d = 1.0 / d
        delta = d * c
        h *= delta
        if abs(delta - 1.0) <= 1e-14:
            break
    return math.exp(-x + a * math.log(x) - math.lgamma(a)) * h


def chi_square_sf(chi2: float, df: int) -> float:
    """Compute exact upper-tail p-value P(X^2 >= chi2) for degrees of freedom df >= 1."""
    if df < 1:
        raise ValueError("Degrees of freedom must be >= 1.")
    if chi2 <= 0.0:
        return 1.0
    if df == 1:
        # Exact closed form: for chi^2 with df=1, P(X^2 >= x) = erfc(sqrt(x / 2))
        return math.erfc(math.sqrt(chi2 / 2.0))
    a = df / 2.0
    x = chi2 / 2.0
    if x < a + 1.0:
        return max(0.0, min(1.0, 1.0 - _regularized_gamma_p_series(a, x)))
    return max(0.0, min(1.0, _regularized_gamma_q_cf(a, x)))


# ---------------------------------------------------------------------------
# Sample Size Calculation
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class SampleSizeResult:
    mode: str
    baseline_rate: float
    target_rate: float
    mde_relative: float
    mde_absolute: float
    alpha: float
    alpha_adjusted: float
    bonferroni_applied: bool
    power: float
    tails: int
    variants: int
    z_alpha: float
    z_beta: float
    sample_size_per_variant: int
    total_sample_size: int
    daily_traffic: int | None
    estimated_days: int | None
    min_cycles: int
    recommended_min_days: int
    effective_planned_days: int | None
    warnings: list[str]


def compute_sample_size(
    baseline: float,
    mde_relative: float | None = None,
    mde_absolute: float | None = None,
    alpha: float = 0.05,
    power: float = 0.80,
    tails: int = 2,
    variants: int = 2,
    bonferroni: bool = False,
    daily_traffic: int | None = None,
    min_cycles: int = 2,
) -> SampleSizeResult:
    if not (0.0 < baseline < 1.0):
        raise ValueError(f"baseline must be strictly between 0 and 1, got {baseline}.")
    if (mde_relative is None) == (mde_absolute is None):
        raise ValueError("Specify exactly one of mde_relative or mde_absolute.")
    if not (0.0 < alpha < 1.0):
        raise ValueError(f"alpha must be strictly between 0 and 1, got {alpha}.")
    if not (0.0 < power < 1.0):
        raise ValueError(f"power must be strictly between 0 and 1, got {power}.")
    if tails not in (1, 2):
        raise ValueError(f"tails must be 1 or 2, got {tails}.")
    if variants < 2:
        raise ValueError(f"variants must be >= 2 (control + at least 1 treatment), got {variants}.")
    if min_cycles < 1:
        raise ValueError(f"min_cycles must be >= 1, got {min_cycles}.")
    if daily_traffic is not None and daily_traffic <= 0:
        raise ValueError(f"daily_traffic must be > 0, got {daily_traffic}.")

    if mde_relative is not None:
        if mde_relative == 0.0:
            raise ValueError("mde_relative must be non-zero.")
        target = baseline * (1.0 + mde_relative)
        mde_abs = target - baseline
        mde_rel = mde_relative
    else:
        assert mde_absolute is not None
        if mde_absolute == 0.0:
            raise ValueError("mde_absolute must be non-zero.")
        target = baseline + mde_absolute
        mde_abs = mde_absolute
        mde_rel = mde_abs / baseline

    if not (0.0 < target < 1.0):
        raise ValueError(
            f"Computed target conversion rate ({target:.6f}) must be strictly between 0 and 1."
        )

    comparisons = variants - 1
    alpha_adj = alpha / comparisons if bonferroni else alpha

    z_alpha = STD_NORMAL.inv_cdf(1.0 - alpha_adj / tails)
    z_beta = STD_NORMAL.inv_cdf(power)

    p1 = baseline
    p2 = target
    p_bar = (p1 + p2) / 2.0

    term_null = z_alpha * math.sqrt(2.0 * p_bar * (1.0 - p_bar))
    term_alt = z_beta * math.sqrt(p1 * (1.0 - p1) + p2 * (1.0 - p2))
    n_per_variant = math.ceil(((term_null + term_alt) ** 2) / ((p2 - p1) ** 2))
    total_sample = n_per_variant * variants

    recommended_min_days = min_cycles * 7
    estimated_days: int | None = None
    effective_planned_days: int | None = None
    warnings: list[str] = []

    if tails == 1:
        warnings.append(
            "One-tailed test selected. Two-tailed (--tails 2) is strongly recommended to detect regressions."
        )
    if variants > 2 and not bonferroni:
        warnings.append(
            f"Multi-variant test ({variants} arms) without --bonferroni inflates family-wise Type I error."
        )
    if power < 0.80:
        warnings.append(
            f"Statistical power ({power:.2f}) is below the 0.80 minimum standard; high false-negative risk."
        )

    if daily_traffic is not None:
        estimated_days = math.ceil(total_sample / daily_traffic)
        effective_planned_days = max(estimated_days, recommended_min_days)
        if estimated_days < recommended_min_days:
            warnings.append(
                f"Estimated sample duration ({estimated_days} days) is under {recommended_min_days} days "
                f"({min_cycles} full business cycles). Run at least {recommended_min_days} days to control "
                "day-of-week seasonality and novelty effects."
            )
        if estimated_days > 60:
            warnings.append(
                f"Estimated duration ({estimated_days} days) exceeds 60 days. Risk of browser state decay "
                "and seasonality drift; consider testing a higher-leverage change (larger MDE) or using qualitative research."
            )

    return SampleSizeResult(
        mode="sample_size",
        baseline_rate=round(p1, 6),
        target_rate=round(p2, 6),
        mde_relative=round(mde_rel, 6),
        mde_absolute=round(mde_abs, 6),
        alpha=alpha,
        alpha_adjusted=round(alpha_adj, 6),
        bonferroni_applied=bonferroni,
        power=power,
        tails=tails,
        variants=variants,
        z_alpha=round(z_alpha, 6),
        z_beta=round(z_beta, 6),
        sample_size_per_variant=n_per_variant,
        total_sample_size=total_sample,
        daily_traffic=daily_traffic,
        estimated_days=estimated_days,
        min_cycles=min_cycles,
        recommended_min_days=recommended_min_days,
        effective_planned_days=effective_planned_days,
        warnings=warnings,
    )


# ---------------------------------------------------------------------------
# Sample Ratio Mismatch (SRM) Checker
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class SRMResult:
    mode: str
    observed_counts: list[int]
    total_sample: int
    expected_split: list[float]
    expected_counts: list[float]
    chi_square: float
    degrees_of_freedom: int
    p_value: float
    alpha_threshold: float
    srm_detected: bool
    status: str
    message: str


def check_srm(
    observed_counts: Sequence[int],
    expected_split: Sequence[float] | None = None,
    alpha_threshold: float = SRM_ALPHA_THRESHOLD,
) -> SRMResult:
    if len(observed_counts) < 2:
        raise ValueError("SRM check requires at least 2 variant counts.")
    if any(n < 0 for n in observed_counts):
        raise ValueError("Observed variant counts must be non-negative integers.")
    total = sum(observed_counts)
    if total <= 0:
        raise ValueError("Total observed sample must be > 0.")

    k = len(observed_counts)
    if expected_split is None:
        split = [1.0 / k] * k
    else:
        if len(expected_split) != k:
            raise ValueError(
                f"expected_split length ({len(expected_split)}) must match observed arm count ({k})."
            )
        if any(p <= 0.0 for p in expected_split):
            raise ValueError("All expected split proportions must be > 0.")
        split_sum = sum(expected_split)
        if not math.isclose(split_sum, 1.0, rel_tol=1e-4, abs_tol=1e-4):
            raise ValueError(f"expected_split must sum to 1.0, got {split_sum:.6f}.")
        split = [p / split_sum for p in expected_split]

    expected_counts = [total * p for p in split]
    chi2 = sum(((obs - exp) ** 2) / exp for obs, exp in zip(observed_counts, expected_counts))
    df = k - 1
    p_val = chi_square_sf(chi2, df)
    srm_detected = p_val < alpha_threshold

    if srm_detected:
        status = "FAIL"
        message = (
            f"SRM DETECTED (chi2={chi2:.4f}, df={df}, p={p_val:.6g} < {alpha_threshold}). "
            "Experiment data is invalid; halt analysis and investigate bucketing, redirects, or telemetry drops."
        )
    else:
        status = "PASS"
        message = (
            f"No SRM detected (chi2={chi2:.4f}, df={df}, p={p_val:.6f} >= {alpha_threshold}). "
            "Observed traffic split is consistent with expected allocation."
        )

    return SRMResult(
        mode="srm",
        observed_counts=list(observed_counts),
        total_sample=total,
        expected_split=[round(p, 6) for p in split],
        expected_counts=[round(e, 2) for e in expected_counts],
        chi_square=round(chi2, 6),
        degrees_of_freedom=df,
        p_value=p_val,
        alpha_threshold=alpha_threshold,
        srm_detected=srm_detected,
        status=status,
        message=message,
    )


# ---------------------------------------------------------------------------
# Self-Test Suite
# ---------------------------------------------------------------------------


def run_self_test() -> int:
    """Verify deterministic sample size benchmarks and chi-square SRM calculations."""
    # Benchmark 1: 5% baseline, +10% relative MDE (5.5%), alpha=0.05 two-tailed, power=0.80 -> 31,234
    res1 = compute_sample_size(
        baseline=0.05, mde_relative=0.10, alpha=0.05, power=0.80, tails=2, variants=2, daily_traffic=5000
    )
    assert res1.sample_size_per_variant == 31234, (
        f"Expected 31234 per variant, got {res1.sample_size_per_variant}"
    )
    assert res1.total_sample_size == 62468, f"Expected 62468 total, got {res1.total_sample_size}"
    assert res1.estimated_days == 13, f"Expected 13 estimated days, got {res1.estimated_days}"
    assert res1.effective_planned_days == 14, (
        f"Expected 14 effective planned days, got {res1.effective_planned_days}"
    )
    assert len(res1.warnings) >= 1, "Expected under-14-day business-cycle warning."

    # Benchmark 2: Absolute MDE equivalence (+0.005 on 0.05 == +10% relative)
    res2 = compute_sample_size(baseline=0.05, mde_absolute=0.005, alpha=0.05, power=0.80, tails=2)
    assert res2.sample_size_per_variant == 31234, (
        f"Absolute MDE mismatch: got {res2.sample_size_per_variant}"
    )

    # Benchmark 3: Multi-variant with Bonferroni correction increases sample size per arm
    res3 = compute_sample_size(
        baseline=0.05, mde_relative=0.10, alpha=0.05, power=0.80, tails=2, variants=3, bonferroni=True
    )
    assert math.isclose(res3.alpha_adjusted, 0.025, rel_tol=1e-6)
    assert res3.sample_size_per_variant > res1.sample_size_per_variant
    assert res3.total_sample_size == res3.sample_size_per_variant * 3

    # Benchmark 4: SRM PASS on 10,000 vs 10,050 (equal split)
    srm_pass = check_srm([10000, 10050])
    assert not srm_pass.srm_detected, f"Unexpected SRM failure on 10000/10050: {srm_pass}"
    assert srm_pass.p_value > 0.70, f"Unexpected p-value: {srm_pass.p_value}"

    # Benchmark 5: SRM FAIL on 10,000 vs 9,200 (chi2 = 33.3333, p ~ 7.76e-9 < 0.001)
    srm_fail = check_srm([10000, 9200])
    assert srm_fail.srm_detected, f"Failed to detect SRM on 10000/9200: {srm_fail}"
    assert math.isclose(srm_fail.chi_square, 33.333333, rel_tol=1e-5)
    assert srm_fail.p_value < 1e-7

    # Benchmark 6: Multi-arm (df=2) SRM PASS and FAIL
    srm_3_pass = check_srm([10000, 10020, 9980])
    assert not srm_3_pass.srm_detected
    srm_3_fail = check_srm([10000, 10000, 9100])
    assert srm_3_fail.srm_detected
    assert srm_3_fail.degrees_of_freedom == 2

    print(
        json.dumps(
            {
                "self_test": "PASS",
                "checks_passed": 6,
                "benchmark_5pct_10rel_per_variant": res1.sample_size_per_variant,
                "benchmark_srm_pass_p": round(srm_pass.p_value, 6),
                "benchmark_srm_fail_p": srm_fail.p_value,
            },
            indent=2,
        )
    )
    return 0


# ---------------------------------------------------------------------------
# Formatting & CLI Entrypoint
# ---------------------------------------------------------------------------


def format_sample_size_text(res: SampleSizeResult) -> str:
    lines = [
        "=== A/B Experiment Sample Size Plan (Two-Proportion Z-Test) ===",
        f"Baseline Rate (p1):       {res.baseline_rate * 100:.3f}%",
        f"Target Rate (p2):         {res.target_rate * 100:.3f}% "
        f"(MDE: {res.mde_relative * 100:+.2f}% relative / {res.mde_absolute * 100:+.3f} pp absolute)",
        f"Significance (alpha):     {res.alpha} (adjusted: {res.alpha_adjusted}, "
        f"tails={res.tails}, bonferroni={res.bonferroni_applied})",
        f"Statistical Power (1-b):  {res.power * 100:.1f}% (Z_alpha={res.z_alpha:.4f}, Z_beta={res.z_beta:.4f})",
        f"Variants (incl. Control): {res.variants}",
        f"Required Sample / Arm:    {res.sample_size_per_variant:,}",
        f"Total Required Sample:    {res.total_sample_size:,}",
    ]
    if res.daily_traffic is not None and res.estimated_days is not None:
        lines.extend(
            [
                f"Daily Eligible Traffic:   {res.daily_traffic:,} visitors/day",
                f"Estimated Sample Days:    {res.estimated_days} days",
                f"Min Business-Cycle Floor: {res.recommended_min_days} days ({res.min_cycles} weeks)",
                f"Planned Test Horizon:     {res.effective_planned_days} days",
            ]
        )
    if res.warnings:
        lines.append("Warnings:")
        for w in res.warnings:
            lines.append(f"  - {w}")
    return "\n".join(lines)


def format_srm_text(res: SRMResult) -> str:
    lines = [
        "=== Sample Ratio Mismatch (SRM) Goodness-of-Fit Check ===",
        f"Status:            {res.status}",
        f"Observed Counts:   {res.observed_counts} (Total: {res.total_sample:,})",
        f"Expected Split:    {res.expected_split}",
        f"Expected Counts:   {res.expected_counts}",
        f"Chi-Square (df={res.degrees_of_freedom}): {res.chi_square:.6f}",
        f"Exact p-value:     {res.p_value:.6g} (threshold: {res.alpha_threshold})",
        f"Diagnosis:         {res.message}",
    ]
    return "\n".join(lines)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Deterministic A/B Sample Size Calculator & SRM Chi-Square Checker (stdlib only)."
    )
    parser.add_argument("--self-test", action="store_true", help="Run built-in verification tests.")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON output.")

    # Sample size mode
    parser.add_argument(
        "--baseline",
        type=str,
        help="Baseline conversion rate as decimal (0.05) or percentage (5%%).",
    )
    parser.add_argument(
        "--mde",
        type=str,
        help="Relative Minimum Detectable Effect as decimal (0.10) or percentage (10%%).",
    )
    parser.add_argument(
        "--mde-abs",
        type=str,
        help="Absolute Minimum Detectable Effect as decimal (0.005) or percentage (0.5%%).",
    )
    parser.add_argument("--alpha", type=float, default=0.05, help="Significance level (default: 0.05).")
    parser.add_argument("--power", type=float, default=0.80, help="Statistical power 1-beta (default: 0.80).")
    parser.add_argument("--tails", type=int, choices=[1, 2], default=2, help="1- or 2-tailed test (default: 2).")
    parser.add_argument("--variants", type=int, default=2, help="Total arms including control (default: 2).")
    parser.add_argument(
        "--bonferroni",
        action="store_true",
        help="Apply Bonferroni correction alpha / (variants - 1).",
    )
    parser.add_argument(
        "--daily-traffic",
        type=int,
        default=None,
        help="Total daily eligible visitors across all arms.",
    )
    parser.add_argument(
        "--min-cycles",
        type=int,
        default=2,
        help="Minimum full 7-day business cycles recommended (default: 2 = 14 days).",
    )

    # SRM mode
    parser.add_argument(
        "--srm",
        nargs="+",
        type=int,
        metavar="N",
        help="Observed sample counts per arm (e.g., --srm 10000 9200).",
    )
    parser.add_argument(
        "--expected-split",
        type=str,
        default=None,
        help="Comma-separated expected split proportions summing to 1.0 (e.g., 0.5,0.5).",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.self_test:
        return run_self_test()

    if args.srm is not None:
        split: list[float] | None = None
        if args.expected_split:
            split = [float(part.strip()) for part in args.expected_split.split(",") if part.strip()]
        try:
            res = check_srm(args.srm, expected_split=split)
        except ValueError as exc:
            print(f"Error: {exc}", file=sys.stderr)
            return 2

        if args.json:
            print(json.dumps(asdict(res), indent=2))
        else:
            print(format_srm_text(res))
        return 1 if res.srm_detected else 0

    if args.baseline is None:
        parser.print_help(sys.stderr)
        return 2

    try:
        baseline = parse_rate(args.baseline)
        mde_rel = parse_rate(args.mde) if args.mde is not None else None
        mde_abs = parse_rate(args.mde_abs) if args.mde_abs is not None else None
        res = compute_sample_size(
            baseline=baseline,
            mde_relative=mde_rel,
            mde_absolute=mde_abs,
            alpha=args.alpha,
            power=args.power,
            tails=args.tails,
            variants=args.variants,
            bonferroni=args.bonferroni,
            daily_traffic=args.daily_traffic,
            min_cycles=args.min_cycles,
        )
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    if args.json:
        print(json.dumps(asdict(res), indent=2))
    else:
        print(format_sample_size_text(res))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
