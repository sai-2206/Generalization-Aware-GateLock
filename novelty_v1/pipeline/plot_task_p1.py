#!/usr/bin/env python3
"""Part B: Regenerate 8 corrected IEEE-ready figures (300 dpi PNG + PDF + SVG) from verified data."""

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
FIG_DIR = ROOT / "results" / "task_p1_publication_readiness" / "figures"

METHODS = ["random_frozen_seed1", "greedy_ref", "gen_aware"]
LABELS = {
    "random_frozen_seed1": "Random (seed=1)",
    "greedy_ref": "Greedy Reference (T2 BC)",
    "gen_aware": "Proposed (Gen-Aware, λ=5.0, α=1.0)",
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
ORIG_CELLS = {"c432": 122, "c880": 257, "c1908": 205}
TOP_RANGE = {"c432": "122-123", "c880": "254-257", "c1908": "202-207"}
GS = [8, 16, 32, 64]

plt.rcParams.update(
    {
        "font.family": "sans-serif",
        "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.labelsize": 9.5,
        "legend.fontsize": 8.5,
        "xtick.labelsize": 8.8,
        "ytick.labelsize": 8.8,
        "figure.facecolor": "white",
        "axes.facecolor": "white",
        "savefig.facecolor": "white",
        "svg.fonttype": "none",
        "pdf.fonttype": 42,
    }
)


def _read(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def _save(fig: plt.Figure, stem: str) -> list[str]:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    files = []
    for ext in ("png", "pdf", "svg"):
        out = FIG_DIR / f"{stem}.{ext}"
        kwargs = {"dpi": 300} if ext == "png" else {}
        fig.savefig(out, facecolor="white", bbox_inches="tight", **kwargs)
        files.append(out.name)
    plt.close(fig)
    return files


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

    written: list[str] = []
    x = np.arange(len(GS))
    w = 0.25

    # Fig 1: T2 Bit Corruption (common vertical scale 0-105%, explicit observed range band)
    fig, axes = plt.subplots(1, 3, figsize=(13.8, 4.5), sharey=True)
    for ax, b in zip(axes, BENCHMARKS):
        for m in METHODS:
            ax.plot(GS, [mval(b, m, g, "test", "t2_bc_pct") for g in GS], marker=MARKERS[m], color=COLORS[m], lw=2.0, label=LABELS[m])
        ax.fill_between(
            GS,
            svals(b, "5seed_min", "t2_bc_pct"),
            svals(b, "5seed_max", "t2_bc_pct"),
            color=COLORS["random_frozen_seed1"],
            alpha=0.16,
            label="Observed 5-seed random range [min, max] (not CI)",
        )
        ax.set_title(BENCH_TITLES[b], fontweight="bold", pad=8)
        ax.set_xlabel("Locked Gates (G)")
        ax.set_xticks(GS)
        ax.set_ylim(0, 105)
        ax.grid(True, ls="--", alpha=0.35)
    axes[0].set_ylabel("Held-Out Test T2 Bit Corruption (%)")
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", bbox_to_anchor=(0.5, 0.93), ncol=2, frameon=True)
    fig.suptitle("Held-Out Test T2 Bit Corruption Comparison (Common 0-105% Scale, N = 5,000)", fontweight="bold", fontsize=12, y=0.99)
    fig.subplots_adjust(top=0.73, bottom=0.14, left=0.06, right=0.98, wspace=0.10)
    written.extend(_save(fig, "fig01_t2_bit_corruption"))

    # Fig 2: T2 Vector Corruption (common 0-105% origin scale so saturation is unexaggerated)
    fig, axes = plt.subplots(1, 3, figsize=(13.8, 4.5), sharey=True)
    for ax, b in zip(axes, BENCHMARKS):
        for m in METHODS:
            ax.plot(GS, [mval(b, m, g, "test", "t2_vc_pct") for g in GS], marker=MARKERS[m], color=COLORS[m], lw=2.0, label=LABELS[m])
        ax.fill_between(
            GS,
            svals(b, "5seed_min", "t2_vc_pct"),
            svals(b, "5seed_max", "t2_vc_pct"),
            color=COLORS["random_frozen_seed1"],
            alpha=0.16,
            label="Observed 5-seed random range [min, max] (not CI)",
        )
        ax.set_title(BENCH_TITLES[b], fontweight="bold", pad=8)
        ax.set_xlabel("Locked Gates (G)")
        ax.set_xticks(GS)
        ax.set_ylim(0, 106)
        ax.grid(True, ls="--", alpha=0.35)
    axes[0].set_ylabel("Held-Out Test T2 Vector Corruption (%)")
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", bbox_to_anchor=(0.5, 0.93), ncol=2, frameon=True)
    fig.suptitle("Held-Out Test T2 Vector Corruption Comparison (Zero-Origin Scale, N = 5,000)", fontweight="bold", fontsize=12, y=0.99)
    fig.subplots_adjust(top=0.73, bottom=0.14, left=0.06, right=0.98, wspace=0.10)
    written.extend(_save(fig, "fig02_t2_vector_corruption"))

    # Fig 3: Held-Out 5-Subset Variability (legend outside, common 0-0.80 pp scale)
    fig, axes = plt.subplots(1, 3, figsize=(13.8, 4.5), sharey=True)
    for ax, b in zip(axes, BENCHMARKS):
        for idx, m in enumerate(METHODS):
            vals = [mval(b, m, g, "test", "t2_bc_subset5_std_pct") for g in GS]
            ax.bar(x + (idx - 1) * w, vals, width=w, color=COLORS[m], label=LABELS[m])
        ax.set_title(BENCH_TITLES[b], fontweight="bold", pad=8)
        ax.set_xlabel("Locked Gates (G)")
        ax.set_xticks(x, [str(g) for g in GS])
        ax.set_ylim(0, 0.80)
        ax.grid(True, axis="y", ls="--", alpha=0.35)
    axes[0].set_ylabel("5-Subset Pop. Std Dev on T2 BC (pp)")
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", bbox_to_anchor=(0.5, 0.92), ncol=3, frameon=True)
    fig.suptitle("Held-Out Test Variability Across 5 Disjoint 1,000-Vector Subsets (Lower is Better)", fontweight="bold", fontsize=12, y=0.99)
    fig.subplots_adjust(top=0.77, bottom=0.14, left=0.06, right=0.98, wspace=0.10)
    written.extend(_save(fig, "fig03_held_out_subset_variability"))

    # Fig 4: Train-to-Test Generalization Gap |Train - Test| (legend outside, common 0-1.40 pp scale)
    fig, axes = plt.subplots(1, 3, figsize=(13.8, 4.5), sharey=True)
    for ax, b in zip(axes, BENCHMARKS):
        for idx, m in enumerate(METHODS):
            gaps = [
                float(r["abs_gap_train_test"])
                for g in GS
                for r in gen
                if r["benchmark"] == b and r["method"] == m and int(r["g"]) == g and r["metric"] == "t2_bc_pct"
            ]
            ax.bar(x + (idx - 1) * w, gaps, width=w, color=COLORS[m], label=LABELS[m])
        ax.set_title(BENCH_TITLES[b], fontweight="bold", pad=8)
        ax.set_xlabel("Locked Gates (G)")
        ax.set_xticks(x, [str(g) for g in GS])
        ax.set_ylim(0, 1.40)
        ax.grid(True, axis="y", ls="--", alpha=0.35)
    axes[0].set_ylabel("|Train - Test| Gap on T2 BC (percentage points, pp)")
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", bbox_to_anchor=(0.5, 0.92), ncol=3, frameon=True)
    fig.suptitle("Absolute Train-to-Test Generalization Gap on T2 BC% (Lower Gap is Better)", fontweight="bold", fontsize=12, y=0.99)
    fig.subplots_adjust(top=0.77, bottom=0.14, left=0.07, right=0.98, wspace=0.10)
    written.extend(_save(fig, "fig04_generalization_gap"))

    # Fig 5: T3 Single-Fault Mean BC% vs T4 Seeded Random Pattern BC% (common scale per row)
    fig, axes = plt.subplots(2, 3, figsize=(13.8, 8.0), sharey="row")
    for cidx, b in enumerate(BENCHMARKS):
        ax3, ax4 = axes[0, cidx], axes[1, cidx]
        for m in METHODS:
            ax3.plot(GS, [mval(b, m, g, "test", "t3_mean_bc_pct") for g in GS], marker=MARKERS[m], color=COLORS[m], lw=2.0, label=LABELS[m])
            ax4.plot(GS, [mval(b, m, g, "test", "t4_bc_pct") for g in GS], marker=MARKERS[m], color=COLORS[m], lw=2.0, label=LABELS[m])
        ax3.set_title(f"{BENCH_TITLES[b]}: T3 Mean Single-Fault", fontweight="bold", pad=6)
        ax4.set_title(f"{BENCH_TITLES[b]}: T4 Seeded Fixed Pattern", fontweight="bold", pad=6)
        ax4.set_xlabel("Locked Gates (G)")
        ax3.set_ylim(0, 14.5)
        ax4.set_ylim(0, 60.0)
        for ax in (ax3, ax4):
            ax.set_xticks(GS)
            ax.grid(True, ls="--", alpha=0.35)
    axes[0, 0].set_ylabel("Mean Over G Single-Gate Faults (BC%)")
    axes[1, 0].set_ylabel("Single Seeded Random Pattern (BC%)")
    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", bbox_to_anchor=(0.5, 0.94), ncol=3, frameon=True)
    fig.suptitle("Held-Out Test T3 (Mean Single-Fault) vs. T4 (One Seeded Random Key) Results", fontweight="bold", fontsize=12, y=0.985)
    fig.subplots_adjust(top=0.84, bottom=0.08, left=0.06, right=0.98, hspace=0.34, wspace=0.10)
    written.extend(_save(fig, "fig05_t3_t4_comparison"))

    # Fig 6: Random-seed variability (descriptive mean +- sample std vs deterministic selectors; document Python-only seed3/G16)
    fig, axes = plt.subplots(1, 3, figsize=(13.8, 4.7), sharey=True)
    for ax, b in zip(axes, BENCHMARKS):
        means = svals(b, "5seed_mean", "t2_bc_pct")
        stds = svals(b, "5seed_std", "t2_bc_pct")
        ax.errorbar(GS, means, yerr=stds, fmt="o-", color=COLORS["random_frozen_seed1"], capsize=4, lw=2.0, label="Random seeds 1-5 (descriptive mean ± sample std)")
        for s in (1, 2, 3, 4, 5):
            ys = [float(r["t2_bc_pct"]) for g in GS for r in seed_var if r["benchmark"] == b and r["row_type"] == "per_seed" and r["seed"] == str(s) and int(r["g"]) == g and r["split"] == "test"]
            ax.scatter(GS, ys, color="#7AA1C7", s=22, alpha=0.85, zorder=3)
        for m in ("greedy_ref", "gen_aware"):
            ax.plot(GS, [mval(b, m, g, "test", "t2_bc_pct") for g in GS], marker=MARKERS[m], color=COLORS[m], lw=2.2, label=LABELS[m])
        if b == "c432":
            ax.annotate(
                "Note: seed 3, G=16 held-out\nRTL failed; metric is Python-only",
                xy=(16, 30.24),
                xytext=(24, 14),
                fontsize=7.8,
                bbox=dict(boxstyle="round,pad=0.3", fc="#FFF8E7", ec="#B8860B", lw=0.8),
                arrowprops=dict(arrowstyle="->", color="#8B6914", lw=0.9),
            )
        ax.set_title(BENCH_TITLES[b], fontweight="bold", pad=8)
        ax.set_xlabel("Locked Gates (G)")
        ax.set_xticks(GS)
        ax.set_ylim(0, 105)
        ax.grid(True, ls="--", alpha=0.35)
    axes[0].set_ylabel("Held-Out Test T2 Bit Corruption (%)")
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", bbox_to_anchor=(0.5, 0.92), ncol=2, frameon=True)
    fig.suptitle("Random-Seed Variability (Seeds 1-5, Descriptive Mean ± Std) vs. Deterministic Selectors", fontweight="bold", fontsize=12, y=0.99)
    fig.subplots_adjust(top=0.73, bottom=0.14, left=0.06, right=0.98, wspace=0.10)
    written.extend(_save(fig, "fig06_random_seed_variability"))

    # Fig 7: Generic Yosys net logic-cell counts (_orig per-benchmark annotated line + _open + _activity_fixture separated)
    fig, axes = plt.subplots(2, 3, figsize=(13.8, 8.2), sharey=True)
    for cidx, b in enumerate(BENCHMARKS):
        axo, axf = axes[0, cidx], axes[1, cidx]
        orig_c = ORIG_CELLS[b]
        for idx, m in enumerate(METHODS):
            co = [int(r["logic_cells"]) for g in GS for r in yos if r["benchmark"] == b and r["method"] == m and int(r["g"]) == g and r["circuit_role"] == "open_locked_external_keys"]
            cf = [int(r["logic_cells"]) for g in GS for r in yos if r["benchmark"] == b and r["method"] == m and int(r["g"]) == g and r["circuit_role"] == "parameterized_full_hardware"]
            axo.bar(x + (idx - 1) * w, co, width=w, color=COLORS[m], label=LABELS[m])
            axf.bar(x + (idx - 1) * w, cf, width=w, color=COLORS[m], label=LABELS[m])
        for ax, role_lbl in (
            (axo, f"{BENCH_TITLES[b]} — Open (_open)"),
            (axf, f"{BENCH_TITLES[b]} — Fixture (_activity_fixture)"),
        ):
            ax.axhline(orig_c, color="black", ls=":", lw=1.4, label="Original _orig cells (value annotated per panel)")
            ax.annotate(
                f"Original _orig = {orig_c} cells (_top: {TOP_RANGE[b]})",
                xy=(-0.38, orig_c),
                xycoords="data",
                xytext=(0.03, 0.88),
                textcoords="axes fraction",
                fontsize=7.6,
                fontweight="bold",
                color="#222222",
                bbox=dict(boxstyle="round,pad=0.22", fc="white", ec="#BBBBBB", alpha=0.95),
                arrowprops=dict(arrowstyle="->", color="#444444", lw=0.9, ls=":"),
            )
            ax.set_title(role_lbl, fontweight="bold", pad=6)
            ax.set_xticks(x, [str(g) for g in GS])
            ax.set_ylim(0, 590)
            ax.grid(True, axis="y", ls="--", alpha=0.35)
        axf.set_xlabel("Locked Gates (G)")
    axes[0, 0].set_ylabel("Net Yosys Logic Cells ($scopeinfo excl.)")
    axes[1, 0].set_ylabel("Net Yosys Logic Cells ($scopeinfo excl.)")
    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", bbox_to_anchor=(0.5, 0.94), ncol=2, frameon=True)
    fig.suptitle("Generic Yosys Net Logic-Cell Counts ($scopeinfo Metadata Excluded)", fontweight="bold", fontsize=12, y=0.985)
    fig.subplots_adjust(top=0.81, bottom=0.08, left=0.06, right=0.98, hspace=0.36, wspace=0.10)
    written.extend(_save(fig, "fig07_yosys_logic_cells"))

    # Fig 8: Generic Yosys relative logic-cell overhead (%) — short clean headings, high spacing, shared y-scale
    fig, axes = plt.subplots(2, 3, figsize=(13.8, 8.2), sharey=True)
    for cidx, b in enumerate(BENCHMARKS):
        axo, axf = axes[0, cidx], axes[1, cidx]
        for idx, m in enumerate(METHODS):
            oo = [float(r["logic_overhead_pct"]) for g in GS for r in yos if r["benchmark"] == b and r["method"] == m and int(r["g"]) == g and r["circuit_role"] == "open_locked_external_keys"]
            of = [float(r["logic_overhead_pct"]) for g in GS for r in yos if r["benchmark"] == b and r["method"] == m and int(r["g"]) == g and r["circuit_role"] == "parameterized_full_hardware"]
            axo.bar(x + (idx - 1) * w, oo, width=w, color=COLORS[m], label=LABELS[m])
            axf.bar(x + (idx - 1) * w, of, width=w, color=COLORS[m], label=LABELS[m])
        axo.set_title(f"{b.upper()} — Open Circuit (_open)", fontweight="bold", pad=8)
        axf.set_title(f"{b.upper()} — Eval Fixture (_activity_fixture)", fontweight="bold", pad=8)
        axf.set_xlabel("Locked Gates (G)")
        for ax in (axo, axf):
            ax.set_xticks(x, [str(g) for g in GS])
            ax.set_ylim(0, 200)
            ax.grid(True, axis="y", ls="--", alpha=0.35)
    axes[0, 0].set_ylabel("Open Logic Overhead vs. _orig (%)")
    axes[1, 0].set_ylabel("Fixture Logic Overhead vs. _orig (%)")
    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", bbox_to_anchor=(0.5, 0.93), ncol=3, frameon=True)
    fig.suptitle("Generic Yosys Logic-Cell Overhead Relative to Unlocked Original Circuit (%)", fontweight="bold", fontsize=12, y=0.985)
    fig.subplots_adjust(top=0.83, bottom=0.08, left=0.06, right=0.98, hspace=0.40, wspace=0.12)
    written.extend(_save(fig, "fig08_yosys_resource_overhead"))

    print(f"Generated {len(written)} corrected figures ({len(written)//3} sets x PNG/PDF/SVG)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
