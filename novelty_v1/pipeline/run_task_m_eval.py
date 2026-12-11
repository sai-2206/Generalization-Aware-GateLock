#!/usr/bin/env python3
"""Stage 2: Execute frozen Task M C432 comparative evaluation, verification, synth, and seed variability."""

from __future__ import annotations

import csv
import json
import math
import shutil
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
import check_baseline_freeze as freeze_mod  # noqa: E402
import dataset_gen as ds_mod  # noqa: E402
import eval_common as ec_mod  # noqa: E402
import generate_variants as gv_mod  # noqa: E402
import selectors as sel_mod  # noqa: E402
import verify as ver_mod  # noqa: E402

NOVELTY_CFG = ROOT / "novelty_v1" / "config" / "novelty_v1.json"
FROZEN_CFG = ROOT / "novelty_v1" / "config" / "task_m_frozen.json"
TASK_L_DIR = ROOT / "results" / "task_l_novelty_pilot"
OUT_RES_DIR = ROOT / "results" / "novelty_v1" / "c432_task_m"
TASK_M_DIR = ROOT / "results" / "task_m_c432_comparison"


def _write_csv(path: Path, fieldnames: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)


def _read_csv(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def _subset_dispersion(
    circ: bench_mod.Circuit,
    lock_indices: dict[str, int],
    vectors: list[str],
    seed: int,
    k_folds: int = 5,
) -> dict:
    """Measure mean and std across k disjoint sequential vector subsets."""
    n = len(vectors)
    step = n // k_folds
    t2_vcs, t2_bcs, t3_means, t4_vcs, t4_bcs = [], [], [], [], []
    for k in range(k_folds):
        lo = k * step
        hi = n if k == k_folds - 1 else (k + 1) * step
        sub = vectors[lo:hi]
        res = ec_mod.evaluate_python_split(circ, lock_indices, sub, "c432", seed)
        t2_vcs.append(res["t2"]["vc_pct"])
        t2_bcs.append(res["t2"]["bc_pct"])
        t3_means.append(res["t3"]["mean_bc_pct"])
        t4_vcs.append(res["t4"]["vc_pct"])
        t4_bcs.append(res["t4"]["bc_pct"])
    return {
        "k_folds": k_folds,
        "subset_size": step,
        "t2_vc_pct_std_across_subsets": round(statistics.pstdev(t2_vcs), 4),
        "t2_bc_pct_std_across_subsets": round(statistics.pstdev(t2_bcs), 4),
        "t3_mean_bc_pct_std_across_subsets": round(statistics.pstdev(t3_means), 4),
        "t4_vc_pct_std_across_subsets": round(statistics.pstdev(t4_vcs), 4),
        "t4_bc_pct_std_across_subsets": round(statistics.pstdev(t4_bcs), 4),
    }


def _extract_sim_check(sim_res: dict, py_res: dict, g: int, method: str, split: str) -> list[dict]:
    rows_out = []
    for test_id in ("T1", "T2", "T3", "T4"):
        matched = [r for r in sim_res["parsed_rows"] if r["test"] == test_id]
        if test_id == "T1":
            py_mv, py_mb = py_res["t1"]["mismatch_vectors"], py_res["t1"]["mismatch_bits"]
        elif test_id == "T2":
            py_mv, py_mb = py_res["t2"]["mismatch_vectors"], py_res["t2"]["mismatch_bits"]
        elif test_id == "T4":
            py_mv, py_mb = py_res["t4"]["mismatch_vectors"], py_res["t4"]["mismatch_bits"]
        else:
            py_mv = sum(r["mismatch_vectors"] for r in py_res["t3"]["per_gate"])
            py_mb = sum(r["mismatch_bits"] for r in py_res["t3"]["per_gate"])

        if test_id in ("T1", "T2") and len(matched) == 1:
            rtl_mv, rtl_mb = matched[0]["mismatch_vectors"], matched[0]["mismatch_bits"]
            cross_ok = (rtl_mv == py_mv) and (rtl_mb == py_mb)
        elif test_id == "T4" and len(matched) >= 1:
            rtl_mv, rtl_mb = matched[-1]["mismatch_vectors"], matched[-1]["mismatch_bits"]
            cross_ok = (rtl_mv == py_mv) and (rtl_mb == py_mb)
        elif test_id == "T3" and len(matched) == g:
            rtl_mv = sum(r["mismatch_vectors"] for r in matched)
            rtl_mb = sum(r["mismatch_bits"] for r in matched)
            cross_ok = all(
                m["mismatch_vectors"] == p["mismatch_vectors"]
                and m["mismatch_bits"] == p["mismatch_bits"]
                for m, p in zip(matched, py_res["t3"]["per_gate"])
            )
        else:
            rtl_mv, rtl_mb, cross_ok = None, None, False

        rows_out.append(
            {
                "method": method,
                "config": f"c432_g{g}",
                "split": split,
                "test": test_id,
                "vector_count": py_res["vector_count"],
                "rtl_status": sim_res["status"],
                "compile_exit": sim_res["compile_exit"],
                "compile_attempts": sim_res.get("compile_attempts", 1),
                "sim_exit": sim_res["sim_exit"],
                "rtl_mismatch_vectors_sum": rtl_mv if rtl_mv is not None else "UNPARSED",
                "rtl_mismatch_bits_sum": rtl_mb if rtl_mb is not None else "UNPARSED",
                "py_mismatch_vectors_sum": py_mv,
                "py_mismatch_bits_sum": py_mb,
                "python_rtl_match": "MATCH" if cross_ok else "CHECK_PARSE",
                "compile_seconds": round(sim_res["compile_seconds"], 4),
                "sim_seconds": round(sim_res["sim_seconds"], 4),
                "evidence_source": "new_task_m",
                "sim_log": sim_res["sim_log"],
            }
        )
    return rows_out


def _miter_pair(left_mod: str, right_mod: str, npi: int, npo: int, nkey: int = 0) -> str:
    if nkey > 0:
        hdr = f"module miter(input [{npi - 1}:0] data_i, input [{nkey - 1}:0] key_i, output mismatch);"
        l_ports = ".data_i(data_i), .data_o(a), .key_i(key_i)"
        r_ports = ".data_i(data_i), .data_o(b), .key_i(key_i)"
    else:
        hdr = f"module miter(input [{npi - 1}:0] data_i, output mismatch);"
        l_ports = ".data_i(data_i), .data_o(a)"
        r_ports = ".data_i(data_i), .data_o(b)"
    return "\n".join(
        [
            hdr,
            f"  (* keep *) wire [{npo - 1}:0] a, b;",
            f"  {left_mod} left({l_ports});",
            f"  {right_mod} right({r_ports});",
            "  assign mismatch = |(a ^ b);",
            "endmodule",
        ]
    ) + "\n"


def _miter_fixture(top_mod: str, fix_mod: str, npi: int, npo: int, g: int) -> str:
    ninit = 4 * g
    return "\n".join(
        [
            f"module miter(input [{npi - 1}:0] data_i, output wire mismatch);",
            f"  wire [0:{g - 1}] fails;",
            "  genvar idx;",
            "  generate",
            f"    for (idx = 0; idx < {g}; idx = idx + 1) begin : fault_check",
            f"      localparam [{ninit - 1}:0] INITS = ({{{g}{{4'b1100}}}} ^ (({ninit}'hF) << (4 * idx)));",
            f"      wire [{npo - 1}:0] out_top;",
            f"      wire [{npo - 1}:0] out_fix;",
            f"      {top_mod} #(.INITS(INITS)) u_top (.data_i(data_i), .data_o(out_top));",
            f"      {fix_mod} u_fix (.data_i(data_i), .init_i(INITS), .data_o(out_fix));",
            "      assign fails[idx] = |(out_top ^ out_fix);",
            "    end",
            "  endgenerate",
            "  assign mismatch = |fails;",
            "endmodule",
        ]
    ) + "\n"


def main() -> int:
    t0_wall = time.monotonic()
    cfg = json.loads(NOVELTY_CFG.read_text(encoding="utf-8"))
    frozen = json.loads(FROZEN_CFG.read_text(encoding="utf-8"))
    assert frozen["test_set_accessed"] is False

    TASK_M_DIR.mkdir(parents=True, exist_ok=True)
    OUT_RES_DIR.mkdir(parents=True, exist_ok=True)
    (TASK_M_DIR / "logs").mkdir(parents=True, exist_ok=True)
    (TASK_M_DIR / "figures").mkdir(parents=True, exist_ok=True)

    runtime_rows = []

    # 1. Pre-execution baseline freeze check (68/68)
    t_s = time.monotonic()
    pre_freeze = freeze_mod.verify_manifest(ROOT / cfg["baseline_freeze_manifest"], "pre_execution")
    runtime_rows.append(
        {
            "stage": "freeze_check_pre",
            "method": "all",
            "target": "baseline_reference_manifest_68",
            "seconds": round(time.monotonic() - t_s, 4),
            "status": "PASS" if pre_freeze["all_match"] else "FAIL",
        }
    )
    if not pre_freeze["all_match"]:
        raise RuntimeError("Pre-execution baseline integrity failed!")

    # 2. Verify dataset integrity & copy Task L verified dataset_integrity.csv
    t_s = time.monotonic()
    ds_manifest = ds_mod.verify_c432_splits(cfg, bench_name="c432", generate=False)
    runtime_rows.append(
        {
            "stage": "dataset_integrity_verify",
            "method": "all",
            "target": "c432_splits",
            "seconds": round(time.monotonic() - t_s, 4),
            "status": "PASS" if ds_manifest["all_checks_passed"] else "FAIL",
        }
    )
    if not ds_manifest["all_checks_passed"]:
        raise RuntimeError("Dataset integrity check failed!")
    shutil.copyfile(TASK_L_DIR / "dataset_integrity.csv", TASK_M_DIR / "dataset_integrity.csv")

    bcfg = cfg["benchmarks"]["c432"]
    bench_path = ROOT / bcfg["bench_path"]
    circ = bench_mod.parse(bench_path)
    npi, npo = len(circ.inputs), len(circ.outputs)
    base_seed = int(cfg["baseline_seed"])
    gate_counts = [int(g) for g in cfg["gate_counts"]]

    vector_splits = {
        "train": ds_mod.load_vectors(ROOT / "novelty_v1/datasets/c432/train_vectors.mem", npi),
        "val": ds_mod.load_vectors(ROOT / "novelty_v1/datasets/c432/val_vectors.mem", npi),
        "test": ds_mod.load_vectors(ROOT / "novelty_v1/datasets/c432/test_vectors.mem", npi),
        "historical_baseline": ds_mod.load_vectors(ROOT / bcfg["historical_vectors"], npi),
    }

    gate_by_out = {g.output: g for g in bench_mod.candidates(circ)}
    greedy_64 = [gate_by_out[out] for out in frozen["greedy_ref"]["selected_outputs_64"]]
    gen_64 = [gate_by_out[out] for out in frozen["gen_aware"]["selected_outputs_64"]]

    # 3. Generate isolated RTL & locked BENCH variants for greedy_ref, gen_aware, random_seed2..5
    t_s = time.monotonic()
    variant_dirs = {
        "greedy_ref": gv_mod.write_method_variants(
            "greedy_ref",
            "c432",
            bench_path,
            circ,
            greedy_64,
            gate_counts,
            {"lambda": 0.0, "alpha": 0.0, "frozen_utc": frozen["frozen_utc"]},
        ),
        "gen_aware": gv_mod.write_method_variants(
            "gen_aware",
            "c432",
            bench_path,
            circ,
            gen_64,
            gate_counts,
            {
                "lambda": frozen["gen_aware"]["lambda"],
                "alpha": frozen["gen_aware"]["alpha"],
                "num_folds": frozen["gen_aware"]["num_folds"],
                "frozen_utc": frozen["frozen_utc"],
            },
        ),
    }
    sec_seeds = [int(s) for s in cfg["secondary_random_seeds"]]
    sec_selections: dict[int, list[bench_mod.Gate]] = {}
    for s in sec_seeds:
        sel_s = sel_mod.select_random(circ, s, "c432", max_g=max(gate_counts))
        sec_selections[s] = sel_s
        variant_dirs[f"random_seed{s}"] = gv_mod.write_method_variants(
            f"random_seed{s}",
            "c432",
            bench_path,
            circ,
            sel_s,
            gate_counts,
            {"seed": s, "rng_seed": f"gatelock:select:c432:{s}"},
        )
    runtime_rows.append(
        {
            "stage": "generate_isolated_variants",
            "method": "greedy_ref+gen_aware+random_seeds2_5",
            "target": "c432_g8_16_32_64",
            "seconds": round(time.monotonic() - t_s, 4),
            "status": "PASS",
        }
    )

    # Build primary method definitions (reusing Task L seed-1 selections)
    seed1_lock_maps: dict[int, dict[str, int]] = {}
    for g in gate_counts:
        s1_json = json.loads(
            (ROOT / "generated" / "c432" / f"g{g:02d}" / "selection.json").read_text(encoding="utf-8")
        )
        seed1_lock_maps[g] = {item["output"]: int(item["index"]) for item in s1_json["selected"]}

    # Build comparison_configuration_manifest.csv
    config_manifest_rows = [
        {
            "method_id": "random_frozen_seed1",
            "role": "Primary Baseline (Frozen)",
            "provenance": "Frozen Task A-J canonical selection (reused from Task L)",
            "parameters": "seed=1; rng=gatelock:select:c432:1",
            "splits_used_for_selection": "none (input-independent)",
            "splits_used_for_tuning": "none",
            "held_out_test_access": "evaluation_only",
            "g_values": "8,16,32,64",
            "artifact_root": "generated/c432/g{08,16,32,64}",
        },
        {
            "method_id": "greedy_ref",
            "role": "Reference Baseline (Clean Implementation)",
            "provenance": "New Task M implementation (separate from unavailable archived c880_greedy_select.py)",
            "parameters": "objective=incremental_t2_bc_pct; tie_break=min_source_gate_index",
            "splits_used_for_selection": "train (10,000)",
            "splits_used_for_tuning": "none (lambda=0.0, alpha=0.0)",
            "held_out_test_access": "evaluation_only (after freeze)",
            "g_values": "8,16,32,64",
            "artifact_root": "novelty_v1/generated/greedy_ref/c432/g{08,16,32,64}",
        },
        {
            "method_id": "gen_aware",
            "role": "Proposed Method",
            "provenance": "New Task M implementation (5-fold variance & PO-entropy regularized incremental selector)",
            "parameters": (
                f"k_folds=5; lambda={frozen['gen_aware']['lambda']}; "
                f"alpha={frozen['gen_aware']['alpha']}; tie_break=min_source_gate_index"
            ),
            "splits_used_for_selection": "train (10,000 in 5x2k folds)",
            "splits_used_for_tuning": "val (5,000; grid={0.5,2,5}x{1,5,10})",
            "held_out_test_access": "evaluation_only (after freeze)",
            "g_values": "8,16,32,64",
            "artifact_root": "novelty_v1/generated/gen_aware/c432/g{08,16,32,64}",
        },
    ]
    for s in sec_seeds:
        config_manifest_rows.append(
            {
                "method_id": f"random_seed{s}",
                "role": "Secondary Variability Study",
                "provenance": "Fresh random seed using baseline shuffle scheme",
                "parameters": f"seed={s}; rng=gatelock:select:c432:{s}",
                "splits_used_for_selection": "none (input-independent)",
                "splits_used_for_tuning": "none",
                "held_out_test_access": "evaluation_only",
                "g_values": "8,16,32,64",
                "artifact_root": f"novelty_v1/generated/random_seed{s}/c432/g{{08,16,32,64}}",
            }
        )
    _write_csv(
        TASK_M_DIR / "comparison_configuration_manifest.csv",
        list(config_manifest_rows[0].keys()),
        config_manifest_rows,
    )

    # 4. Compute Primary Comparative Metrics + Generalization + Subset Variation
    # Reuse Task L metrics for random_frozen_seed1 + compute subset std (no full metric recompute!)
    task_l_metrics = _read_csv(TASK_L_DIR / "c432_random_baseline_metrics.csv")
    task_l_gen = _read_csv(TASK_L_DIR / "generalization_summary.csv")

    comp_metric_rows = []
    for row in task_l_metrics:
        g = int(row["g"])
        split_name = row["split"]
        if split_name in ("train", "val", "test"):
            sub_disp = _subset_dispersion(circ, seed1_lock_maps[g], vector_splits[split_name], base_seed)
            t2_vc_sd = sub_disp["t2_vc_pct_std_across_subsets"]
            t2_bc_sd = sub_disp["t2_bc_pct_std_across_subsets"]
            t3_sd = sub_disp["t3_mean_bc_pct_std_across_subsets"]
        else:
            t2_vc_sd, t2_bc_sd, t3_sd = "", "", ""
        comp_metric_rows.append(
            {
                "method": "random_frozen_seed1",
                "benchmark": row["benchmark"],
                "g": g,
                "split": split_name,
                "vector_count": int(row["vector_count"]),
                "t1_status": row["t1_status"],
                "t2_vc_pct": float(row["t2_vc_pct"]),
                "t2_bc_pct": float(row["t2_bc_pct"]),
                "t2_active_pos": row["t2_active_pos"],
                "t2_po_bc_std_pct": float(row["t2_po_bc_std_pct"]),
                "t2_po_norm_entropy": float(row["t2_po_norm_entropy"]),
                "t2_vc_subset5_std_pct": t2_vc_sd,
                "t2_bc_subset5_std_pct": t2_bc_sd,
                "t3_mean_vc_pct": float(row["t3_mean_vc_pct"]),
                "t3_mean_bc_pct": float(row["t3_mean_bc_pct"]),
                "t3_min_bc_pct": float(row["t3_min_bc_pct"]),
                "t3_max_bc_pct": float(row["t3_max_bc_pct"]),
                "t3_zero_impact_gates": int(row["t3_zero_impact_gates"]),
                "t3_mean_bc_subset5_std_pct": t3_sd,
                "t4_vc_pct": float(row["t4_vc_pct"]),
                "t4_bc_pct": float(row["t4_bc_pct"]),
                "t4_pattern_hex": row["t4_pattern_hex"],
                "evidence_source": "reused_from_task_l",
            }
        )

    py_cache: dict[tuple[str, int, str], dict] = {}
    subset_cache: dict[tuple[str, int, str], dict] = {}
    method_selections_64 = {
        "greedy_ref": greedy_64,
        "gen_aware": gen_64,
    }

    for method_id, sel_64 in method_selections_64.items():
        for g in gate_counts:
            lock_map = {gate.output: idx for idx, gate in enumerate(sel_64[:g])}
            for split_name in ("train", "val", "test", "historical_baseline"):
                t_py = time.monotonic()
                py_res = ec_mod.evaluate_python_split(
                    circ, lock_map, vector_splits[split_name], "c432", base_seed
                )
                py_cache[(method_id, g, split_name)] = py_res
                if split_name in ("train", "val", "test"):
                    sub_disp = _subset_dispersion(circ, lock_map, vector_splits[split_name], base_seed)
                    subset_cache[(method_id, g, split_name)] = sub_disp
                    t2_vc_sd = sub_disp["t2_vc_pct_std_across_subsets"]
                    t2_bc_sd = sub_disp["t2_bc_pct_std_across_subsets"]
                    t3_sd = sub_disp["t3_mean_bc_pct_std_across_subsets"]
                else:
                    t2_vc_sd, t2_bc_sd, t3_sd = "", "", ""

                runtime_rows.append(
                    {
                        "stage": "python_fault_eval",
                        "method": method_id,
                        "target": f"c432_g{g}_{split_name}",
                        "seconds": round(time.monotonic() - t_py, 4),
                        "status": "PASS" if py_res["t1"]["pass"] else "FAIL",
                    }
                )
                comp_metric_rows.append(
                    {
                        "method": method_id,
                        "benchmark": "c432",
                        "g": g,
                        "split": split_name,
                        "vector_count": py_res["vector_count"],
                        "t1_status": "PASS" if py_res["t1"]["pass"] else "FAIL",
                        "t2_vc_pct": round(py_res["t2"]["vc_pct"], 4),
                        "t2_bc_pct": round(py_res["t2"]["bc_pct"], 4),
                        "t2_active_pos": f"{py_res['t2']['active_pos']}/{npo}",
                        "t2_po_bc_std_pct": round(py_res["t2"]["po_bc_std_pct"], 4),
                        "t2_po_norm_entropy": round(py_res["t2"]["po_norm_entropy"], 4),
                        "t2_vc_subset5_std_pct": t2_vc_sd,
                        "t2_bc_subset5_std_pct": t2_bc_sd,
                        "t3_mean_vc_pct": round(py_res["t3"]["mean_vc_pct"], 4),
                        "t3_mean_bc_pct": round(py_res["t3"]["mean_bc_pct"], 4),
                        "t3_min_bc_pct": round(py_res["t3"]["min_bc_pct"], 4),
                        "t3_max_bc_pct": round(py_res["t3"]["max_bc_pct"], 4),
                        "t3_zero_impact_gates": py_res["t3"]["zero_impact_gates"],
                        "t3_mean_bc_subset5_std_pct": t3_sd,
                        "t4_vc_pct": round(py_res["t4"]["vc_pct"], 4),
                        "t4_bc_pct": round(py_res["t4"]["bc_pct"], 4),
                        "t4_pattern_hex": py_res["t4"]["pattern_hex"],
                        "evidence_source": "new_task_m",
                    }
                )

    _write_csv(
        TASK_M_DIR / "comparative_metrics.csv",
        list(comp_metric_rows[0].keys()),
        comp_metric_rows,
    )

    # Build generalization_summary.csv combining Task L seed-1 + new greedy_ref & gen_aware
    gen_rows = []
    for r in task_l_gen:
        gen_rows.append(
            {
                "method": "random_frozen_seed1",
                "benchmark": r["benchmark"],
                "g": int(r["g"]),
                "metric": r["metric"],
                "train_val": float(r["train_val"]),
                "val_val": float(r["val_val"]),
                "test_val": float(r["test_val"]),
                "historical_20k_val": float(r["historical_20k_val"]),
                "gap_train_minus_test": float(r["gap_train_minus_test"]),
                "abs_gap_train_test": float(r["abs_gap_train_test"]),
                "gap_val_minus_test": float(r["gap_val_minus_test"]),
                "abs_gap_val_test": float(r["abs_gap_val_test"]),
                "gap_train_minus_val": float(r["gap_train_minus_val"]),
                "evidence_source": "reused_from_task_l",
            }
        )
    for method_id in ("greedy_ref", "gen_aware"):
        for g in gate_counts:
            tr = py_cache[(method_id, g, "train")]
            va = py_cache[(method_id, g, "val")]
            te = py_cache[(method_id, g, "test")]
            hi = py_cache[(method_id, g, "historical_baseline")]
            metric_tuples = [
                ("t2_vc_pct", tr["t2"]["vc_pct"], va["t2"]["vc_pct"], te["t2"]["vc_pct"], hi["t2"]["vc_pct"]),
                ("t2_bc_pct", tr["t2"]["bc_pct"], va["t2"]["bc_pct"], te["t2"]["bc_pct"], hi["t2"]["bc_pct"]),
                ("t2_po_norm_entropy", tr["t2"]["po_norm_entropy"], va["t2"]["po_norm_entropy"], te["t2"]["po_norm_entropy"], hi["t2"]["po_norm_entropy"]),
                ("t3_mean_vc_pct", tr["t3"]["mean_vc_pct"], va["t3"]["mean_vc_pct"], te["t3"]["mean_vc_pct"], hi["t3"]["mean_vc_pct"]),
                ("t3_mean_bc_pct", tr["t3"]["mean_bc_pct"], va["t3"]["mean_bc_pct"], te["t3"]["mean_bc_pct"], hi["t3"]["mean_bc_pct"]),
                ("t4_vc_pct", tr["t4"]["vc_pct"], va["t4"]["vc_pct"], te["t4"]["vc_pct"], hi["t4"]["vc_pct"]),
                ("t4_bc_pct", tr["t4"]["bc_pct"], va["t4"]["bc_pct"], te["t4"]["bc_pct"], hi["t4"]["bc_pct"]),
            ]
            for mname, v_tr, v_va, v_te, v_hi in metric_tuples:
                gen_rows.append(
                    {
                        "method": method_id,
                        "benchmark": "c432",
                        "g": g,
                        "metric": mname,
                        "train_val": round(v_tr, 4),
                        "val_val": round(v_va, 4),
                        "test_val": round(v_te, 4),
                        "historical_20k_val": round(v_hi, 4),
                        "gap_train_minus_test": round(v_tr - v_te, 4),
                        "abs_gap_train_test": round(abs(v_tr - v_te), 4),
                        "gap_val_minus_test": round(v_va - v_te, 4),
                        "abs_gap_val_test": round(abs(v_va - v_te), 4),
                        "gap_train_minus_val": round(v_tr - v_va, 4),
                        "evidence_source": "new_task_m",
                    }
                )
    _write_csv(
        TASK_M_DIR / "generalization_summary.csv",
        list(gen_rows[0].keys()),
        gen_rows,
    )

    # 5. Secondary Random Seed Variability Study (seeds 1..5 across train, val, test)
    seed_var_rows = []
    # Seed 1 rows reused from Task L
    for r in task_l_metrics:
        if r["split"] in ("train", "val", "test"):
            seed_var_rows.append(
                {
                    "row_type": "per_seed",
                    "seed": "1",
                    "g": int(r["g"]),
                    "split": r["split"],
                    "t1_status": r["t1_status"],
                    "t2_vc_pct": float(r["t2_vc_pct"]),
                    "t2_bc_pct": float(r["t2_bc_pct"]),
                    "t2_po_norm_entropy": float(r["t2_po_norm_entropy"]),
                    "t3_mean_bc_pct": float(r["t3_mean_bc_pct"]),
                    "t4_vc_pct": float(r["t4_vc_pct"]),
                    "t4_bc_pct": float(r["t4_bc_pct"]),
                    "evidence_source": "reused_from_task_l",
                }
            )
    for s in sec_seeds:
        sel_s = sec_selections[s]
        for g in gate_counts:
            lock_map = {gate.output: idx for idx, gate in enumerate(sel_s[:g])}
            for split_name in ("train", "val", "test"):
                t_py = time.monotonic()
                py_res = ec_mod.evaluate_python_split(
                    circ, lock_map, vector_splits[split_name], "c432", s
                )
                py_cache[(f"random_seed{s}", g, split_name)] = py_res
                runtime_rows.append(
                    {
                        "stage": "python_fault_eval_sec_seed",
                        "method": f"random_seed{s}",
                        "target": f"c432_g{g}_{split_name}",
                        "seconds": round(time.monotonic() - t_py, 4),
                        "status": "PASS" if py_res["t1"]["pass"] else "FAIL",
                    }
                )
                seed_var_rows.append(
                    {
                        "row_type": "per_seed",
                        "seed": str(s),
                        "g": g,
                        "split": split_name,
                        "t1_status": "PASS" if py_res["t1"]["pass"] else "FAIL",
                        "t2_vc_pct": round(py_res["t2"]["vc_pct"], 4),
                        "t2_bc_pct": round(py_res["t2"]["bc_pct"], 4),
                        "t2_po_norm_entropy": round(py_res["t2"]["po_norm_entropy"], 4),
                        "t3_mean_bc_pct": round(py_res["t3"]["mean_bc_pct"], 4),
                        "t4_vc_pct": round(py_res["t4"]["vc_pct"], 4),
                        "t4_bc_pct": round(py_res["t4"]["bc_pct"], 4),
                        "evidence_source": "new_task_m",
                    }
                )

    # Add 5-seed aggregate stats (mean, sample_std, min, max) per (g, split)
    agg_rows = []
    for g in gate_counts:
        for split_name in ("train", "val", "test"):
            sub = [
                r for r in seed_var_rows
                if r["row_type"] == "per_seed" and r["g"] == g and r["split"] == split_name
            ]
            for stat_label, fn in (
                ("5seed_mean", lambda xs: statistics.mean(xs)),
                ("5seed_std", lambda xs: statistics.stdev(xs)),
                ("5seed_min", lambda xs: min(xs)),
                ("5seed_max", lambda xs: max(xs)),
            ):
                agg_rows.append(
                    {
                        "row_type": stat_label,
                        "seed": "1..5",
                        "g": g,
                        "split": split_name,
                        "t1_status": "PASS",
                        "t2_vc_pct": round(fn([r["t2_vc_pct"] for r in sub]), 4),
                        "t2_bc_pct": round(fn([r["t2_bc_pct"] for r in sub]), 4),
                        "t2_po_norm_entropy": round(fn([r["t2_po_norm_entropy"] for r in sub]), 4),
                        "t3_mean_bc_pct": round(fn([r["t3_mean_bc_pct"] for r in sub]), 4),
                        "t4_vc_pct": round(fn([r["t4_vc_pct"] for r in sub]), 4),
                        "t4_bc_pct": round(fn([r["t4_bc_pct"] for r in sub]), 4),
                        "evidence_source": "aggregated_1_to_5",
                    }
                )
    seed_var_rows.extend(agg_rows)
    _write_csv(
        TASK_M_DIR / "random_seed_variability.csv",
        list(seed_var_rows[0].keys()),
        seed_var_rows,
    )

    # 6. Sequential Icarus Packed RTL Verification (--jobs 1) & Python Cross-Check
    func_rows = []
    # Reuse Task L seed-1 48 functional verification rows
    for r in _read_csv(TASK_L_DIR / "functional_verification_summary.csv"):
        func_rows.append(
            {
                "method": "random_frozen_seed1",
                "config": r["config"],
                "split": r["split"],
                "test": r["test"],
                "vector_count": int(r["vector_count"]),
                "rtl_status": r["rtl_status"],
                "compile_exit": r["compile_exit"],
                "compile_attempts": int(r["compile_attempts"]),
                "sim_exit": r["sim_exit"],
                "rtl_mismatch_vectors_sum": r["rtl_mismatch_vectors_sum"],
                "rtl_mismatch_bits_sum": r["rtl_mismatch_bits_sum"],
                "py_mismatch_vectors_sum": r["py_mismatch_vectors_sum"],
                "py_mismatch_bits_sum": r["py_mismatch_bits_sum"],
                "python_rtl_match": r["python_rtl_match"],
                "compile_seconds": float(r["compile_seconds"]),
                "sim_seconds": float(r["sim_seconds"]),
                "evidence_source": "reused_from_task_l",
                "sim_log": r["sim_log"],
            }
        )

    # New sequential RTL sim for greedy_ref & gen_aware across train, val, test
    for method_id, sel_64 in method_selections_64.items():
        for g in gate_counts:
            lock_map = {gate.output: idx for idx, gate in enumerate(sel_64[:g])}
            for split_name in ("train", "val", "test"):
                sim_dir = OUT_RES_DIR / "sim" / method_id / f"g{g:02d}" / split_name
                t_sim = time.monotonic()
                sim_res = ec_mod.run_icarus_packed_sim(
                    circ, lock_map, vector_splits[split_name], "c432", g, base_seed, sim_dir
                )
                runtime_rows.append(
                    {
                        "stage": "icarus_packed_sim_seq",
                        "method": method_id,
                        "target": f"c432_g{g}_{split_name}",
                        "seconds": round(time.monotonic() - t_sim, 4),
                        "status": sim_res["status"],
                    }
                )
                func_rows.extend(
                    _extract_sim_check(sim_res, py_cache[(method_id, g, split_name)], g, method_id, split_name)
                )

    # New sequential RTL sim on held-out test for secondary random seeds 2..5
    for s in sec_seeds:
        method_id = f"random_seed{s}"
        sel_s = sec_selections[s]
        for g in gate_counts:
            lock_map = {gate.output: idx for idx, gate in enumerate(sel_s[:g])}
            sim_dir = OUT_RES_DIR / "sim" / method_id / f"g{g:02d}" / "test"
            t_sim = time.monotonic()
            sim_res = ec_mod.run_icarus_packed_sim(
                circ, lock_map, vector_splits["test"], "c432", g, s, sim_dir
            )
            runtime_rows.append(
                {
                    "stage": "icarus_packed_sim_seq",
                    "method": method_id,
                    "target": f"c432_g{g}_test",
                    "seconds": round(time.monotonic() - t_sim, 4),
                    "status": sim_res["status"],
                }
            )
            func_rows.extend(
                _extract_sim_check(sim_res, py_cache[(method_id, g, "test")], g, method_id, "test")
            )

    _write_csv(
        TASK_M_DIR / "functional_verification_summary.csv",
        list(func_rows[0].keys()),
        func_rows,
    )

    # 7. Yosys Formal Equivalence Verification
    formal_rows = []
    for r in _read_csv(TASK_L_DIR / "formal_verification_summary.csv"):
        formal_rows.append(
            {
                "method": "random_frozen_seed1" if r["config"] != "c432_orig" else "baseline_orig",
                "config": r["config"],
                "check_type": r["check_type"],
                "case": r["case"],
                "status": r["status"],
                "exit_code": int(r["exit_code"]),
                "seconds": round(float(r["seconds"]), 4),
                "evidence_source": "reused_from_task_l",
                "log_path": r["log_path"],
            }
        )

    orig_sv = ROOT / "generated" / "c432" / "c432_orig.sv"
    for method_id in ("greedy_ref", "gen_aware"):
        for g in gate_counts:
            g_dir = variant_dirs[method_id][g]
            locked_bench_p = g_dir / f"c432_g{g}_locked.bench"
            open_sv = g_dir / f"c432_g{g}_open.sv"
            top_sv = g_dir / f"c432_g{g}_top.sv"
            fix_sv = g_dir / f"c432_g{g}_activity_fixture.sv"

            locked_circ = bench_mod.parse(locked_bench_p, allow_key_ports=True)
            nkey = 2 * g
            miter_open = ver_mod.primitives(locked_circ, npi, "bench_ref") + _miter_pair(
                "bench_ref", f"c432_g{g}_open", npi, npo, nkey=nkey
            )
            f_open = ec_mod.run_yosys_formal_case(
                f"{method_id}_c432_g{g}_open_bench",
                [*ec_mod.GATE_RTL_SOURCES, open_sv],
                miter_open,
                OUT_RES_DIR / "formal" / method_id / f"c432_g{g}_open_bench",
            )
            formal_rows.append(
                {
                    "method": method_id,
                    "config": f"c432_g{g}",
                    "check_type": "open_bench",
                    "case": f_open["case"],
                    "status": f_open["status"],
                    "exit_code": f_open["exit_code"],
                    "seconds": round(f_open["seconds"], 4),
                    "evidence_source": "new_task_m",
                    "log_path": f_open["log_path"],
                }
            )
            runtime_rows.append(
                {
                    "stage": "yosys_formal",
                    "method": method_id,
                    "target": f"c432_g{g}_open_bench",
                    "seconds": round(f_open["seconds"], 4),
                    "status": f_open["status"],
                }
            )

            miter_act = _miter_pair("c432_orig", f"c432_g{g}_top", npi, npo)
            f_act = ec_mod.run_yosys_formal_case(
                f"{method_id}_c432_g{g}_activated",
                [orig_sv, *ec_mod.GATE_RTL_SOURCES, ec_mod.KEY_MEM_SOURCE, top_sv],
                miter_act,
                OUT_RES_DIR / "formal" / method_id / f"c432_g{g}_activated",
            )
            formal_rows.append(
                {
                    "method": method_id,
                    "config": f"c432_g{g}",
                    "check_type": "activated",
                    "case": f_act["case"],
                    "status": f_act["status"],
                    "exit_code": f_act["exit_code"],
                    "seconds": round(f_act["seconds"], 4),
                    "evidence_source": "new_task_m",
                    "log_path": f_act["log_path"],
                }
            )
            runtime_rows.append(
                {
                    "stage": "yosys_formal",
                    "method": method_id,
                    "target": f"c432_g{g}_activated",
                    "seconds": round(f_act["seconds"], 4),
                    "status": f_act["status"],
                }
            )

            miter_fix = _miter_fixture(f"c432_g{g}_top", f"c432_g{g}_activity_fixture", npi, npo, g)
            f_fix = ec_mod.run_yosys_formal_case(
                f"{method_id}_c432_g{g}_single_fault_fixture",
                [*ec_mod.GATE_RTL_SOURCES, ec_mod.KEY_MEM_SOURCE, top_sv, fix_sv],
                miter_fix,
                OUT_RES_DIR / "formal" / method_id / f"c432_g{g}_single_fault_fixture",
            )
            formal_rows.append(
                {
                    "method": method_id,
                    "config": f"c432_g{g}",
                    "check_type": "single_fault_fixture",
                    "case": f_fix["case"],
                    "status": f_fix["status"],
                    "exit_code": f_fix["exit_code"],
                    "seconds": round(f_fix["seconds"], 4),
                    "evidence_source": "new_task_m",
                    "log_path": f_fix["log_path"],
                }
            )
            runtime_rows.append(
                {
                    "stage": "yosys_formal",
                    "method": method_id,
                    "target": f"c432_g{g}_single_fault_fixture",
                    "seconds": round(f_fix["seconds"], 4),
                    "status": f_fix["status"],
                }
            )

    _write_csv(
        TASK_M_DIR / "formal_verification_summary.csv",
        list(formal_rows[0].keys()),
        formal_rows,
    )

    # 8. Generic Yosys Synthesis ($scopeinfo excluded; original/open/activated/fixture separated)
    yosys_rows = []
    task_l_yosys = _read_csv(TASK_L_DIR / "yosys_resource_summary.csv")
    orig_logic_cells = int(task_l_yosys[0]["logic_cells"])

    for r in task_l_yosys:
        yosys_rows.append(
            {
                "method": "baseline_orig" if int(r["g"]) == 0 else "random_frozen_seed1",
                "variant_id": r["variant_id"],
                "circuit_role": r["circuit_role"],
                "benchmark": r["benchmark"],
                "g": int(r["g"]),
                "status": r["status"],
                "raw_total_cells": int(r["raw_total_cells"]),
                "scopeinfo_cells_excluded": int(r["scopeinfo_cells_excluded"]),
                "logic_cells": int(r["logic_cells"]),
                "logic_delta_vs_orig": int(r["logic_delta_vs_orig"]),
                "logic_overhead_pct": float(r["logic_overhead_pct"]),
                "wires": int(r["wires"]),
                "wire_bits": int(r["wire_bits"]),
                "ports": int(r["ports"]),
                "port_bits": int(r["port_bits"]),
                "seconds": float(r["seconds"]),
                "cell_breakdown_json": r["cell_breakdown_json"],
                "evidence_source": "reused_from_task_l",
                "log_path": r["log_path"],
            }
        )

    for method_id in ("greedy_ref", "gen_aware"):
        for g in gate_counts:
            g_dir = variant_dirs[method_id][g]
            variants = [
                (f"c432_g{g}_top", "activated_top_const_folded", [*ec_mod.GATE_RTL_SOURCES, ec_mod.KEY_MEM_SOURCE, g_dir / f"c432_g{g}_top.sv"]),
                (f"c432_g{g}_open", "open_locked_external_keys", [*ec_mod.GATE_RTL_SOURCES, g_dir / f"c432_g{g}_open.sv"]),
                (f"c432_g{g}_activity_fixture", "parameterized_full_hardware", [*ec_mod.GATE_RTL_SOURCES, ec_mod.KEY_MEM_SOURCE, g_dir / f"c432_g{g}_activity_fixture.sv"]),
            ]
            for top_mod, role, srcs in variants:
                sr = ec_mod.run_yosys_synth(
                    f"{method_id}_{top_mod}",
                    srcs,
                    top_mod,
                    OUT_RES_DIR / "yosys_synth" / method_id / top_mod,
                )
                delta = sr["logic_cells"] - orig_logic_cells
                ovh = (delta / orig_logic_cells) * 100.0 if orig_logic_cells else 0.0
                yosys_rows.append(
                    {
                        "method": method_id,
                        "variant_id": top_mod,
                        "circuit_role": role,
                        "benchmark": "c432",
                        "g": g,
                        "status": sr["status"],
                        "raw_total_cells": sr["raw_total_cells"],
                        "scopeinfo_cells_excluded": sr["scopeinfo_cells"],
                        "logic_cells": sr["logic_cells"],
                        "logic_delta_vs_orig": delta,
                        "logic_overhead_pct": round(ovh, 2),
                        "wires": sr["wires"],
                        "wire_bits": sr["wire_bits"],
                        "ports": sr["ports"],
                        "port_bits": sr["port_bits"],
                        "seconds": round(sr["seconds"], 4),
                        "cell_breakdown_json": json.dumps(sr["cell_types"], sort_keys=True),
                        "evidence_source": "new_task_m",
                        "log_path": sr["log_path"],
                    }
                )
                runtime_rows.append(
                    {
                        "stage": "yosys_synth",
                        "method": method_id,
                        "target": top_mod,
                        "seconds": round(sr["seconds"], 4),
                        "status": sr["status"],
                    }
                )

    _write_csv(
        TASK_M_DIR / "yosys_resource_summary.csv",
        list(yosys_rows[0].keys()),
        yosys_rows,
    )

    # 9. Post-execution baseline freeze check (68/68)
    t_s = time.monotonic()
    post_freeze = freeze_mod.verify_manifest(ROOT / cfg["baseline_freeze_manifest"], "post_execution")
    runtime_rows.append(
        {
            "stage": "freeze_check_post",
            "method": "all",
            "target": "baseline_reference_manifest_68",
            "seconds": round(time.monotonic() - t_s, 4),
            "status": "PASS" if post_freeze["all_match"] else "FAIL",
        }
    )

    integrity_rows = pre_freeze["rows"] + post_freeze["rows"]
    _write_csv(TASK_M_DIR / "baseline_integrity.csv", list(integrity_rows[0].keys()), integrity_rows)
    _write_csv(TASK_M_DIR / "execution_runtime_summary.csv", list(runtime_rows[0].keys()), runtime_rows)

    summary = {
        "completed_utc": datetime.now(timezone.utc).isoformat(),
        "total_wall_seconds": round(time.monotonic() - t0_wall, 4),
        "pre_freeze_match": f"{pre_freeze['matched']}/{pre_freeze['total']}",
        "post_freeze_match": f"{post_freeze['matched']}/{post_freeze['total']}",
        "gen_aware_frozen_params": {
            "lambda": frozen["gen_aware"]["lambda"],
            "alpha": frozen["gen_aware"]["alpha"],
            "num_folds": frozen["gen_aware"]["num_folds"],
        },
        "functional_checks_total": len(func_rows),
        "functional_rtl_pass": sum(1 for r in func_rows if r["rtl_status"] == "PASS"),
        "functional_py_rtl_match": sum(1 for r in func_rows if r["python_rtl_match"] == "MATCH"),
        "compile_retry_count": sum(1 for r in func_rows if int(r["compile_attempts"]) > 1) // 4,
        "formal_checks_total": len(formal_rows),
        "formal_pass": sum(1 for r in formal_rows if r["status"] == "PASS_EQUIVALENT"),
        "yosys_synth_total": len(yosys_rows),
        "yosys_synth_pass": sum(1 for r in yosys_rows if r["status"] == "PASS"),
    }
    (OUT_RES_DIR / "task_m_summary.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
