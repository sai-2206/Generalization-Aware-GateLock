#!/usr/bin/env python3
"""Phase O3: Generate 8 publication-quality PNG (300 dpi) + vector PDF & SVG figures from Task O CSVs."""

from __future__ import annotations

import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
TASK_O_DIR = ROOT / "results" / "task_o_final_closure"
TASK_N_DIR = ROOT / "results" / "task_n_full_comparison"
FIG_DIR = TASK_O_DIR / "figures"

METHODS = ["random_frozen_seed1", "greedy_ref", "gen_aware"]
LABELS = {
    "random_frozen_seed1": "Random (seed=1)",
    "greedy_ref": "Greedy Reference (T2 BC)",
    "gen_aware": "Generalization-Aware (λ=5.0, α=1.0)",
}
COLORS = {
    "random_frozen_seed1": "#3B6998",
    "greedy_ref": "#D97724",
    "gen_aware": "#2E8B57",
}
MARKERS = {"random_frozen_seed1": "o", "greedy_ref": "s", "gen_aware": "^"}
BENCHMARKS = ["c432", "c880", "c1908"]
BENCH_TITLES = {
    "c432": "C432 (36 PI, 7 PO)",
    "c880": "C880 (60 PI, 26 PO)",
    "c1908": "C1908 (33 PI, 25 PO)",
}
GS = [8, 16, 32, 64]

plt.rcParams.update(
    {
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "legend.fontsize": 8.2,
        "xtick.labelsize": 8.8,
        "ytick.labelsize": 8.8,
        "svg.fonttype": "none",
        "pdf.fonttype": 42,
    }
)


