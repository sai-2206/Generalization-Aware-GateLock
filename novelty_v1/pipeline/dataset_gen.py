#!/usr/bin/env python3
"""Deterministic, disjoint train/val/test dataset generator for novelty_v1."""

from __future__ import annotations

import argparse
import csv
import hashlib
import json
import random
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CONFIG = ROOT / "novelty_v1" / "config" / "novelty_v1.json"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def load_vectors(path: Path, expected_width: int) -> list[str]:
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    for idx, vec in enumerate(lines):
        if len(vec) != expected_width or any(ch not in ("0", "1") for ch in vec):
            raise ValueError(f"{path}:{idx + 1} invalid {expected_width}-bit binary vector: {vec!r}")
    return lines


def generate_unique_split(seed_tag: str, count: int, width: int, forbidden: set[str]) -> tuple[list[str], int]:
    rng = random.Random(seed_tag)
    vectors: list[str] = []
    local_seen: set[str] = set()
    collisions_skipped = 0
    while len(vectors) < count:
        vec = f"{rng.getrandbits(width):0{width}b}"
        if vec in local_seen or vec in forbidden:
            collisions_skipped += 1
            continue
        local_seen.add(vec)
        vectors.append(vec)
    return vectors, collisions_skipped


def verify_c432_splits(cfg: dict, bench_name: str = "c432", generate: bool = True) -> dict:
    bcfg = cfg["benchmarks"][bench_name]
    npi = int(bcfg["npi"])
    hist_path = ROOT / bcfg["historical_vectors"]
    hist_list = load_vectors(hist_path, npi)
    hist_set = set(hist_list)
    hist_sha = sha256_file(hist_path)

    split_order = ("train", "val", "test")
    split_sizes = bcfg["split_sizes"]
    split_seeds = bcfg["dataset_seeds"]

    out_dir = ROOT / "novelty_v1" / "datasets" / bench_name
    out_dir.mkdir(parents=True, exist_ok=True)
    split_paths = {s: out_dir / f"{s}_vectors.mem" for s in split_order}
    collisions: dict[str, int] = {}

    if generate:
        forbidden = set(hist_set)
        for split in split_order:
            vecs, skipped = generate_unique_split(
                split_seeds[split], int(split_sizes[split]), npi, forbidden
            )
            collisions[split] = skipped
            forbidden.update(vecs)
            split_paths[split].write_text("\n".join(vecs) + "\n", encoding="utf-8")

    loaded: dict[str, list[str]] = {}
    sets: dict[str, set[str]] = {}
    shas: dict[str, str] = {}
    bytes_map: dict[str, int] = {}
    for split in split_order:
        p = split_paths[split]
        vecs = load_vectors(p, npi)
        loaded[split] = vecs
        sets[split] = set(vecs)
        shas[split] = sha256_file(p)
        bytes_map[split] = p.stat().st_size

    all_splits_union = sets["train"] | sets["val"] | sets["test"]
    expected_total = sum(int(split_sizes[s]) for s in split_order)

    checks = [
        {
            "check_id": "DS-CNT-01",
            "scope": "train",
            "description": f"Train vector count == {split_sizes['train']} and width == {npi}",
            "expected": str(split_sizes["train"]),
            "observed": str(len(loaded["train"])),
            "status": "PASS" if len(loaded["train"]) == int(split_sizes["train"]) else "FAIL",
        },
        {
            "check_id": "DS-CNT-02",
            "scope": "val",
            "description": f"Validation vector count == {split_sizes['val']} and width == {npi}",
            "expected": str(split_sizes["val"]),
            "observed": str(len(loaded["val"])),
            "status": "PASS" if len(loaded["val"]) == int(split_sizes["val"]) else "FAIL",
        },
        {
            "check_id": "DS-CNT-03",
            "scope": "test",
            "description": f"Held-out test vector count == {split_sizes['test']} and width == {npi}",
            "expected": str(split_sizes["test"]),
            "observed": str(len(loaded["test"])),
            "status": "PASS" if len(loaded["test"]) == int(split_sizes["test"]) else "FAIL",
        },
        {
            "check_id": "DS-UNQ-01",
            "scope": "train",
            "description": "Train internal uniqueness (unique == total)",
            "expected": str(len(loaded["train"])),
            "observed": str(len(sets["train"])),
            "status": "PASS" if len(sets["train"]) == len(loaded["train"]) else "FAIL",
        },
        {
            "check_id": "DS-UNQ-02",
            "scope": "val",
            "description": "Validation internal uniqueness (unique == total)",
            "expected": str(len(loaded["val"])),
            "observed": str(len(sets["val"])),
            "status": "PASS" if len(sets["val"]) == len(loaded["val"]) else "FAIL",
        },
        {
            "check_id": "DS-UNQ-03",
            "scope": "test",
            "description": "Held-out test internal uniqueness (unique == total)",
            "expected": str(len(loaded["test"])),
            "observed": str(len(sets["test"])),
            "status": "PASS" if len(sets["test"]) == len(loaded["test"]) else "FAIL",
        },
        {
            "check_id": "DS-UNQ-04",
            "scope": "combined_new",
            "description": "Combined new dataset uniqueness (train U val U test == 20000)",
            "expected": str(expected_total),
            "observed": str(len(all_splits_union)),
            "status": "PASS" if len(all_splits_union) == expected_total else "FAIL",
        },
        {
            "check_id": "DS-DISJ-01",
            "scope": "train_vs_val",
            "description": "Pairwise disjointness: |train intersect val| == 0",
            "expected": "0",
            "observed": str(len(sets["train"] & sets["val"])),
            "status": "PASS" if len(sets["train"] & sets["val"]) == 0 else "FAIL",
        },
        {
            "check_id": "DS-DISJ-02",
            "scope": "train_vs_test",
            "description": "Pairwise disjointness: |train intersect test| == 0",
            "expected": "0",
            "observed": str(len(sets["train"] & sets["test"])),
            "status": "PASS" if len(sets["train"] & sets["test"]) == 0 else "FAIL",
        },
        {
            "check_id": "DS-DISJ-03",
            "scope": "val_vs_test",
            "description": "Pairwise disjointness: |val intersect test| == 0",
            "expected": "0",
            "observed": str(len(sets["val"] & sets["test"])),
            "status": "PASS" if len(sets["val"] & sets["test"]) == 0 else "FAIL",
        },
        {
            "check_id": "DS-DISJ-04",
            "scope": "new_vs_historical",
            "description": "Disjointness from frozen historical vectors.mem: |(train U val U test) intersect historical| == 0",
            "expected": "0",
            "observed": str(len(all_splits_union & hist_set)),
            "status": "PASS" if len(all_splits_union & hist_set) == 0 else "FAIL",
        },
    ]

    manifest_rows = []
    for split in split_order:
        p = split_paths[split]
        manifest_rows.append(
            {
                "benchmark": bench_name,
                "split": split,
                "relative_path": str(p.relative_to(ROOT)).replace("\\", "/"),
                "vector_count": len(loaded[split]),
                "unique_count": len(sets[split]),
                "bit_width": npi,
                "rng_seed": split_seeds[split],
                "collisions_skipped": collisions.get(split, 0),
                "size_bytes": bytes_map[split],
                "sha256": shas[split],
                "usage_policy": (
                    "selector scoring and cross-fold tuning"
                    if split == "train"
                    else "hyperparameter selection and validation checks"
                    if split == "val"
                    else "held-out final reporting only (locked from selection/tuning)"
                ),
            }
        )
    manifest_rows.append(
        {
            "benchmark": bench_name,
            "split": "historical_baseline",
            "relative_path": bcfg["historical_vectors"],
            "vector_count": len(hist_list),
            "unique_count": len(hist_set),
            "bit_width": npi,
            "rng_seed": "gatelock:bench:c432:1 (plus all-0 and all-1 boundary vectors)",
            "collisions_skipped": 0,
            "size_bytes": hist_path.stat().st_size,
            "sha256": hist_sha,
            "usage_policy": "frozen Task A-J reference set (read-only cross-check)",
        }
    )

    split_manifest = {
        "generated_utc": datetime.now(timezone.utc).isoformat(),
        "benchmark": bench_name,
        "npi": npi,
        "all_checks_passed": all(c["status"] == "PASS" for c in checks),
        "datasets": manifest_rows,
        "integrity_checks": checks,
    }
    (out_dir / "split_manifest.json").write_text(
        json.dumps(split_manifest, indent=2) + "\n", encoding="utf-8"
    )
    return split_manifest


