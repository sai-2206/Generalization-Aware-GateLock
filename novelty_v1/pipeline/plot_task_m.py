#!/usr/bin/env python3
"""Generate publication-quality comparative graphs strictly from verified Task M CSVs."""

from __future__ import annotations

import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
TASK_M_DIR = ROOT / "results" / "task_m_c432_comparison"
FIG_DIR = TASK_M_DIR / "figures"

METHOD_LABELS = {
    "random_frozen_seed1": "Random (seed=1)",
    "greedy_ref": "Greedy Reference (T2 BC)",
    "gen_aware": "Generalization-Aware (Proposed)",
}
COLORS = {
    "random_frozen_seed1": "#4C72B0",
    "greedy_ref": "#DD8452",
    "gen_aware": "#55A868",
}
MARKERS = {
    "random_frozen_seed1": "o",
    "greedy_ref": "s",
    "gen_aware": "^",
}


def _read_csv(name: str) -> list[dict]:
    with (TASK_M_DIR / name).open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def main() -> int:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    comp = _read_csv("comparative_metrics.csv")
    gen = _read_csv("generalization_summary.csv")
    yosys = _read_csv("yosys_resource_summary.csv")
    seed_var = _read_csv("random_seed_variability.csv")

    gs = [8, 16, 32, 64]
    methods = ["random_frozen_seed1", "greedy_ref", "gen_aware"]

    # Helper to lookup metric
    def m_val(method: str, g: int, split: str, col: str) -> float:
        for r in comp:
            if r["method"] == method and int(r["g"]) == g and r["split"] == split:
                return float(r[col])
        raise KeyError((method, g, split, col))

    # Figure 1: Held-out test fault-response comparison (T2 BC%, T2 VC%, T4 BC%, PO Norm Entropy)
    fig, axes = plt.subplots(2, 2, figsize=(11, 8), dpi=160)
    panels = [
        ("t2_bc_pct", "Held-Out Test: T2 Bit Corruption (BC%)"),
        ("t2_vc_pct", "Held-Out Test: T2 Vector Corruption (VC%)"),
        ("t4_bc_pct", "Held-Out Test: T4 Fixed-Pattern BC%"),
        ("t2_po_norm_entropy", "Held-Out Test: Primary-Output Normalized Entropy"),
    ]
    for ax, (col, title) in zip(axes.flat, panels):
        for m in methods:
            ys = [m_val(m, g, "test", col) for g in gs]
            ax.plot(gs, ys, marker=MARKERS[m], color=COLORS[m], linewidth=2, label=METHOD_LABELS[m])
        # Overlay 5-seed random envelope if applicable
        if col in ("t2_bc_pct", "t2_vc_pct", "t4_bc_pct", "t2_po_norm_entropy"):
            mins = [float(r[col]) for g in gs for r in seed_var if r["row_type"] == "5seed_min" and int(r["g"]) == g and r["split"] == "test"]
            maxs = [float(r[col]) for g in gs for r in seed_var if r["row_type"] == "5seed_max" and int(r["g"]) == g and r["split"] == "test"]
            ax.fill_between(gs, mins, maxs, color=COLORS["random_frozen_seed1"], alpha=0.14, label="Random seeds 1-5 range")
        ax.set_title(title, fontsize=10, fontweight="bold")
        ax.set_xlabel("Locked Gates (G)")
        ax.set_xticks(gs)
        ax.grid(True, linestyle="--", alpha=0.35)
    axes[0, 0].legend(fontsize=8, loc="lower right")
    fig.suptitle("C432 Held-Out Test Fault-Response Comparison (N = 5,000)", fontsize=12, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    fig.savefig(FIG_DIR / "c432_held_out_fault_response.png")
    plt.close(fig)

    # Figure 2: Generalization Gap |Train - Test| and 5-Subset Standard Deviation
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5), dpi=160)
    x = np.arange(len(gs))
    w = 0.25
    for idx, m in enumerate(methods):
        gaps_t2bc = [
            float(r["abs_gap_train_test"])
            for g in gs
            for r in gen
            if r["method"] == m and int(r["g"]) == g and r["metric"] == "t2_bc_pct"
        ]
        ax1.bar(x + (idx - 1) * w, gaps_t2bc, width=w, color=COLORS[m], label=METHOD_LABELS[m])

        sub_stds = [m_val(m, g, "test", "t2_bc_subset5_std_pct") for g in gs]
        ax2.bar(x + (idx - 1) * w, sub_stds, width=w, color=COLORS[m], label=METHOD_LABELS[m])

    ax1.set_title("|Train - Test| Gap on T2 BC% (pp)", fontsize=10, fontweight="bold")
    ax1.set_xticks(x, [str(g) for g in gs])
    ax1.set_xlabel("Locked Gates (G)")
    ax1.set_ylabel("Absolute Gap (percentage points)")
    ax1.grid(True, axis="y", linestyle="--", alpha=0.35)
    ax1.legend(fontsize=8)

    ax2.set_title("5-Subset Std Dev of T2 BC% on Held-Out Test (pp)", fontsize=10, fontweight="bold")
    ax2.set_xticks(x, [str(g) for g in gs])
    ax2.set_xlabel("Locked Gates (G)")
    ax2.set_ylabel("Std Dev Across 5 Subsets (1,000 vecs each)")
    ax2.grid(True, axis="y", linestyle="--", alpha=0.35)
    fig.suptitle("C432 Generalization Stability Across Splits and Input Subsets", fontsize=12, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.94])
    fig.savefig(FIG_DIR / "c432_generalization_stability.png")
    plt.close(fig)

    # Figure 3: Yosys Generic Logic Cells (Open vs Activity Fixture vs Activated Top)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.5), dpi=160)
    orig_cells = [int(r["logic_cells"]) for r in yosys if int(r["g"]) == 0][0]
    for idx, m in enumerate(methods):
        open_cells = [
            int(r["logic_cells"])
            for g in gs
            for r in yosys
            if r["method"] == m and int(r["g"]) == g and r["circuit_role"] == "open_locked_external_keys"
        ]
        fix_cells = [
            int(r["logic_cells"])
            for g in gs
            for r in yosys
            if r["method"] == m and int(r["g"]) == g and r["circuit_role"] == "parameterized_full_hardware"
        ]
        ax1.bar(x + (idx - 1) * w, open_cells, width=w, color=COLORS[m], label=METHOD_LABELS[m])
        ax2.bar(x + (idx - 1) * w, fix_cells, width=w, color=COLORS[m], label=METHOD_LABELS[m])

    for ax, title in (
        (ax1, "Open Netlist (_open, Unconstrained External Keys)"),
        (ax2, "Activity Fixture (_activity_fixture, Locked Gates + Key LUTs)"),
    ):
        ax.axhline(orig_cells, color="black", linestyle=":", linewidth=1.3, label=f"c432_orig ({orig_cells} cells)")
        ax.set_title(title, fontsize=9.5, fontweight="bold")
        ax.set_xticks(x, [str(g) for g in gs])
        ax.set_xlabel("Locked Gates (G)")
        ax.set_ylabel("Net Yosys Logic Cells ($scopeinfo excluded)")
        ax.grid(True, axis="y", linestyle="--", alpha=0.35)
        ax.legend(fontsize=7.5)
    fig.suptitle("C432 Generic Yosys Synthesis Logic-Cell Comparison", fontsize=12, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.94])
    fig.savefig(FIG_DIR / "c432_yosys_resource_comparison.png")
    plt.close(fig)

    # Figure 4: Secondary Random Seed Variability (Seeds 1..5 vs Greedy vs Gen-Aware on Held-Out Test)
    fig, ax = plt.subplots(figsize=(8.5, 4.8), dpi=160)
    means = [float(r["t2_bc_pct"]) for g in gs for r in seed_var if r["row_type"] == "5seed_mean" and int(r["g"]) == g and r["split"] == "test"]
    stds = [float(r["t2_bc_pct"]) for g in gs for r in seed_var if r["row_type"] == "5seed_std" and int(r["g"]) == g and r["split"] == "test"]
    ax.errorbar(gs, means, yerr=stds, fmt="o-", color=COLORS["random_frozen_seed1"], capsize=4, linewidth=2, label="Random seeds 1-5 (mean ± std)")
    for s in (1, 2, 3, 4, 5):
        ys = [float(r["t2_bc_pct"]) for g in gs for r in seed_var if r["row_type"] == "per_seed" and r["seed"] == str(s) and int(r["g"]) == g and r["split"] == "test"]
        ax.scatter(gs, ys, color="#7A94C9", s=22, alpha=0.75)
    for m in ("greedy_ref", "gen_aware"):
        ys = [m_val(m, g, "test", "t2_bc_pct") for g in gs]
        ax.plot(gs, ys, marker=MARKERS[m], color=COLORS[m], linewidth=2.2, label=METHOD_LABELS[m])
    ax.set_title("C432 Held-Out Test T2 BC%: Random Seed Variability vs Deterministic Selectors", fontsize=10.5, fontweight="bold")
    ax.set_xlabel("Locked Gates (G)")
    ax.set_ylabel("Held-Out Test T2 Bit Corruption (%)")
    ax.set_xticks(gs)
    ax.grid(True, linestyle="--", alpha=0.35)
    ax.legend(fontsize=8.5, loc="lower right")
    fig.tight_layout()
    fig.savefig(FIG_DIR / "c432_random_seed_variability.png")
    plt.close(fig)

    print("Generated 4 comparative figures under", FIG_DIR.relative_to(ROOT).as_posix())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
