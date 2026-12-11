#!/usr/bin/env python3
"""Assemble consolidated TASK_M_REVIEW_BUNDLE.txt from verified Task M deliverables."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TASK_M_DIR = ROOT / "results" / "task_m_c432_comparison"

FILES = [
    ("task_m_summary.json", ROOT / "results" / "novelty_v1" / "c432_task_m" / "task_m_summary.json"),
    ("tune.log", ROOT / "results" / "novelty_v1" / "c432_tuning" / "tune.log"),
    ("TASK_M_REPORT.md", TASK_M_DIR / "TASK_M_REPORT.md"),
    ("finalized_methodology.md", TASK_M_DIR / "finalized_methodology.md"),
    ("comparison_configuration_manifest.csv", TASK_M_DIR / "comparison_configuration_manifest.csv"),
    ("dataset_integrity.csv", TASK_M_DIR / "dataset_integrity.csv"),
    ("comparative_metrics.csv", TASK_M_DIR / "comparative_metrics.csv"),
    ("generalization_summary.csv", TASK_M_DIR / "generalization_summary.csv"),
    ("random_seed_variability.csv", TASK_M_DIR / "random_seed_variability.csv"),
    ("functional_verification_summary.csv", TASK_M_DIR / "functional_verification_summary.csv"),
    ("formal_verification_summary.csv", TASK_M_DIR / "formal_verification_summary.csv"),
    ("yosys_resource_summary.csv", TASK_M_DIR / "yosys_resource_summary.csv"),
    ("execution_runtime_summary.csv", TASK_M_DIR / "execution_runtime_summary.csv"),
]

parts = [
    "=" * 80,
    "TASK M REVIEW BUNDLE — C432 Comparative Methodology Implementation & Evaluation",
    "=" * 80,
    "",
]
for label, p in FILES:
    parts.append(f"\n{'#' * 80}\n# FILE: {label} ({p.relative_to(ROOT).as_posix()})\n{'#' * 80}\n")
    parts.append(p.read_text(encoding="utf-8"))

bi_lines = (TASK_M_DIR / "baseline_integrity.csv").read_text(encoding="utf-8").splitlines()
pre_ok = sum(1 for ln in bi_lines[1:] if ln.startswith("pre_execution,") and ln.endswith(",MATCH"))
post_ok = sum(1 for ln in bi_lines[1:] if ln.startswith("post_execution,") and ln.endswith(",MATCH"))
parts.append(f"\n{'#' * 80}\n# SUMMARY: baseline_integrity.csv\n{'#' * 80}\n")
parts.append(f"Total rows: {len(bi_lines) - 1} | pre_execution MATCH: {pre_ok}/68 | post_execution MATCH: {post_ok}/68\n")

figs = sorted((TASK_M_DIR / "figures").glob("*.png"))
parts.append(f"\n{'#' * 80}\n# FIGURES ({len(figs)})\n{'#' * 80}\n")
for f in figs:
    parts.append(f"- {f.relative_to(ROOT).as_posix()} ({f.stat().st_size} bytes)")

out = TASK_M_DIR / "TASK_M_REVIEW_BUNDLE.txt"
out.write_text("\n".join(parts) + "\n", encoding="utf-8")
print(f"Wrote {out.relative_to(ROOT).as_posix()} ({out.stat().st_size} bytes)")
