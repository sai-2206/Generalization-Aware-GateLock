#!/usr/bin/env python3
"""Assemble consolidated TASK_N_REVIEW_BUNDLE.txt from verified Task N deliverables."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TASK_N_DIR = ROOT / "results" / "task_n_full_comparison"

FILES = [
    ("task_n_consolidated_summary.json", ROOT / "results" / "novelty_v1" / "task_n_consolidated_summary.json"),
    ("TASK_N_REPORT.md", TASK_N_DIR / "TASK_N_REPORT.md"),
    ("methodology_consistency_check.md", TASK_N_DIR / "methodology_consistency_check.md"),
    ("outstanding_issues.md", TASK_N_DIR / "outstanding_issues.md"),
    ("full_comparison_manifest.csv", TASK_N_DIR / "full_comparison_manifest.csv"),
    ("dataset_integrity.csv", TASK_N_DIR / "dataset_integrity.csv"),
    ("comparative_metrics.csv", TASK_N_DIR / "comparative_metrics.csv"),
    ("generalization_summary.csv", TASK_N_DIR / "generalization_summary.csv"),
    ("random_seed_variability.csv", TASK_N_DIR / "random_seed_variability.csv"),
    ("yosys_resource_summary.csv", TASK_N_DIR / "yosys_resource_summary.csv"),
    ("formal_verification_summary.csv", TASK_N_DIR / "formal_verification_summary.csv"),
    ("functional_verification_summary.csv", TASK_N_DIR / "functional_verification_summary.csv"),
]

parts = [
    "=" * 80,
    "TASK N REVIEW BUNDLE — Full Benchmark Comparative Evaluation (C432, C880, C1908)",
    "=" * 80,
    "",
]
for label, p in FILES:
    parts.append(f"\n{'#' * 80}\n# FILE: {label} ({p.relative_to(ROOT).as_posix()})\n{'#' * 80}\n")
    parts.append(p.read_text(encoding="utf-8"))

bi_lines = (TASK_N_DIR / "baseline_integrity.csv").read_text(encoding="utf-8").splitlines()
pre_ok = sum(1 for ln in bi_lines[1:] if ln.startswith("pre_execution,") and ln.endswith(",MATCH"))
post_ok = sum(1 for ln in bi_lines[1:] if ln.startswith("post_execution,") and ln.endswith(",MATCH"))
parts.append(f"\n{'#' * 80}\n# SUMMARY: baseline_integrity.csv & execution_runtime_summary.csv\n{'#' * 80}\n")
parts.append(f"baseline_integrity.csv: {len(bi_lines) - 1} rows | pre={pre_ok}/68 MATCH | post={post_ok}/68 MATCH")
rt_lines = (TASK_N_DIR / "execution_runtime_summary.csv").read_text(encoding="utf-8").splitlines()
parts.append(f"execution_runtime_summary.csv: {len(rt_lines) - 1} runtime telemetry entries\n")

figs = sorted((TASK_N_DIR / "figures").glob("*.png"))
parts.append(f"\n{'#' * 80}\n# FIGURES ({len(figs)})\n{'#' * 80}\n")
for f in figs:
    parts.append(f"- {f.relative_to(ROOT).as_posix()} ({f.stat().st_size} bytes)")

out = TASK_N_DIR / "TASK_N_REVIEW_BUNDLE.txt"
out.write_text("\n".join(parts) + "\n", encoding="utf-8")
print(f"Wrote {out.relative_to(ROOT).as_posix()} ({out.stat().st_size} bytes)")
