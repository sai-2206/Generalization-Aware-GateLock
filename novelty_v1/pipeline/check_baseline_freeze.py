#!/usr/bin/env python3
"""Verify all frozen baseline artifacts against Task J's reference manifest."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_MANIFEST = ROOT / "results" / "task_j_baseline_closure" / "baseline_reference_manifest.csv"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_manifest(manifest_path: Path, phase: str) -> dict:
    with manifest_path.open("r", encoding="utf-8", newline="") as fh:
        rows = list(csv.DictReader(fh))

    results = []
    match_count = 0
    for row in rows:
        rel = row["relative_path"]
        target = ROOT / rel
        expected_sha = row["sha256"]
        expected_size = int(row["size_bytes"])
        if not target.exists():
            results.append(
                {
                    "phase": phase,
                    "category": row["category"],
                    "relative_path": rel,
                    "expected_sha256": expected_sha,
                    "observed_sha256": "MISSING",
                    "expected_size_bytes": expected_size,
                    "observed_size_bytes": -1,
                    "status": "MISSING",
                }
            )
            continue
        obs_sha = sha256_file(target)
        obs_size = target.stat().st_size
        ok = obs_sha == expected_sha and obs_size == expected_size
        if ok:
            match_count += 1
        results.append(
            {
                "phase": phase,
                "category": row["category"],
                "relative_path": rel,
                "expected_sha256": expected_sha,
                "observed_sha256": obs_sha,
                "expected_size_bytes": expected_size,
                "observed_size_bytes": obs_size,
                "status": "MATCH" if ok else "MISMATCH",
            }
        )

    return {
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "phase": phase,
        "manifest": str(manifest_path.relative_to(ROOT)).replace("\\", "/"),
        "total": len(rows),
        "matched": match_count,
        "mismatched": len(rows) - match_count,
        "all_match": match_count == len(rows),
        "rows": results,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--phase", default="check")
    parser.add_argument("--out-json", type=Path, default=None)
    parser.add_argument("--out-csv", type=Path, default=None)
    args = parser.parse_args()

    report = verify_manifest(args.manifest, args.phase)
    if args.out_json is not None:
        args.out_json.parent.mkdir(parents=True, exist_ok=True)
        args.out_json.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    if args.out_csv is not None:
        args.out_csv.parent.mkdir(parents=True, exist_ok=True)
        fields = [
            "phase",
            "category",
            "relative_path",
            "expected_sha256",
            "observed_sha256",
            "expected_size_bytes",
            "observed_size_bytes",
            "status",
        ]
        with args.out_csv.open("w", encoding="utf-8", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=fields)
            writer.writeheader()
            writer.writerows(report["rows"])

    print(
        f"[{report['phase']}] verified={report['total']} matched={report['matched']} "
        f"mismatched={report['mismatched']}"
    )
    return 0 if report["all_match"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