def _read(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def _save_all_formats(fig: plt.Figure, stem: str) -> list[str]:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    written = []
    for ext in ("png", "pdf", "svg"):
        p = FIG_DIR / f"{stem}.{ext}"
        kwargs = {"dpi": 300} if ext == "png" else {}
        fig.savefig(p, **kwargs)
        written.append(p.name)
    plt.close(fig)
    return written


def main() -> int:
    comp = _read(TASK_O_DIR / "final_comparative_results.csv")
    gen = _read(TASK_O_DIR / "final_generalization_results.csv")
    yos = _read(TASK_O_DIR / "final_resource_comparison.csv")
    seed_var = _read(TASK_N_DIR / "random_seed_variability.csv")

    def mval(bench: str, method: str, g: int, split: str, col: str) -> float:
        for r in comp:
            if r["benchmark"] == bench and r["method"] == method and int(r["g"]) == g and r["split"] == split:
                return float(r[col])
        raise KeyError((bench, method, g, split, col))

    def svals(bench: str, row_type: str, col: str) -> list[float]:
        return [
            float(r[col])
            for g in GS
            for r in seed_var
            if r["benchmark"] == bench and r["row_type"] == row_type and int(r["g"]) == g and r["split"] == "test"
        ]

    generated_files: list[str] = []

    # Fig 1: Three-method T2 Bit Corruption (BC%) on held-out test
    fig, axes = plt.subplots(1, 3, figsize=(13.5, 4.2))
    for ax, b in zip(axes, BENCHMARKS):
        for m in METHODS:
            ax.plot(GS, [mval(b, m, g, "test", "t2_bc_pct") for g in GS], marker=MARKERS[m], color=COLORS[m], lw=2.0, label=LABELS[m])
        ax.fill_between(GS, svals(b, "5seed_min", "t2_bc_pct"), svals(b, "5seed_max", "t2_bc_pct"), color=COLORS["random_frozen_seed1"], alpha=0.14, label="Random seeds 1-5 range")
        ax.set_title(BENCH_TITLES[b], fontweight="bold")
        ax.set_xlabel("Locked Gates (G)")
        ax.set_xticks(GS)
        ax.grid(True, ls="--", alpha=0.35)
    axes[0].set_ylabel("Held-Out Test T2 Bit Corruption (%)")
    axes[0].legend(loc="lower right")
    fig.suptitle("Held-Out Test T2 Bit Corruption Comparison (N = 5,000 Vectors)", fontweight="bold", fontsize=12)
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    generated_files.extend(_save_all_formats(fig, "fig01_t2_bit_corruption"))

    # Fig 2: Three-method T2 Vector Corruption (VC%) on held-out test
    fig, axes = plt.subplots(1, 3, figsize=(13.5, 4.2))
    for ax, b in zip(axes, BENCHMARKS):
        for m in METHODS:
            ax.plot(GS, [mval(b, m, g, "test", "t2_vc_pct") for g in GS], marker=MARKERS[m], color=COLORS[m], lw=2.0, label=LABELS[m])
        ax.fill_between(GS, svals(b, "5seed_min", "t2_vc_pct"), svals(b, "5seed_max", "t2_vc_pct"), color=COLORS["random_frozen_seed1"], alpha=0.14, label="Random seeds 1-5 range")
        ax.set_title(BENCH_TITLES[b], fontweight="bold")
        ax.set_xlabel("Locked Gates (G)")
        ax.set_xticks(GS)
        ax.set_ylim(50, 102)
        ax.grid(True, ls="--", alpha=0.35)
    axes[0].set_ylabel("Held-Out Test T2 Vector Corruption (%)")
    axes[0].legend(loc="lower right")
    fig.suptitle("Held-Out Test T2 Vector Corruption Comparison (N = 5,000 Vectors)", fontweight="bold", fontsize=12)
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    generated_files.extend(_save_all_formats(fig, "fig02_t2_vector_corruption"))

    # Fig 3: Held-out 5-subset variability comparison (t2_bc_subset5_std_pct)
    x = np.arange(len(GS))
    w = 0.25
    fig, axes = plt.subplots(1, 3, figsize=(13.5, 4.2))
    for ax, b in zip(axes, BENCHMARKS):
        for idx, m in enumerate(METHODS):
            vals = [mval(b, m, g, "test", "t2_bc_subset5_std_pct") for g in GS]
            ax.bar(x + (idx - 1) * w, vals, width=w, color=COLORS[m], label=LABELS[m])
        ax.set_title(BENCH_TITLES[b], fontweight="bold")
        ax.set_xlabel("Locked Gates (G)")
        ax.set_xticks(x, [str(g) for g in GS])
        ax.grid(True, axis="y", ls="--", alpha=0.35)
    axes[0].set_ylabel("5-Subset Std Dev on T2 BC (pp)")
    axes[0].legend(loc="upper left")
    fig.suptitle("Held-Out Test Variability Across 5 Disjoint 1,000-Vector Subsets", fontweight="bold", fontsize=12)
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    generated_files.extend(_save_all_formats(fig, "fig03_held_out_subset_variability"))

    # Fig 4: Generalization-gap comparison |Train - Test| on T2 BC%
    fig, axes = plt.subplots(1, 3, figsize=(13.5, 4.2))
    for ax, b in zip(axes, BENCHMARKS):
        for idx, m in enumerate(METHODS):
            gaps = [
                float(r["abs_gap_train_test"])
                for g in GS
                for r in gen
                if r["benchmark"] == b and r["method"] == m and int(r["g"]) == g and r["metric"] == "t2_bc_pct"
            ]
            ax.bar(x + (idx - 1) * w, gaps, width=w, color=COLORS[m], label=LABELS[m])
        ax.set_title(BENCH_TITLES[b], fontweight="bold")
        ax.set_xlabel("Locked Gates (G)")
        ax.set_xticks(x, [str(g) for g in GS])
        ax.grid(True, axis="y", ls="--", alpha=0.35)
    axes[0].set_ylabel("|Train - Test| Gap on T2 BC (pp)")
    axes[0].legend(loc="upper right")
    fig.suptitle("Train-to-Test Generalization Gap Comparison (T2 Bit Corruption)", fontweight="bold", fontsize=12)
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    generated_files.extend(_save_all_formats(fig, "fig04_generalization_gap"))

    # Fig 5: T3 single-fault mean BC% and T4 fixed-pattern BC% comparative results
    fig, axes = plt.subplots(2, 3, figsize=(13.5, 7.6))
    for cidx, b in enumerate(BENCHMARKS):
        ax3, ax4 = axes[0, cidx], axes[1, cidx]
        for m in METHODS:
            ax3.plot(GS, [mval(b, m, g, "test", "t3_mean_bc_pct") for g in GS], marker=MARKERS[m], color=COLORS[m], lw=2.0, label=LABELS[m])
            ax4.plot(GS, [mval(b, m, g, "test", "t4_bc_pct") for g in GS], marker=MARKERS[m], color=COLORS[m], lw=2.0, label=LABELS[m])
        ax3.set_title(f"{BENCH_TITLES[b]} — T3 Single-Fault Mean", fontweight="bold")
        ax4.set_title(f"{BENCH_TITLES[b]} — T4 Fixed Random Pattern", fontweight="bold")
        ax4.set_xlabel("Locked Gates (G)")
        for ax in (ax3, ax4):
            ax.set_xticks(GS)
            ax.grid(True, ls="--", alpha=0.35)
    axes[0, 0].set_ylabel("T3 Mean Bit Corruption (%)")
    axes[1, 0].set_ylabel("T4 Bit Corruption (%)")
    axes[0, 0].legend(loc="upper right")
    fig.suptitle("Held-Out Test T3 (Single-Fault) and T4 (Fixed-Pattern) Comparative Trade-Offs", fontweight="bold", fontsize=12)
    fig.tight_layout(rect=[0, 0, 1, 0.94])
    generated_files.extend(_save_all_formats(fig, "fig05_t3_t4_comparison"))

    # Fig 6: Random-seed variability (seeds 1..5 mean ± std + scatter vs deterministic selectors)
    fig, axes = plt.subplots(1, 3, figsize=(13.5, 4.4))
    for ax, b in zip(axes, BENCHMARKS):
        means = svals(b, "5seed_mean", "t2_bc_pct")
        stds = svals(b, "5seed_std", "t2_bc_pct")
        ax.errorbar(GS, means, yerr=stds, fmt="o-", color=COLORS["random_frozen_seed1"], capsize=4, lw=2.0, label="Random seeds 1-5 (mean ± std)")
        for s in (1, 2, 3, 4, 5):
            ys = [float(r["t2_bc_pct"]) for g in GS for r in seed_var if r["benchmark"] == b and r["row_type"] == "per_seed" and r["seed"] == str(s) and int(r["g"]) == g and r["split"] == "test"]
            ax.scatter(GS, ys, color="#7AA1C7", s=22, alpha=0.8)
        for m in ("greedy_ref", "gen_aware"):
            ax.plot(GS, [mval(b, m, g, "test", "t2_bc_pct") for g in GS], marker=MARKERS[m], color=COLORS[m], lw=2.2, label=LABELS[m])
        ax.set_title(BENCH_TITLES[b], fontweight="bold")
        ax.set_xlabel("Locked Gates (G)")
        ax.set_xticks(GS)
        ax.grid(True, ls="--", alpha=0.35)
    axes[0].set_ylabel("Held-Out Test T2 Bit Corruption (%)")
    axes[0].legend(loc="lower right", fontsize=7.8)
    fig.suptitle("Random-Seed Variability (Seeds 1-5) vs Deterministic Fault-Impact Selectors", fontweight="bold", fontsize=12)
    fig.tight_layout(rect=[0, 0, 1, 0.92])
    generated_files.extend(_save_all_formats(fig, "fig06_random_seed_variability"))

    # Fig 7: Generic Yosys synthesis logic-cell count comparison (_orig, _open, _activity_fixture)
    fig, axes = plt.subplots(2, 3, figsize=(13.5, 7.6))
    for cidx, b in enumerate(BENCHMARKS):
        axo, axf = axes[0, cidx], axes[1, cidx]
        orig_c = [int(r["logic_cells"]) for r in yos if r["benchmark"] == b and int(r["g"]) == 0][0]
        for idx, m in enumerate(METHODS):
            co = [int(r["logic_cells"]) for g in GS for r in yos if r["benchmark"] == b and r["method"] == m and int(r["g"]) == g and r["circuit_role"] == "open_locked_external_keys"]
            cf = [int(r["logic_cells"]) for g in GS for r in yos if r["benchmark"] == b and r["method"] == m and int(r["g"]) == g and r["circuit_role"] == "parameterized_full_hardware"]
            axo.bar(x + (idx - 1) * w, co, width=w, color=COLORS[m], label=LABELS[m])
            axf.bar(x + (idx - 1) * w, cf, width=w, color=COLORS[m], label=LABELS[m])
        for ax, role_lbl in (
            (axo, f"{BENCH_TITLES[b]} — Open (_open)"),
            (axf, f"{BENCH_TITLES[b]} — Fixture (_activity_fixture)"),
        ):
            ax.axhline(orig_c, color="black", ls=":", lw=1.3, label=f"Original ({orig_c} cells; _top folds ≈ {orig_c})")
            ax.set_title(role_lbl, fontweight="bold")
            ax.set_xticks(x, [str(g) for g in GS])
            ax.grid(True, axis="y", ls="--", alpha=0.35)
        axf.set_xlabel("Locked Gates (G)")
    axes[0, 0].set_ylabel("Net Yosys Logic Cells ($scopeinfo excl.)")
    axes[1, 0].set_ylabel("Net Yosys Logic Cells ($scopeinfo excl.)")
    axes[0, 0].legend(fontsize=7.3, loc="upper left")
    fig.suptitle("Generic Yosys Net Logic-Cell Counts ($scopeinfo Metadata Excluded)", fontweight="bold", fontsize=12)
    fig.tight_layout(rect=[0, 0, 1, 0.94])
    generated_files.extend(_save_all_formats(fig, "fig07_yosys_logic_cells"))

    # Fig 8: Generic Yosys relative resource overhead (%) vs _orig
    fig, axes = plt.subplots(2, 3, figsize=(13.5, 7.6))
    for cidx, b in enumerate(BENCHMARKS):
        axo, axf = axes[0, cidx], axes[1, cidx]
        for idx, m in enumerate(METHODS):
            oo = [float(r["logic_overhead_pct"]) for g in GS for r in yos if r["benchmark"] == b and r["method"] == m and int(r["g"]) == g and r["circuit_role"] == "open_locked_external_keys"]
            of = [float(r["logic_overhead_pct"]) for g in GS for r in yos if r["benchmark"] == b and r["method"] == m and int(r["g"]) == g and r["circuit_role"] == "parameterized_full_hardware"]
            axo.bar(x + (idx - 1) * w, oo, width=w, color=COLORS[m], label=LABELS[m])
            axf.bar(x + (idx - 1) * w, of, width=w, color=COLORS[m], label=LABELS[m])
        axo.set_title(f"{BENCH_TITLES[b]} — _open Overhead (%)", fontweight="bold")
        axf.set_title(f"{BENCH_TITLES[b]} — _activity_fixture Overhead (%)", fontweight="bold")
        axf.set_xlabel("Locked Gates (G)")
        for ax in (axo, axf):
            ax.set_xticks(x, [str(g) for g in GS])
            ax.grid(True, axis="y", ls="--", alpha=0.35)
    axes[0, 0].set_ylabel("Logic-Cell Overhead vs _orig (%)")
    axes[1, 0].set_ylabel("Logic-Cell Overhead vs _orig (%)")
    axes[0, 0].legend(fontsize=7.8, loc="upper left")
    fig.suptitle("Generic Yosys Logic-Cell Overhead Relative to Unlocked Original Circuit (%)", fontweight="bold", fontsize=12)
    fig.tight_layout(rect=[0, 0, 1, 0.94])
    generated_files.extend(_save_all_formats(fig, "fig08_yosys_resource_overhead"))

    print(f"Generated {len(generated_files)} figure files ({len(generated_files)//3} sets x PNG/PDF/SVG)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
