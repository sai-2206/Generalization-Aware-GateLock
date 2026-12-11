#!/usr/bin/env python3
"""Part D finalizer: write baseline_integrity.csv, TASK_P1_REVIEW_BUNDLE.txt, and final_artifact_manifest.csv."""

from __future__ import annotations

import csv
import hashlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "novelty_v1" / "pipeline"))

import check_baseline_freeze as freeze_mod  # noqa: E402

P1_DIR = ROOT / "results" / "task_p1_publication_readiness"
MANIFEST_PATH = ROOT / "results" / "task_j_baseline_closure" / "baseline_reference_manifest.csv"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    P1_DIR.mkdir(parents=True, exist_ok=True)

    # 1. Verify post-Task P1 68/68 frozen baseline artifacts -> baseline_integrity.csv
    report = freeze_mod.verify_manifest(MANIFEST_PATH, "post_task_p1")
    bi_fields = [
        "phase",
        "category",
        "relative_path",
        "expected_sha256",
        "observed_sha256",
        "expected_size_bytes",
        "observed_size_bytes",
        "status",
    ]
    with (P1_DIR / "baseline_integrity.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=bi_fields)
        w.writeheader()
        w.writerows(report["rows"])

    # 2. Build self-contained TASK_P1_REVIEW_BUNDLE.txt (before hashing deliverables)
    bundle_files = [
        "TASK_P1_REPORT.md",
        "documentation_corrections.csv",
        "verification_accounting_summary.csv",
        "corrected_project_summary.md",
        "corrected_achievements_and_limitations.md",
        "corrected_supported_research_claims.md",
        "corrected_novelty_methodology_summary.md",
        "corrected_paper_figures_and_tables.md",
        "corrected_software_demonstration_guide.md",
        "figure_validation_checklist.csv",
    ]
    sections = [
        "================================================================================",
        "TASK P1 — FINAL DOCUMENTATION CORRECTIONS AND PUBLICATION READINESS REVIEW BUNDLE",
        f"Baseline Integrity (post_task_p1): {report['matched']}/{report['total']} MATCH",
        "================================================================================",
    ]
    for name in bundle_files:
        fpath = P1_DIR / name
        sections.append(f"\n\n=== FILE: {name} ===")
        sections.append(fpath.read_text(encoding="utf-8").rstrip())
    (P1_DIR / "TASK_P1_REVIEW_BUNDLE.txt").write_text("\n".join(sections) + "\n", encoding="utf-8")

    # 3. Hash all Task P1 deliverables (top-level + figures/* except final_artifact_manifest.csv itself)
    all_files = sorted(
        p for p in P1_DIR.rglob("*")
        if p.is_file() and p.name != "final_artifact_manifest.csv"
    )
    manifest_rows = []
    for p in all_files:
        rel = str(p.relative_to(ROOT)).replace("\\", "/")
        manifest_rows.append(
            {
                "artifact_name": p.name,
                "relative_path": rel,
                "extension": p.suffix.lower(),
                "size_bytes": p.stat().st_size,
                "sha256": sha256_file(p),
            }
        )
    with (P1_DIR / "final_artifact_manifest.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(
            fh,
            fieldnames=["artifact_name", "relative_path", "extension", "size_bytes", "sha256"],
        )
        w.writeheader()
        w.writerows(manifest_rows)

    print(f"POST_FREEZE: {report['matched']}/{report['total']}")
    print(f"MANIFEST_FILES: {len(manifest_rows)}")
    return 0 if report["all_match"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
