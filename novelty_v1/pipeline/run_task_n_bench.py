#!/usr/bin/env python3
"""Run Task N evaluation, sequential RTL sim, Yosys formal, and Yosys synth for c880 or c1908."""

from __future__ import annotations

import argparse
import csv
import json
import statistics
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "novelty_v1" / "pipeline"))
sys.path.insert(0, str(ROOT / "scripts"))

import bench as bench_mod  # noqa: E402
import dataset_gen as ds_mod  # noqa: E402
import eval_common as ec_mod  # noqa: E402
import verify as ver_mod  # noqa: E402

NOVELTY_CFG = ROOT / "novelty_v1" / "config" / "novelty_v1.json"
FROZEN_M = ROOT / "novelty_v1" / "config" / "task_m_frozen.json"
TASK_N_SELS = ROOT / "novelty_v1" / "config" / "task_n_selections.json"


def _write_csv(path: Path, rows: list[dict]) -> None:
    if not rows:
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)


def _subset_dispersion(
    circ: bench_mod.Circuit,
    lock_indices: dict[str, int],
    vectors: list[str],
    bench_name: str,
    seed: int,
    k_folds: int = 5,
) -> dict:
    n = len(vectors)
    step = n // k_folds
    t2_vcs, t2_bcs, t3_means, t4_vcs, t4_bcs = [], [], [], [], []
    for k in range(k_folds):
        lo = k * step
        hi = n if k == k_folds - 1 else (k + 1) * step
        res = ec_mod.evaluate_python_split(circ, lock_indices, vectors[lo:hi], bench_name, seed)
        t2_vcs.append(res["t2"]["vc_pct"])
        t2_bcs.append(res["t2"]["bc_pct"])
        t3_means.append(res["t3"]["mean_bc_pct"])
        t4_vcs.append(res["t4"]["vc_pct"])
        t4_bcs.append(res["t4"]["bc_pct"])
    return {
        "t2_vc_pct_std_across_subsets": round(statistics.pstdev(t2_vcs), 4),
        "t2_bc_pct_std_across_subsets": round(statistics.pstdev(t2_bcs), 4),
        "t3_mean_bc_pct_std_across_subsets": round(statistics.pstdev(t3_means), 4),
        "t4_vc_pct_std_across_subsets": round(statistics.pstdev(t4_vcs), 4),
        "t4_bc_pct_std_across_subsets": round(statistics.pstdev(t4_bcs), 4),
    }


