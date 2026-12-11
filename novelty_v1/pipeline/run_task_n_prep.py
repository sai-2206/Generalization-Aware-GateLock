#!/usr/bin/env python3
"""Prepare C880 & C1908 datasets, frozen Task M selections, isolated RTL variants, and sim timing probe."""

from __future__ import annotations

import csv
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "novelty_v1" / "pipeline"))
sys.path.insert(0, str(ROOT / "novelty_v1" / "selectors"))
sys.path.insert(0, str(ROOT / "scripts"))

import bench as bench_mod  # noqa: E402
import dataset_gen as ds_mod  # noqa: E402
import eval_common as ec_mod  # noqa: E402
import generate_variants as gv_mod  # noqa: E402
import selectors as sel_mod  # noqa: E402

NOVELTY_CFG = ROOT / "novelty_v1" / "config" / "novelty_v1.json"
FROZEN_M_CFG = ROOT / "novelty_v1" / "config" / "task_m_frozen.json"
SELECTIONS_OUT = ROOT / "novelty_v1" / "config" / "task_n_selections.json"
TASK_L_DIR = ROOT / "results" / "task_l_novelty_pilot"
TASK_N_DIR = ROOT / "results" / "task_n_full_comparison"


def main() -> int:
    t0 = time.monotonic()
    cfg = json.loads(NOVELTY_CFG.read_text(encoding="utf-8"))
    frozen_m = json.loads(FROZEN_M_CFG.read_text(encoding="utf-8"))
    lam = float(frozen_m["gen_aware"]["lambda"])
    alpha = float(frozen_m["gen_aware"]["alpha"])
    num_folds = int(frozen_m["gen_aware"]["num_folds"])
    gate_counts = [int(g) for g in cfg["gate_counts"]]
    sec_seeds = [int(s) for s in cfg["secondary_random_seeds"]]

    TASK_N_DIR.mkdir(parents=True, exist_ok=True)
    (TASK_N_DIR / "logs").mkdir(parents=True, exist_ok=True)

    # 1. Generate and verify disjoint datasets for c880 and c1908; consolidate dataset_integrity.csv
    combined_ds_checks = []
    # Re-verify c432 read-only (preserve Task L dataset files untouched)
    m432 = ds_mod.verify_c432_splits(cfg, bench_name="c432", generate=False)
    for r in m432["integrity_checks"]:
        combined_ds_checks.append({"benchmark": "c432", **r})

    manifests = {"c432": m432}
    for bname in ("c880", "c1908"):
        mb = ds_mod.verify_c432_splits(cfg, bench_name=bname, generate=True)
        manifests[bname] = mb
        if not mb["all_checks_passed"]:
            raise RuntimeError(f"{bname} dataset integrity check failed!")
        for r in mb["integrity_checks"]:
            combined_ds_checks.append({"benchmark": bname, **r})

    with (TASK_N_DIR / "dataset_integrity.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(combined_ds_checks[0].keys()))
        w.writeheader()
        w.writerows(combined_ds_checks)

    # 2. Run greedy_ref & gen_aware selectors strictly on train_vectors.mem (no val retuning, no test access)
    sel_records: dict[str, dict] = {}
    timings = {}
    for bname in ("c880", "c1908"):
        bcfg = cfg["benchmarks"][bname]
        bpath = ROOT / bcfg["bench_path"]
        circ = bench_mod.parse(bpath)
        npi = len(circ.inputs)
        train_vecs = ds_mod.load_vectors(ROOT / f"novelty_v1/datasets/{bname}/train_vectors.mem", npi)

        tg = time.monotonic()
        g64, gtrace = sel_mod.select_greedy_ref(circ, train_vecs, max_g=max(gate_counts))
        tg_sec = time.monotonic() - tg

        tga = time.monotonic()
        ga64, gatrace = sel_mod.select_generalization_aware(
            circ, train_vecs, max_g=max(gate_counts), lam=lam, alpha=alpha, num_folds=num_folds
        )
        tga_sec = time.monotonic() - tga

        gv_mod.write_method_variants(
            "greedy_ref",
            bname,
            bpath,
            circ,
            g64,
            gate_counts,
            {"lambda": 0.0, "alpha": 0.0, "source_policy": "frozen_task_m"},
        )
        gv_mod.write_method_variants(
            "gen_aware",
            bname,
            bpath,
            circ,
            ga64,
            gate_counts,
            {"lambda": lam, "alpha": alpha, "num_folds": num_folds, "source_policy": "frozen_task_m"},
        )

        sec_map = {}
        for s in sec_seeds:
            rsel = sel_mod.select_random(circ, s, bname, max_g=max(gate_counts))
            sec_map[str(s)] = [g.output for g in rsel]
            gv_mod.write_method_variants(
                f"random_seed{s}",
                bname,
                bpath,
                circ,
                rsel,
                gate_counts,
                {"seed": s, "rng_seed": f"gatelock:select:{bname}:{s}"},
            )

        sel_records[bname] = {
            "greedy_ref": {"selected_outputs_64": [g.output for g in g64], "seconds": round(tg_sec, 4), "trace": gtrace},
            "gen_aware": {"selected_outputs_64": [g.output for g in ga64], "seconds": round(tga_sec, 4), "trace": gatrace},
            "secondary_random_outputs_64": sec_map,
        }
        timings[bname] = {"greedy_select_s": round(tg_sec, 4), "gen_aware_select_s": round(tga_sec, 4)}

    # 3. Quick 1-case runtime probe on c1908_g64 test packed RTL sim so Stage 2 timeouts are known
    c1908_cfg = cfg["benchmarks"]["c1908"]
    c1908_circ = bench_mod.parse(ROOT / c1908_cfg["bench_path"])
    c1908_test = ds_mod.load_vectors(ROOT / "novelty_v1/datasets/c1908/test_vectors.mem", len(c1908_circ.inputs))
    c1908_g64_map = {out: idx for idx, out in enumerate(sel_records["c1908"]["gen_aware"]["selected_outputs_64"][:64])}
    tp = time.monotonic()
    probe = ec_mod.run_icarus_packed_sim(
        c1908_circ,
        c1908_g64_map,
        c1908_test,
        "c1908",
        64,
        1,
        ROOT / "results" / "novelty_v1" / "task_n_probe_c1908_g64",
    )
    probe_sec = round(time.monotonic() - tp, 4)

    payload = {
        "prepared_utc": datetime.now(timezone.utc).isoformat(),
        "total_prep_seconds": round(time.monotonic() - t0, 4),
        "frozen_params": {"lambda": lam, "alpha": alpha, "num_folds": num_folds},
        "dataset_checks_total": len(combined_ds_checks),
        "dataset_checks_passed": sum(1 for r in combined_ds_checks if r["status"] == "PASS"),
        "selection_timings": timings,
        "c1908_g64_test_rtl_probe": {"status": probe["status"], "seconds": probe_sec},
        "benchmarks": sel_records,
    }
    SELECTIONS_OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                "total_prep_seconds": payload["total_prep_seconds"],
                "dataset_checks": f"{payload['dataset_checks_passed']}/{payload['dataset_checks_total']}",
                "selection_timings": timings,
                "c1908_g64_test_rtl_probe": payload["c1908_g64_test_rtl_probe"],
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
