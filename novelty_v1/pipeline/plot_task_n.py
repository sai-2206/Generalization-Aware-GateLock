#!/usr/bin/env python3
"""Generate unified multi-benchmark figures for Task N strictly from consolidated CSVs."""

from __future__ import annotations

import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
TASK_N_DIR = ROOT / "results" / "task_n_full_comparison"
FIG_DIR = TASK_N_DIR / "figures"

METHOD_LABELS = {
    "random_frozen_seed1": "Random (seed=1)",
    "greedy_ref": "Greedy Reference (T2 BC)",
    "gen_aware": "Generalization-Aware (λ=5, α=1)",
}
COLORS = {
    "random_frozen_seed1": "#4C72B0",
    "greedy_ref": "#DD8452",
    "gen_aware": "#55A868",
}
MARKERS = {"random_frozen_seed1": "o", "greedy_ref": "s", "gen_aware": "^"}


def _read(name: str) -> list[dict]:
    with (TASK_N_DIR / name).open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def main() -> int:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    comp = _read("comparative_metrics.csv")
    gen = _read("generalization_summary.csv")
    yosys = _read("yosys_resource_summary.csv")
    seed_var = _read("random_seed_variability.csv")

    benchmarks = ["c432", "c880", "c1908"]
    gs = [8, 16, 32, 64]
    methods = ["random_frozen_seed1", "greedy_ref", "gen_aware"]

    def mval(bench: str, method: str, g: int, split: str, col: str) -> float:
        for r in comp:
            if r["benchmark"] == bench and r["method"] == method and int(r["g"]) == g and r["split"] == split:
                return float(r[col])
        raise KeyError((bench, method, g, split, col))

    # Fig 1: Held-out T2 BC% and T2 VC% across all 3 benchmarks (2x3)
    fig, axes = plt.subplots(2, 3, figsize=(14, 7.8), dpi=160)
    for col_idx, b in enumerate(benchmarks):
        ax_bc = axes[0, col_idx]
        ax_vc = axes[1, col_idx]
        for m in methods:
            ax_bc.plot(gs, [mval(b, m, g, "test", "t2_bc_pct") for g in gs], marker=MARKERS[m], color=COLORS[m], lw=2, label=METHOD_LABELS[m])
            ax_vc.plot(gs, [mval(b, m, g, "test", "t2_vc_pct") for g in gs], marker=MARKERS[m], color=COLORS[m], lw=2, label=METHOD_LABELS[m])
        # 5-seed random band
        bc_lo = [float(r["t2_bc_pct"]) for g in gs for r in seed_var if r["benchmark"] == b and r["row_type"] == "5seed_min" and int(r["g"]) == g and r["split"] == "test"]
        bc_hi = [float(r["t2_bc_pct"]) for g in gs for r in seed_var if r["benchmark"] == b and r["row_type"] == "5seed_max" and int(r["g"]) == g and r["split"] == "test"]
        ax_bc.fill_between(gs, bc_lo, bc_hi, color=COLORS["random_frozen_seed1"], alpha=0.14, label="Random seeds 1-5 range")
        vc_lo = [float(r["t2_vc_pct"]) for g in gs for r in seed_var if r["benchmark"] == b and r["row_type"] == "5seed_min" and int(r["g"]) == g and r["split"] == "test"]
        vc_hi = [float(r["t2_vc_pct"]) for g in gs for r in seed_var if r["benchmark"] == b and r["row_type"] == "5seed_max" and int(r["g"]) == g and r["split"] == "test"]
        ax_vc.fill_between(gs, vc_lo, vc_hi, color=COLORS["random_frozen_seed1"], alpha=0.14)

        ax_bc.set_title(f"{b.upper()} — Held-Out T2 BC%", fontweight="bold", fontsize=10.5)
        ax_vc.set_title(f"{b.upper()} — Held-Out T2 VC%", fontweight="bold", fontsize=10.5)
        ax_vc.set_xlabel("Locked Gates (G)")
        for ax in (ax_bc, ax_vc):
            ax.set_xticks(gs)
            ax.grid(True, ls="--", alpha=0.35)
    axes[0, 0].set_ylabel("Bit Corruption (%)")
    axes[1, 0].set_ylabel("Vector Corruption (%)")
    axes[0, 0].legend(fontsize=7.5, loc="lower right")
    fig.suptitle("Held-Out Test T2 Fault Response Across C432, C880, and C1908 (N = 5,000)", fontsize=12.5, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.95])
    fig.savefig(FIG_DIR / "all_benchmarks_t2_fault_response.png")
    plt.close(fig)

    # Fig 2: Held-out T3 Mean BC% and T4 Fixed-Pattern BC% across all 3 benchmarks (2x3)
    fig, axes = plt.subplots(2, 3, figsize=(14, 7.8), dpi=160)
    for col_idx, b in enumerate(benchmarks):
        ax_t3 = axes[0, col_idx]
        ax_t4 = axes[1, col_idx]
        for m in methods:
            ax_t3.plot(gs, [mval(b, m, g, "test", "t3_mean_bc_pct") for g in gs], marker=MARKERS[m], color=COLORS[m], lw=2, label=METHOD_LABELS[m])
            ax_t4.plot(gs, [mval(b, m, g, "test", "t4_bc_pct") for g in gs], marker=MARKERS[m], color=COLORS[m], lw=2, label=METHOD_LABELS[m])
        ax_t3.set_title(f"{b.upper()} — Held-Out T3 Single-Fault Mean BC%", fontweight="bold", fontsize=10)
        ax_t4.set_title(f"{b.upper()} — Held-Out T4 Fixed-Pattern BC%", fontweight="bold", fontsize=10)
        ax_t4.set_xlabel("Locked Gates (G)")
        for ax in (ax_t3, ax_t4):
            ax.set_xticks(gs)
            ax.grid(True, ls="--", alpha=0.35)
    axes[0, 0].set_ylabel("T3 Mean BC (%)")
    axes[1, 0].set_ylabel("T4 BC (%)")
    axes[0, 0].legend(fontsize=8)
    fig.suptitle("Single-Fault (T3) and Fixed-Pattern (T4) Trade-Offs Across All Benchmarks", fontsize=12.5, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.95])
    fig.savefig(FIG_DIR / "all_benchmarks_t3_t4_tradeoffs.png")
    plt.close(fig)

    # Fig 3: Generalization Gap |Train - Test| & Test 5-Subset Std Dev across all 3 benchmarks (2x3)
    fig, axes = plt.subplots(2, 3, figsize=(14, 7.8), dpi=160)
    x = np.arange(len(gs))
    w = 0.25
    for col_idx, b in enumerate(benchmarks):
        ax_g = axes[0, col_idx]
        ax_s = axes[1, col_idx]
        for idx, m in enumerate(methods):
            gaps = [float(r["abs_gap_train_test"]) for g in gs for r in gen if r["benchmark"] == b and r["method"] == m and int(r["g"]) == g and r["metric"] == "t2_bc_pct"]
            stds = [mval(b, m, g, "test", "t2_bc_subset5_std_pct") for g in gs]
            ax_g.bar(x + (idx - 1) * w, gaps, width=w, color=COLORS[m], label=METHOD_LABELS[m])
            ax_s.bar(x + (idx - 1) * w, stds, width=w, color=COLORS[m], label=METHOD_LABELS[m])
        ax_g.set_title(f"{b.upper()} — |Train - Test| Gap (T2 BC%)", fontweight="bold", fontsize=10)
        ax_s.set_title(f"{b.upper()} — Test 5-Subset Std Dev (T2 BC%)", fontweight="bold", fontsize=10)
        ax_s.set_xlabel("Locked Gates (G)")
        for ax in (ax_g, ax_s):
            ax.set_xticks(x, [str(g) for g in gs])
            ax.grid(True, axis="y", ls="--", alpha=0.35)
    axes[0, 0].set_ylabel("Abs Gap (pp)")
    axes[1, 0].set_ylabel("Subset Std Dev (pp)")
    axes[0, 0].legend(fontsize=7.5)
    fig.suptitle("Generalization Gap and Input-Subset Dispersion Across Benchmarks", fontsize=12.5, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.95])
    fig.savefig(FIG_DIR / "all_benchmarks_generalization_stability.png")
    plt.close(fig)

    # Fig 4: Generic Yosys Synthesis Logic-Cell Overhead (%) for _open and _activity_fixture across benchmarks
    fig, axes = plt.subplots(2, 3, figsize=(14, 7.8), dpi=160)
    for col_idx, b in enumerate(benchmarks):
        ax_o = axes[0, col_idx]
        ax_f = axes[1, col_idx]
        for idx, m in enumerate(methods):
            ovh_o = [float(r["logic_overhead_pct"]) for g in gs for r in yosys if r["benchmark"] == b and r["method"] == m and int(r["g"]) == g and r["circuit_role"] == "open_locked_external_keys"]
            ovh_f = [float(r["logic_overhead_pct"]) for g in gs for r in yosys if r["benchmark"] == b and r["method"] == m and int(r["g"]) == g and r["circuit_role"] == "parameterized_full_hardware"]
            ax_o.bar(x + (idx - 1) * w, ovh_o, width=w, color=COLORS[m], label=METHOD_LABELS[m])
            ax_f.bar(x + (idx - 1) * w, ovh_f, width=w, color=COLORS[m], label=METHOD_LABELS[m])
        ax_o.set_title(f"{b.upper()} — _open Logic Overhead %", fontweight="bold", fontsize=10)
        ax_f.set_title(f"{b.upper()} — _activity_fixture Overhead %", fontweight="bold", fontsize=10)
        ax_f.set_xlabel("Locked Gates (G)")
        for ax in (ax_o, ax_f):
            ax.set_xticks(x, [str(g) for g in gs])
            ax.grid(True, axis="y", ls="--", alpha=0.35)
    axes[0, 0].set_ylabel("Overhead vs _orig (%)")
    axes[1, 0].set_ylabel("Overhead vs _orig (%)")
    axes[0, 0].legend(fontsize=7.5)
    fig.suptitle("Generic Yosys Net Logic-Cell Overhead ($scopeinfo excluded) Across Benchmarks", fontsize=12.5, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.95])
    fig.savefig(FIG_DIR / "all_benchmarks_yosys_overhead.png")
    plt.close(fig)

    print("Generated 4 Task N figures under", FIG_DIR.relative_to(ROOT).as_posix())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