def _extract_sim_check(
    sim_res: dict, py_res: dict, bench_name: str, g: int, method: str, split: str
) -> list[dict]:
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
                "benchmark": bench_name,
                "method": method,
                "config": f"{bench_name}_g{g}",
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
                "evidence_source": "new_task_n",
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
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--benchmark", choices=("c880", "c1908"), required=True)
    args = parser.parse_args()
    bname = args.benchmark

    t0_wall = time.monotonic()
    cfg = json.loads(NOVELTY_CFG.read_text(encoding="utf-8"))
    sels = json.loads(TASK_N_SELS.read_text(encoding="utf-8"))
    bcfg = cfg["benchmarks"][bname]
    bpath = ROOT / bcfg["bench_path"]
    circ = bench_mod.parse(bpath)
    npi, npo = len(circ.inputs), len(circ.outputs)
    base_seed = int(cfg["baseline_seed"])
    gate_counts = [int(g) for g in cfg["gate_counts"]]
    sec_seeds = [int(s) for s in cfg["secondary_random_seeds"]]

    out_dir = ROOT / "results" / "novelty_v1" / f"task_n_{bname}"
    out_dir.mkdir(parents=True, exist_ok=True)
    runtime_rows = []

    vector_splits = {
        "train": ds_mod.load_vectors(ROOT / f"novelty_v1/datasets/{bname}/train_vectors.mem", npi),
        "val": ds_mod.load_vectors(ROOT / f"novelty_v1/datasets/{bname}/val_vectors.mem", npi),
        "test": ds_mod.load_vectors(ROOT / f"novelty_v1/datasets/{bname}/test_vectors.mem", npi),
        "historical_baseline": ds_mod.load_vectors(ROOT / bcfg["historical_vectors"], npi),
    }

    gate_by_out = {g.output: g for g in bench_mod.candidates(circ)}

    # Load frozen seed-1 selection from generated/<bench>/g64/selection.json
    s1_json = json.loads(
        (ROOT / "generated" / bname / "g64" / "selection.json").read_text(encoding="utf-8")
    )
    seed1_64 = [gate_by_out[item["output"]] for item in s1_json["selected"]]
    greedy_64 = [gate_by_out[out] for out in sels["benchmarks"][bname]["greedy_ref"]["selected_outputs_64"]]
    gen_64 = [gate_by_out[out] for out in sels["benchmarks"][bname]["gen_aware"]["selected_outputs_64"]]

    primary_methods = {
        "random_frozen_seed1": seed1_64,
        "greedy_ref": greedy_64,
        "gen_aware": gen_64,
    }

    # 1. Python fault-response eval + subset dispersion + generalization gaps
    py_cache: dict[tuple[str, int, str], dict] = {}
    comp_metric_rows = []
    gen_rows = []

    for method_id, sel_64 in primary_methods.items():
        for g in gate_counts:
            lock_map = {gate.output: idx for idx, gate in enumerate(sel_64[:g])}
            for split_name in ("train", "val", "test", "historical_baseline"):
                t_py = time.monotonic()
                py_res = ec_mod.evaluate_python_split(
                    circ, lock_map, vector_splits[split_name], bname, base_seed
                )
                py_cache[(method_id, g, split_name)] = py_res
                if split_name in ("train", "val", "test"):
                    sub_disp = _subset_dispersion(
                        circ, lock_map, vector_splits[split_name], bname, base_seed
                    )
                    t2_vc_sd = sub_disp["t2_vc_pct_std_across_subsets"]
                    t2_bc_sd = sub_disp["t2_bc_pct_std_across_subsets"]
                    t3_sd = sub_disp["t3_mean_bc_pct_std_across_subsets"]
                else:
                    t2_vc_sd, t2_bc_sd, t3_sd = "", "", ""

                runtime_rows.append(
                    {
                        "benchmark": bname,
                        "stage": "python_fault_eval",
                        "method": method_id,
                        "target": f"{bname}_g{g}_{split_name}",
                        "seconds": round(time.monotonic() - t_py, 4),
                        "status": "PASS" if py_res["t1"]["pass"] else "FAIL",
                    }
                )
                comp_metric_rows.append(
                    {
                        "method": method_id,
                        "benchmark": bname,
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
                        "evidence_source": "new_task_n",
                    }
                )

            tr = py_cache[(method_id, g, "train")]
            va = py_cache[(method_id, g, "val")]
            te = py_cache[(method_id, g, "test")]
            hi = py_cache[(method_id, g, "historical_baseline")]
            for mname, v_tr, v_va, v_te, v_hi in (
                ("t2_vc_pct", tr["t2"]["vc_pct"], va["t2"]["vc_pct"], te["t2"]["vc_pct"], hi["t2"]["vc_pct"]),
                ("t2_bc_pct", tr["t2"]["bc_pct"], va["t2"]["bc_pct"], te["t2"]["bc_pct"], hi["t2"]["bc_pct"]),
                ("t2_po_norm_entropy", tr["t2"]["po_norm_entropy"], va["t2"]["po_norm_entropy"], te["t2"]["po_norm_entropy"], hi["t2"]["po_norm_entropy"]),
                ("t3_mean_vc_pct", tr["t3"]["mean_vc_pct"], va["t3"]["mean_vc_pct"], te["t3"]["mean_vc_pct"], hi["t3"]["mean_vc_pct"]),
                ("t3_mean_bc_pct", tr["t3"]["mean_bc_pct"], va["t3"]["mean_bc_pct"], te["t3"]["mean_bc_pct"], hi["t3"]["mean_bc_pct"]),
                ("t4_vc_pct", tr["t4"]["vc_pct"], va["t4"]["vc_pct"], te["t4"]["vc_pct"], hi["t4"]["vc_pct"]),
                ("t4_bc_pct", tr["t4"]["bc_pct"], va["t4"]["bc_pct"], te["t4"]["bc_pct"], hi["t4"]["bc_pct"]),
            ):
                gen_rows.append(
                    {
                        "method": method_id,
                        "benchmark": bname,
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
                        "evidence_source": "new_task_n",
                    }
                )

    # 2. Secondary Random Seed Variability (seeds 1..5 Python train/val/test)
    seed_var_rows = []
    sec_selections: dict[int, list[bench_mod.Gate]] = {1: seed1_64}
    for s in sec_seeds:
        sec_selections[s] = [
            gate_by_out[out]
            for out in sels["benchmarks"][bname]["secondary_random_outputs_64"][str(s)]
        ]

    for s in [1, *sec_seeds]:
        sel_s = sec_selections[s]
        for g in gate_counts:
            lock_map = {gate.output: idx for idx, gate in enumerate(sel_s[:g])}
            for split_name in ("train", "val", "test"):
                if s == 1:
                    py_res = py_cache[("random_frozen_seed1", g, split_name)]
                    src_tag = "from_primary_seed1"
                else:
                    t_py = time.monotonic()
                    py_res = ec_mod.evaluate_python_split(
                        circ, lock_map, vector_splits[split_name], bname, s
                    )
                    py_cache[(f"random_seed{s}", g, split_name)] = py_res
                    src_tag = "new_task_n"
                    runtime_rows.append(
                        {
                            "benchmark": bname,
                            "stage": "python_fault_eval_sec_seed",
                            "method": f"random_seed{s}",
                            "target": f"{bname}_g{g}_{split_name}",
                            "seconds": round(time.monotonic() - t_py, 4),
                            "status": "PASS" if py_res["t1"]["pass"] else "FAIL",
                        }
                    )
                seed_var_rows.append(
                    {
                        "benchmark": bname,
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
                        "evidence_source": src_tag,
                    }
                )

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
                seed_var_rows.append(
                    {
                        "benchmark": bname,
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

    # 3. Sequential Icarus Packed RTL Verification (--jobs 1) & Python Cross-Check
    func_rows = []
    for method_id, sel_64 in primary_methods.items():
        for g in gate_counts:
            lock_map = {gate.output: idx for idx, gate in enumerate(sel_64[:g])}
            for split_name in ("train", "val", "test"):
                sim_dir = out_dir / "sim" / method_id / f"g{g:02d}" / split_name
                t_sim = time.monotonic()
                sim_res = ec_mod.run_icarus_packed_sim(
                    circ, lock_map, vector_splits[split_name], bname, g, base_seed, sim_dir
                )
                runtime_rows.append(
                    {
                        "benchmark": bname,
                        "stage": "icarus_packed_sim_seq",
                        "method": method_id,
                        "target": f"{bname}_g{g}_{split_name}",
                        "seconds": round(time.monotonic() - t_sim, 4),
                        "status": sim_res["status"],
                    }
                )
                func_rows.extend(
                    _extract_sim_check(
                        sim_res, py_cache[(method_id, g, split_name)], bname, g, method_id, split_name
                    )
                )

    for s in sec_seeds:
        method_id = f"random_seed{s}"
        sel_s = sec_selections[s]
        for g in gate_counts:
            lock_map = {gate.output: idx for idx, gate in enumerate(sel_s[:g])}
            sim_dir = out_dir / "sim" / method_id / f"g{g:02d}" / "test"
            t_sim = time.monotonic()
            sim_res = ec_mod.run_icarus_packed_sim(
                circ, lock_map, vector_splits["test"], bname, g, s, sim_dir
            )
            runtime_rows.append(
                {
                    "benchmark": bname,
                    "stage": "icarus_packed_sim_seq",
                    "method": method_id,
                    "target": f"{bname}_g{g}_test",
                    "seconds": round(time.monotonic() - t_sim, 4),
                    "status": sim_res["status"],
                }
            )
            func_rows.extend(
                _extract_sim_check(sim_res, py_cache[(method_id, g, "test")], bname, g, method_id, "test")
            )

    # 4. Yosys Formal Equivalence Verification (38 checks per benchmark)
    formal_rows = []
    orig_sv = ROOT / "generated" / bname / f"{bname}_orig.sv"
    bench_orig_prims = ver_mod.primitives(circ, npi, "bench_ref")

    if bname == "c880":
        ref_sv = ROOT / "reference" / "rtl" / "c880_orig.sv"
        ref_mod = "c880_orig"
        ref_ports = ", ".join(
            [f".n{inp}(data_i[{idx}])" for idx, inp in enumerate(circ.inputs)]
            + [f".n{out}(b[{idx}])" for idx, out in enumerate(circ.outputs)]
        )
    else:
        ref_sv = ROOT / "reference" / "rtl" / "c1908.v"
        ref_mod = "c1908"
        ref_ports = ", ".join(
            [f".N{inp}(data_i[{idx}])" for idx, inp in enumerate(circ.inputs)]
            + [f".N{out}(b[{idx}])" for idx, out in enumerate(circ.outputs)]
        )

    miter_ref = bench_orig_prims + "\n".join(
        [
            f"module miter(input [{npi - 1}:0] data_i, output mismatch);",
            f"  (* keep *) wire [{npo - 1}:0] a, b;",
            "  bench_ref left(.data_i(data_i), .data_o(a));",
            f"  {ref_mod} right({ref_ports});",
            "  assign mismatch = |(a ^ b);",
            "endmodule",
        ]
    ) + "\n"

    miter_gen = bench_orig_prims + _miter_pair("bench_ref", f"{bname}_orig", npi, npo)
    for label, sv_p, m_sv in (
        ("original_reference", ref_sv, miter_ref),
        ("original_generated", orig_sv, miter_gen),
    ):
        f_res = ec_mod.run_yosys_formal_case(
            f"{bname}_{label}", [sv_p], m_sv, out_dir / "formal" / f"{bname}_{label}"
        )
        formal_rows.append(
            {
                "benchmark": bname,
                "method": "baseline_orig",
                "config": f"{bname}_orig",
                "check_type": label,
                "case": f_res["case"],
                "status": f_res["status"],
                "exit_code": f_res["exit_code"],
                "seconds": round(f_res["seconds"], 4),
                "evidence_source": "new_task_n",
                "log_path": f_res["log_path"],
            }
        )
        runtime_rows.append(
            {
                "benchmark": bname,
                "stage": "yosys_formal",
                "method": "baseline_orig",
                "target": f"{bname}_{label}",
                "seconds": round(f_res["seconds"], 4),
                "status": f_res["status"],
            }
        )

    for method_id in ("random_frozen_seed1", "greedy_ref", "gen_aware"):
        for g in gate_counts:
            if method_id == "random_frozen_seed1":
                g_dir = ROOT / "generated" / bname / f"g{g:02d}"
            else:
                g_dir = ROOT / "novelty_v1" / "generated" / method_id / bname / f"g{g:02d}"
            locked_bench_p = g_dir / f"{bname}_g{g}_locked.bench"
            open_sv = g_dir / f"{bname}_g{g}_open.sv"
            top_sv = g_dir / f"{bname}_g{g}_top.sv"
            fix_sv = g_dir / f"{bname}_g{g}_activity_fixture.sv"

            locked_circ = bench_mod.parse(locked_bench_p, allow_key_ports=True)
            nkey = 2 * g
            miter_open = ver_mod.primitives(locked_circ, npi, "bench_ref") + _miter_pair(
                "bench_ref", f"{bname}_g{g}_open", npi, npo, nkey=nkey
            )
            f_open = ec_mod.run_yosys_formal_case(
                f"{method_id}_{bname}_g{g}_open_bench",
                [*ec_mod.GATE_RTL_SOURCES, open_sv],
                miter_open,
                out_dir / "formal" / method_id / f"{bname}_g{g}_open_bench",
            )
            miter_act = _miter_pair(f"{bname}_orig", f"{bname}_g{g}_top", npi, npo)
            f_act = ec_mod.run_yosys_formal_case(
                f"{method_id}_{bname}_g{g}_activated",
                [orig_sv, *ec_mod.GATE_RTL_SOURCES, ec_mod.KEY_MEM_SOURCE, top_sv],
                miter_act,
                out_dir / "formal" / method_id / f"{bname}_g{g}_activated",
            )
            miter_fix = _miter_fixture(
                f"{bname}_g{g}_top", f"{bname}_g{g}_activity_fixture", npi, npo, g
            )
            f_fix = ec_mod.run_yosys_formal_case(
                f"{method_id}_{bname}_g{g}_single_fault_fixture",
                [*ec_mod.GATE_RTL_SOURCES, ec_mod.KEY_MEM_SOURCE, top_sv, fix_sv],
                miter_fix,
                out_dir / "formal" / method_id / f"{bname}_g{g}_single_fault_fixture",
            )

            for ctype, fres in (
                ("open_bench", f_open),
                ("activated", f_act),
                ("single_fault_fixture", f_fix),
            ):
                formal_rows.append(
                    {
                        "benchmark": bname,
                        "method": method_id,
                        "config": f"{bname}_g{g}",
                        "check_type": ctype,
                        "case": fres["case"],
                        "status": fres["status"],
                        "exit_code": fres["exit_code"],
                        "seconds": round(fres["seconds"], 4),
                        "evidence_source": "new_task_n",
                        "log_path": fres["log_path"],
                    }
                )
                runtime_rows.append(
                    {
                        "benchmark": bname,
                        "stage": "yosys_formal",
                        "method": method_id,
                        "target": f"{bname}_g{g}_{ctype}",
                        "seconds": round(fres["seconds"], 4),
                        "status": fres["status"],
                    }
                )

    # 5. Generic Yosys Synthesis (37 checks per benchmark, $scopeinfo excluded)
    yosys_rows = []
    s_orig = ec_mod.run_yosys_synth(
        f"{bname}_orig", [orig_sv], f"{bname}_orig", out_dir / "yosys_synth" / f"{bname}_orig"
    )
    orig_cells = s_orig["logic_cells"]
    yosys_rows.append(
        {
            "method": "baseline_orig",
            "variant_id": f"{bname}_orig",
            "circuit_role": "baseline_original",
            "benchmark": bname,
            "g": 0,
            "status": s_orig["status"],
            "raw_total_cells": s_orig["raw_total_cells"],
            "scopeinfo_cells_excluded": s_orig["scopeinfo_cells"],
            "logic_cells": orig_cells,
            "logic_delta_vs_orig": 0,
            "logic_overhead_pct": 0.0,
            "wires": s_orig["wires"],
            "wire_bits": s_orig["wire_bits"],
            "ports": s_orig["ports"],
            "port_bits": s_orig["port_bits"],
            "seconds": round(s_orig["seconds"], 4),
            "cell_breakdown_json": json.dumps(s_orig["cell_types"], sort_keys=True),
            "evidence_source": "new_task_n",
            "log_path": s_orig["log_path"],
        }
    )
    runtime_rows.append(
        {
            "benchmark": bname,
            "stage": "yosys_synth",
            "method": "baseline_orig",
            "target": f"{bname}_orig",
            "seconds": round(s_orig["seconds"], 4),
            "status": s_orig["status"],
        }
    )

    for method_id in ("random_frozen_seed1", "greedy_ref", "gen_aware"):
        for g in gate_counts:
            if method_id == "random_frozen_seed1":
                g_dir = ROOT / "generated" / bname / f"g{g:02d}"
            else:
                g_dir = ROOT / "novelty_v1" / "generated" / method_id / bname / f"g{g:02d}"
            variants = [
                (f"{bname}_g{g}_top", "activated_top_const_folded", [*ec_mod.GATE_RTL_SOURCES, ec_mod.KEY_MEM_SOURCE, g_dir / f"{bname}_g{g}_top.sv"]),
                (f"{bname}_g{g}_open", "open_locked_external_keys", [*ec_mod.GATE_RTL_SOURCES, g_dir / f"{bname}_g{g}_open.sv"]),
                (f"{bname}_g{g}_activity_fixture", "parameterized_full_hardware", [*ec_mod.GATE_RTL_SOURCES, ec_mod.KEY_MEM_SOURCE, g_dir / f"{bname}_g{g}_activity_fixture.sv"]),
            ]
            for top_mod, role, srcs in variants:
                sr = ec_mod.run_yosys_synth(
                    f"{method_id}_{top_mod}",
                    srcs,
                    top_mod,
                    out_dir / "yosys_synth" / method_id / top_mod,
                )
                delta = sr["logic_cells"] - orig_cells
                ovh = (delta / orig_cells) * 100.0 if orig_cells else 0.0
                yosys_rows.append(
                    {
                        "method": method_id,
                        "variant_id": top_mod,
                        "circuit_role": role,
                        "benchmark": bname,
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
                        "evidence_source": "new_task_n",
                        "log_path": sr["log_path"],
                    }
                )
                runtime_rows.append(
                    {
                        "benchmark": bname,
                        "stage": "yosys_synth",
                        "method": method_id,
                        "target": top_mod,
                        "seconds": round(sr["seconds"], 4),
                        "status": sr["status"],
                    }
                )

    _write_csv(out_dir / "comparative_metrics.csv", comp_metric_rows)
    _write_csv(out_dir / "generalization_summary.csv", gen_rows)
    _write_csv(out_dir / "random_seed_variability.csv", seed_var_rows)
    _write_csv(out_dir / "functional_verification_summary.csv", func_rows)
    _write_csv(out_dir / "formal_verification_summary.csv", formal_rows)
    _write_csv(out_dir / "yosys_resource_summary.csv", yosys_rows)
    _write_csv(out_dir / "execution_runtime_summary.csv", runtime_rows)

    summary = {
        "benchmark": bname,
        "completed_utc": datetime.now(timezone.utc).isoformat(),
        "total_wall_seconds": round(time.monotonic() - t0_wall, 4),
        "functional_checks_total": len(func_rows),
        "functional_rtl_pass": sum(1 for r in func_rows if r["rtl_status"] == "PASS"),
        "functional_py_rtl_match": sum(1 for r in func_rows if r["python_rtl_match"] == "MATCH"),
        "compile_retry_count": sum(1 for r in func_rows if int(r["compile_attempts"]) > 1) // 4,
        "formal_checks_total": len(formal_rows),
        "formal_pass": sum(1 for r in formal_rows if r["status"] == "PASS_EQUIVALENT"),
        "yosys_synth_total": len(yosys_rows),
        "yosys_synth_pass": sum(1 for r in yosys_rows if r["status"] == "PASS"),
    }
    (out_dir / "bench_summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
