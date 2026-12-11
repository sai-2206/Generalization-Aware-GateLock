#!/usr/bin/env python3
"""Generate final_artifact_manifest.csv, TASK_O_REVIEW_BUNDLE.txt, and final baseline check."""

from __future__ import annotations

import csv
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "novelty_v1" / "pipeline"))

import check_baseline_freeze as freeze_mod  # noqa: E402

TASK_O_DIR = ROOT / "results" / "task_o_final_closure"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    # 1. Final baseline freeze verification (68/68)
    post_freeze = freeze_mod.verify_manifest(
        ROOT / "results" / "task_j_baseline_closure" / "baseline_reference_manifest.csv",
        "post_task_o",
    )
    if not post_freeze["all_match"]:
        raise RuntimeError("Baseline integrity verification failed after Task O packaging!")

    # 2. Build TASK_O_REVIEW_BUNDLE.txt
    bundle_files = [
        ("audit_summary.json", TASK_O_DIR / "logs" / "audit_summary.json"),
        ("TASK_O_REPORT.md", TASK_O_DIR / "TASK_O_REPORT.md"),
        ("final_evidence_validation.csv", TASK_O_DIR / "final_evidence_validation.csv"),
        ("final_project_status.csv", TASK_O_DIR / "final_project_status.csv"),
        ("final_verification_summary.csv", TASK_O_DIR / "final_verification_summary.csv"),
        ("baseline_vs_novelty_summary.md", TASK_O_DIR / "baseline_vs_novelty_summary.md"),
        ("novelty_methodology_summary.md", TASK_O_DIR / "novelty_methodology_summary.md"),
        ("final_achievements_and_limitations.md", TASK_O_DIR / "final_achievements_and_limitations.md"),
        ("supported_research_claims.md", TASK_O_DIR / "supported_research_claims.md"),
        ("software_demonstration_guide.md", TASK_O_DIR / "software_demonstration_guide.md"),
        ("recommended_paper_figures_and_tables.md", TASK_O_DIR / "recommended_paper_figures_and_tables.md"),
        ("final_comparative_results.csv", TASK_O_DIR / "final_comparative_results.csv"),
        ("final_generalization_results.csv", TASK_O_DIR / "final_generalization_results.csv"),
        ("final_resource_comparison.csv", TASK_O_DIR / "final_resource_comparison.csv"),
    ]
    parts = [
        "=" * 80,
        "TASK O REVIEW BUNDLE — Final Experimental Audit, Results Consolidation & Project Closure",
        "=" * 80,
        "",
    ]
    for label, p in bundle_files:
        parts.append(f"\n{'#' * 80}\n# FILE: {label} ({p.relative_to(ROOT).as_posix()})\n{'#' * 80}\n")
        parts.append(p.read_text(encoding="utf-8"))

    figs = sorted((TASK_O_DIR / "figures").glob("*"))
    parts.append(f"\n{'#' * 80}\n# PUBLICATION FIGURES ({len(figs)} files)\n{'#' * 80}\n")
    for f in figs:
        parts.append(f"- {f.relative_to(ROOT).as_posix()} ({f.stat().st_size} bytes)")

    parts.append(
        f"\n{'#' * 80}\n# BASELINE INTEGRITY\n{'#' * 80}\n"
        f"post_task_o verified={post_freeze['total']} matched={post_freeze['matched']} mismatched={post_freeze['mismatched']}\n"
    )
    bundle_path = TASK_O_DIR / "TASK_O_REVIEW_BUNDLE.txt"
    bundle_path.write_text("\n".join(parts) + "\n", encoding="utf-8")

    # 3. Build final_artifact_manifest.csv covering novelty_v1 config/datasets/scripts + all Task O deliverables
    targets: list[tuple[str, Path]] = []
    for p in sorted((ROOT / "novelty_v1" / "config").glob("*.json")):
        targets.append(("novelty_config", p))
    for p in sorted((ROOT / "novelty_v1" / "datasets").rglob("*.mem")):
        targets.append(("novelty_dataset", p))
    for p in sorted((ROOT / "novelty_v1" / "datasets").rglob("*.json")):
        targets.append(("novelty_dataset_manifest", p))
    for p in sorted((ROOT / "novelty_v1" / "selectors").glob("*.py")):
        targets.append(("novelty_selector", p))
    for p in sorted((ROOT / "novelty_v1" / "pipeline").glob("*.py")):
        targets.append(("novelty_pipeline", p))
    for p in sorted(TASK_O_DIR.glob("*")):
        if p.is_file() and p.name != "final_artifact_manifest.csv":
            targets.append(("task_o_deliverable", p))
    for p in sorted((TASK_O_DIR / "figures").glob("*")):
        if p.is_file():
            targets.append(("task_o_figure", p))

    manifest_rows = [
        {
            "category": cat,
            "relative_path": p.relative_to(ROOT).as_posix(),
            "size_bytes": p.stat().st_size,
            "sha256": sha256_file(p),
        }
        for cat, p in targets
    ]
    manifest_path = TASK_O_DIR / "final_artifact_manifest.csv"
    with manifest_path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["category", "relative_path", "size_bytes", "sha256"])
        w.writeheader()
        w.writerows(manifest_rows)

    print(
        json.dumps(
            {
                "post_task_o_baseline_freeze": f"{post_freeze['matched']}/{post_freeze['total']}",
                "bundle_bytes": bundle_path.stat().st_size,
                "manifest_entries": len(manifest_rows),
                "figures_count": len(figs),
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