def write_dataset_csvs(manifest: dict, out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=True)
    m_fields = [
        "benchmark",
        "split",
        "relative_path",
        "vector_count",
        "unique_count",
        "bit_width",
        "rng_seed",
        "collisions_skipped",
        "size_bytes",
        "sha256",
        "usage_policy",
    ]
    with (out_dir / "dataset_manifest.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=m_fields)
        w.writeheader()
        w.writerows(manifest["datasets"])

    i_fields = ["check_id", "scope", "description", "expected", "observed", "status"]
    with (out_dir / "dataset_integrity.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=i_fields)
        w.writeheader()
        w.writerows(manifest["integrity_checks"])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=DEFAULT_CONFIG)
    parser.add_argument("--benchmark", default="c432")
    parser.add_argument("--verify-only", action="store_true")
    parser.add_argument("--csv-dir", type=Path, default=None)
    args = parser.parse_args()

    cfg = json.loads(args.config.read_text(encoding="utf-8"))
    manifest = verify_c432_splits(cfg, bench_name=args.benchmark, generate=not args.verify_only)
    if args.csv_dir is not None:
        write_dataset_csvs(manifest, args.csv_dir)

    print(
        f"[{args.benchmark}] checks_passed={manifest['all_checks_passed']} "
        f"({sum(1 for c in manifest['integrity_checks'] if c['status'] == 'PASS')}/"
        f"{len(manifest['integrity_checks'])})"
    )
    return 0 if manifest["all_checks_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
