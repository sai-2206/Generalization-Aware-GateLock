#!/usr/bin/env python3
"""Assemble consolidated TASK_L_REVIEW_BUNDLE.txt from verified Task L artifacts."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TASK_L_DIR = ROOT / "results" / "task_l_novelty_pilot"

FILES = [
    ("pilot_summary.json", ROOT / "results" / "novelty_v1" / "c432_pilot" / "pilot_summary.json"),
    ("novelty_v1.json", ROOT / "novelty_v1" / "config" / "novelty_v1.json"),
    ("TASK_L_REPORT.md", TASK_L_DIR / "TASK_L_REPORT.md"),
    ("novelty_methodology_specification.md", TASK_L_DIR / "novelty_methodology_specification.md"),
    ("dataset_manifest.csv", TASK_L_DIR / "dataset_manifest.csv"),
    ("dataset_integrity.csv", TASK_L_DIR / "dataset_integrity.csv"),
    ("c432_random_baseline_metrics.csv", TASK_L_DIR / "c432_random_baseline_metrics.csv"),
    ("generalization_summary.csv", TASK_L_DIR / "generalization_summary.csv"),
    ("functional_verification_summary.csv", TASK_L_DIR / "functional_verification_summary.csv"),
    ("formal_verification_summary.csv", TASK_L_DIR / "formal_verification_summary.csv"),
    ("yosys_resource_summary.csv", TASK_L_DIR / "yosys_resource_summary.csv"),
    ("execution_runtime_summary.csv", TASK_L_DIR / "execution_runtime_summary.csv"),
]

parts = [
    "=" * 80,
    "TASK L REVIEW BUNDLE — GateLock Novelty Methodology & C432 Validation Pilot",
    "=" * 80,
    "",
]
for label, p in FILES:
    parts.append(f"\n{'#' * 80}\n# FILE: {label} ({p.relative_to(ROOT).as_posix()})\n{'#' * 80}\n")
    parts.append(p.read_text(encoding="utf-8"))

# Summarize baseline_integrity.csv concisely (full 136 rows live in baseline_integrity.csv)
bi_lines = (TASK_L_DIR / "baseline_integrity.csv").read_text(encoding="utf-8").splitlines()
pre_ok = sum(1 for ln in bi_lines[1:] if ln.startswith("pre_execution,") and ln.endswith(",MATCH"))
post_ok = sum(1 for ln in bi_lines[1:] if ln.startswith("post_execution,") and ln.endswith(",MATCH"))
parts.append(f"\n{'#' * 80}\n# SUMMARY: baseline_integrity.csv\n{'#' * 80}\n")
parts.append(f"Total rows: {len(bi_lines) - 1} | pre_execution MATCH: {pre_ok}/68 | post_execution MATCH: {post_ok}/68\n")

out = TASK_L_DIR / "TASK_L_REVIEW_BUNDLE.txt"
out.write_text("\n".join(parts), encoding="utf-8")
print(f"Wrote {out.relative_to(ROOT).as_posix()} ({out.stat().st_size} bytes)")
