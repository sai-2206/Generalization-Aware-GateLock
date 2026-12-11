#!/usr/bin/env python3
"""Stage 1 (Train + Validation ONLY): Tune gen_aware hyperparameters without touching held-out test."""

from __future__ import annotations

import csv
import json
import statistics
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
import selectors as sel_mod  # noqa: E402

NOVELTY_CFG = ROOT / "novelty_v1" / "config" / "novelty_v1.json"
OUT_RES_DIR = ROOT / "results" / "novelty_v1" / "c432_tuning"
FROZEN_CFG_OUT = ROOT / "novelty_v1" / "config" / "task_m_frozen.json"

LAMBDA_GRID = [0.5, 2.0, 5.0]
ALPHA_GRID = [1.0, 5.0, 10.0]


def _score_on_train_val(
    circ: bench_mod.Circuit,
    selected_64: list[bench_mod.Gate],
    train_vecs: list[str],
    val_vecs: list[str],
    gate_counts: list[int],
    seed: int,
) -> tuple[dict[int, dict], float]:
    per_g: dict[int, dict] = {}
    val_objs = []
    for g in gate_counts:
        lock_map = {gate.output: idx for idx, gate in enumerate(selected_64[:g])}
        tr = ec_mod.evaluate_python_split(circ, lock_map, train_vecs, "c432", seed)
        va = ec_mod.evaluate_python_split(circ, lock_map, val_vecs, "c432", seed)
        tr_bc = tr["t2"]["bc_pct"]
        va_bc = va["t2"]["bc_pct"]
        va_ent = va["t2"]["po_norm_entropy"]
        val_obj_g = va_bc - abs(tr_bc - va_bc) + 5.0 * va_ent
        val_objs.append(val_obj_g)
        per_g[g] = {
            "train_t2_vc_pct": tr["t2"]["vc_pct"],
            "train_t2_bc_pct": tr_bc,
            "train_po_norm_entropy": tr["t2"]["po_norm_entropy"],
            "train_t3_mean_bc_pct": tr["t3"]["mean_bc_pct"],
            "val_t2_vc_pct": va["t2"]["vc_pct"],
            "val_t2_bc_pct": va_bc,
            "val_po_norm_entropy": va_ent,
            "val_t3_mean_bc_pct": va["t3"]["mean_bc_pct"],
            "abs_gap_train_val_t2_bc": abs(tr_bc - va_bc),
            "val_obj_g": val_obj_g,
        }
    return per_g, statistics.mean(val_objs)


def main() -> int:
    t0 = time.monotonic()
    cfg = json.loads(NOVELTY_CFG.read_text(encoding="utf-8"))
    bcfg = cfg["benchmarks"]["c432"]
    circ = bench_mod.parse(ROOT / bcfg["bench_path"])
    npi = len(circ.inputs)
    seed = int(cfg["baseline_seed"])
    gate_counts = [int(g) for g in cfg["gate_counts"]]

    # IMPORTANT: Held-out test_vectors.mem is intentionally NEVER read in this script.
    train_vecs = ds_mod.load_vectors(ROOT / "novelty_v1/datasets/c432/train_vectors.mem", npi)
    val_vecs = ds_mod.load_vectors(ROOT / "novelty_v1/datasets/c432/val_vectors.mem", npi)

    OUT_RES_DIR.mkdir(parents=True, exist_ok=True)
    tuning_rows = []

    # Evaluate Greedy Reference (lambda=0, alpha=0 equivalent)
    tg0 = time.monotonic()
    greedy_64, greedy_trace = sel_mod.select_greedy_ref(circ, train_vecs, max_g=max(gate_counts))
    greedy_sec = time.monotonic() - tg0
    g_per_g, g_val_obj = _score_on_train_val(circ, greedy_64, train_vecs, val_vecs, gate_counts, seed)
    for g in gate_counts:
        tuning_rows.append(
            {
                "method": "greedy_ref",
                "lambda": 0.0,
                "alpha": 0.0,
                "g": g,
                "select_seconds": round(greedy_sec, 4),
                **{k: round(v, 6) for k, v in g_per_g[g].items()},
                "mean_val_obj_across_G": round(g_val_obj, 6),
            }
        )

    best_cfg = None
    best_obj = -1e18
    best_selected = None
    best_trace = None

    for lam in LAMBDA_GRID:
        for alpha in ALPHA_GRID:
            ts = time.monotonic()
            sel_64, trace = sel_mod.select_generalization_aware(
                circ, train_vecs, max_g=max(gate_counts), lam=lam, alpha=alpha, num_folds=5
            )
            sel_sec = time.monotonic() - ts
            per_g, mean_obj = _score_on_train_val(
                circ, sel_64, train_vecs, val_vecs, gate_counts, seed
            )
            for g in gate_counts:
                tuning_rows.append(
                    {
                        "method": "gen_aware_grid",
                        "lambda": lam,
                        "alpha": alpha,
                        "g": g,
                        "select_seconds": round(sel_sec, 4),
                        **{k: round(v, 6) for k, v in per_g[g].items()},
                        "mean_val_obj_across_G": round(mean_obj, 6),
                    }
                )
            if mean_obj > best_obj:
                best_obj = mean_obj
                best_cfg = {"lambda": lam, "alpha": alpha, "mean_val_obj": mean_obj}
                best_selected = sel_64
                best_trace = trace

    csv_path = OUT_RES_DIR / "c432_val_tuning.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(tuning_rows[0].keys()))
        w.writeheader()
        w.writerows(tuning_rows)

    frozen_payload = {
        "frozen_utc": datetime.now(timezone.utc).isoformat(),
        "tuning_wall_seconds": round(time.monotonic() - t0, 4),
        "test_set_accessed": False,
        "pre_registered_val_objective": "mean_G(val_t2_bc_pct - |train_t2_bc_pct - val_t2_bc_pct| + 5.0 * val_po_norm_entropy)",
        "greedy_ref": {
            "method_id": "greedy_ref",
            "description": "Incremental cumulative T2 bit-corruption greedy on train_vectors (unrelated to unavailable archived c880_greedy_select.py)",
            "lambda": 0.0,
            "alpha": 0.0,
            "mean_val_obj": round(g_val_obj, 6),
            "selected_outputs_64": [g.output for g in greedy_64],
            "trace": greedy_trace,
        },
        "gen_aware": {
            "method_id": "gen_aware",
            "description": "5-fold variance & primary-output entropy regularized incremental selector tuned strictly on train+val",
            "num_folds": 5,
            "lambda": best_cfg["lambda"],
            "alpha": best_cfg["alpha"],
            "mean_val_obj": round(best_cfg["mean_val_obj"], 6),
            "lambda_grid": LAMBDA_GRID,
            "alpha_grid": ALPHA_GRID,
            "selected_outputs_64": [g.output for g in best_selected],
            "trace": best_trace,
        },
    }
    FROZEN_CFG_OUT.write_text(json.dumps(frozen_payload, indent=2) + "\n", encoding="utf-8")
    print(
        json.dumps(
            {
                "tuning_wall_seconds": frozen_payload["tuning_wall_seconds"],
                "greedy_val_obj": frozen_payload["greedy_ref"]["mean_val_obj"],
                "chosen_gen_aware_lambda": frozen_payload["gen_aware"]["lambda"],
                "chosen_gen_aware_alpha": frozen_payload["gen_aware"]["alpha"],
                "chosen_gen_aware_val_obj": frozen_payload["gen_aware"]["mean_val_obj"],
                "test_set_accessed": False,
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
