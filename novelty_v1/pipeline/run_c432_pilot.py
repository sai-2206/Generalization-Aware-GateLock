#!/usr/bin/env python3
"""Run Task L Phase L2 & L3 validation on frozen C432 random baseline (G=8,16,32,64)."""

from __future__ import annotations

import csv
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "novelty_v1" / "pipeline"))
sys.path.insert(0, str(ROOT / "scripts"))

import bench as bench_mod  # noqa: E402
import check_baseline_freeze as freeze_mod  # noqa: E402
import dataset_gen as ds_mod  # noqa: E402
import eval_common as ec_mod  # noqa: E402
import verify as ver_mod  # noqa: E402

NOVELTY_CFG = ROOT / "novelty_v1" / "config" / "novelty_v1.json"
PILOT_RES_DIR = ROOT / "results" / "novelty_v1" / "c432_pilot"
TASK_L_DIR = ROOT / "results" / "task_l_novelty_pilot"


def _write_csv(path: Path, fieldnames: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)


def _extract_sim_check(sim_res: dict, py_res: dict, g: int, bench: str, split: str) -> list[dict]:
    """Compare Icarus sim.log lines against Python bit-parallel model results."""
    raw_text = "\n".join(sim_res.get("raw_lines", []))
    # Also inspect parsed_rows or format lines cleanly for logging
    rows_out = []
    # Check if sim_packed prints tabular or key=value lines; verify exact T1, T2, T3, T4 numbers
    for test_id in ("T1", "T2", "T3", "T4"):
        matched = [r for r in sim_res["parsed_rows"] if r["test"] == test_id]
        if test_id == "T1":
            py_mv = py_res["t1"]["mismatch_vectors"]
            py_mb = py_res["t1"]["mismatch_bits"]
        elif test_id == "T2":
            py_mv = py_res["t2"]["mismatch_vectors"]
            py_mb = py_res["t2"]["mismatch_bits"]
        elif test_id == "T4":
            py_mv = py_res["t4"]["mismatch_vectors"]
            py_mb = py_res["t4"]["mismatch_bits"]
        else:
            py_mv = sum(r["mismatch_vectors"] for r in py_res["t3"]["per_gate"])
            py_mb = sum(r["mismatch_bits"] for r in py_res["t3"]["per_gate"])

        if test_id in ("T1", "T2") and len(matched) == 1:
            rtl_mv = matched[0]["mismatch_vectors"]
            rtl_mb = matched[0]["mismatch_bits"]
            cross_ok = (rtl_mv == py_mv) and (rtl_mb == py_mb)
        elif test_id == "T4" and len(matched) >= 1:
            # Fourth T4 line in packed.sv.in corresponds to the seeded random fixed key
            rtl_mv = matched[-1]["mismatch_vectors"]
            rtl_mb = matched[-1]["mismatch_bits"]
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
            rtl_mv = None
            rtl_mb = None
            cross_ok = False

        rows_out.append(
            {
                "config": f"{bench}_g{g}",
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
                "sim_log": sim_res["sim_log"],
            }
        )
    return rows_out


def main() -> int:
    t0_wall = time.monotonic()
    cfg = json.loads(NOVELTY_CFG.read_text(encoding="utf-8"))
    PILOT_RES_DIR.mkdir(parents=True, exist_ok=True)
    TASK_L_DIR.mkdir(parents=True, exist_ok=True)
    logs_dir = TASK_L_DIR / "logs"
    logs_dir.mkdir(parents=True, exist_ok=True)

    runtime_rows = []

    # Step 1: Pre-execution baseline freeze check
    t_s = time.monotonic()
    pre_freeze = freeze_mod.verify_manifest(ROOT / cfg["baseline_freeze_manifest"], "pre_execution")
    runtime_rows.append(
        {
            "stage": "freeze_check_pre",
            "target": "baseline_reference_manifest_68",
            "seconds": round(time.monotonic() - t_s, 4),
            "status": "PASS" if pre_freeze["all_match"] else "FAIL",
        }
    )
    if not pre_freeze["all_match"]:
        raise RuntimeError("Pre-execution baseline integrity check failed!")

    # Step 2: Generate and verify disjoint C432 datasets
    t_s = time.monotonic()
    ds_manifest = ds_mod.verify_c432_splits(cfg, bench_name="c432", generate=True)
    ds_mod.write_dataset_csvs(ds_manifest, TASK_L_DIR)
    runtime_rows.append(
        {
            "stage": "dataset_generation_and_integrity",
            "target": "c432_20k_splits",
            "seconds": round(time.monotonic() - t_s, 4),
            "status": "PASS" if ds_manifest["all_checks_passed"] else "FAIL",
        }
    )
    if not ds_manifest["all_checks_passed"]:
        raise RuntimeError("C432 dataset integrity check failed!")

    # Load C432 circuit and all four vector sets
    bcfg = cfg["benchmarks"]["c432"]
    circ = bench_mod.parse(ROOT / bcfg["bench_path"])
    npi = len(circ.inputs)
    npo = len(circ.outputs)
    seed = int(cfg["baseline_seed"])
    gate_counts = [int(g) for g in cfg["gate_counts"]]

    vector_splits = {
        "train": ds_mod.load_vectors(ROOT / "novelty_v1/datasets/c432/train_vectors.mem", npi),
        "val": ds_mod.load_vectors(ROOT / "novelty_v1/datasets/c432/val_vectors.mem", npi),
        "test": ds_mod.load_vectors(ROOT / "novelty_v1/datasets/c432/test_vectors.mem", npi),
        "historical_baseline": ds_mod.load_vectors(ROOT / bcfg["historical_vectors"], npi),
    }

    # Step 3: Evaluate Python metrics + Sequential Icarus RTL simulation
    metric_rows = []
    func_rows = []
    gen_rows = []
    py_cache: dict[tuple[int, str], dict] = {}

    for g in gate_counts:
        g_dir = ROOT / "generated" / "c432" / f"g{g:02d}"
        sel_json = json.loads((g_dir / "selection.json").read_text(encoding="utf-8"))
        lock_indices = {item["output"]: int(item["index"]) for item in sel_json["selected"]}

        for split_name in ("train", "val", "test", "historical_baseline"):
            t_py = time.monotonic()
            py_res = ec_mod.evaluate_python_split(
                circ, lock_indices, vector_splits[split_name], "c432", seed
            )
            py_sec = time.monotonic() - t_py
            py_cache[(g, split_name)] = py_res
            runtime_rows.append(
                {
                    "stage": "python_fault_eval",
                    "target": f"c432_g{g}_{split_name}",
                    "seconds": round(py_sec, 4),
                    "status": "PASS" if py_res["t1"]["pass"] else "FAIL",
                }
            )

            metric_rows.append(
                {
                    "selector": "random_frozen_seed1",
                    "benchmark": "c432",
                    "g": g,
                    "split": split_name,
                    "vector_count": py_res["vector_count"],
                    "t1_mismatch_vectors": py_res["t1"]["mismatch_vectors"],
                    "t1_mismatch_bits": py_res["t1"]["mismatch_bits"],
                    "t1_status": "PASS" if py_res["t1"]["pass"] else "FAIL",
                    "t2_vc_pct": round(py_res["t2"]["vc_pct"], 4),
                    "t2_bc_pct": round(py_res["t2"]["bc_pct"], 4),
                    "t2_active_pos": f"{py_res['t2']['active_pos']}/{npo}",
                    "t2_po_bc_std_pct": round(py_res["t2"]["po_bc_std_pct"], 4),
                    "t2_po_norm_entropy": round(py_res["t2"]["po_norm_entropy"], 4),
                    "t3_mean_vc_pct": round(py_res["t3"]["mean_vc_pct"], 4),
                    "t3_std_vc_pct": round(py_res["t3"]["std_vc_pct"], 4),
                    "t3_min_vc_pct": round(py_res["t3"]["min_vc_pct"], 4),
                    "t3_max_vc_pct": round(py_res["t3"]["max_vc_pct"], 4),
                    "t3_mean_bc_pct": round(py_res["t3"]["mean_bc_pct"], 4),
                    "t3_std_bc_pct": round(py_res["t3"]["std_bc_pct"], 4),
                    "t3_min_bc_pct": round(py_res["t3"]["min_bc_pct"], 4),
                    "t3_max_bc_pct": round(py_res["t3"]["max_bc_pct"], 4),
                    "t3_zero_impact_gates": py_res["t3"]["zero_impact_gates"],
                    "t4_vc_pct": round(py_res["t4"]["vc_pct"], 4),
                    "t4_bc_pct": round(py_res["t4"]["bc_pct"], 4),
                    "t4_pattern_hex": py_res["t4"]["pattern_hex"],
                }
            )

        # Sequential Icarus packed RTL simulation on train, val, and test (--jobs 1 semantics)
        for split_name in ("train", "val", "test"):
            sim_dir = PILOT_RES_DIR / "sim" / f"g{g:02d}" / split_name
            t_sim = time.monotonic()
            sim_res = ec_mod.run_icarus_packed_sim(
                circ, lock_indices, vector_splits[split_name], "c432", g, seed, sim_dir
            )
            sim_sec = time.monotonic() - t_sim
            runtime_rows.append(
                {
                    "stage": "icarus_packed_sim_seq",
                    "target": f"c432_g{g}_{split_name}",
                    "seconds": round(sim_sec, 4),
                    "status": sim_res["status"],
                }
            )
            func_rows.extend(_extract_sim_check(sim_res, py_cache[(g, split_name)], g, "c432", split_name))

        # Generalization gap calculations across splits
        tr = py_cache[(g, "train")]
        va = py_cache[(g, "val")]
        te = py_cache[(g, "test")]
        hi = py_cache[(g, "historical_baseline")]
        metrics_to_gap = [
            ("t2_vc_pct", tr["t2"]["vc_pct"], va["t2"]["vc_pct"], te["t2"]["vc_pct"], hi["t2"]["vc_pct"]),
            ("t2_bc_pct", tr["t2"]["bc_pct"], va["t2"]["bc_pct"], te["t2"]["bc_pct"], hi["t2"]["bc_pct"]),
            ("t3_mean_vc_pct", tr["t3"]["mean_vc_pct"], va["t3"]["mean_vc_pct"], te["t3"]["mean_vc_pct"], hi["t3"]["mean_vc_pct"]),
            ("t3_mean_bc_pct", tr["t3"]["mean_bc_pct"], va["t3"]["mean_bc_pct"], te["t3"]["mean_bc_pct"], hi["t3"]["mean_bc_pct"]),
            ("t4_vc_pct", tr["t4"]["vc_pct"], va["t4"]["vc_pct"], te["t4"]["vc_pct"], hi["t4"]["vc_pct"]),
            ("t4_bc_pct", tr["t4"]["bc_pct"], va["t4"]["bc_pct"], te["t4"]["bc_pct"], hi["t4"]["bc_pct"]),
        ]
        for mname, v_tr, v_va, v_te, v_hi in metrics_to_gap:
            gen_rows.append(
                {
                    "selector": "random_frozen_seed1",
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
                }
            )

    # Step 4: Yosys Formal Equivalence Verification (14 C432 checks)
    formal_rows = []
    orig_sv = ROOT / "generated" / "c432" / "c432_orig.sv"
    ref_sv = ROOT / "reference" / "rtl" / "c432_orig.sv"
    bench_orig_prims = ver_mod.primitives(circ, npi, "bench_ref")

    def _miter_pair(left_mod: str, right_mod: str, nkey: int = 0) -> str:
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

    # c432 reference & generated original equivalence checks
    ref_ports = ", ".join(
        [f".n{inp}(data_i[{idx}])" for idx, inp in enumerate(circ.inputs)]
        + [f".n{out}(b[{idx}])" for idx, out in enumerate(circ.outputs)]
    )
    miter_ref = bench_orig_prims + "\n".join(
        [
            f"module miter(input [{npi - 1}:0] data_i, output mismatch);",
            f"  (* keep *) wire [{npo - 1}:0] a, b;",
            "  bench_ref left(.data_i(data_i), .data_o(a));",
            f"  c432_orig right({ref_ports});",
            "  assign mismatch = |(a ^ b);",
            "endmodule",
        ]
    ) + "\n"
    for label, sv_path, miter_sv in (
        ("original_reference", ref_sv, miter_ref),
        ("original_generated", orig_sv, bench_orig_prims + _miter_pair("bench_ref", "c432_orig")),
    ):
        f_dir = PILOT_RES_DIR / "formal" / f"c432_{label}"
        f_res = ec_mod.run_yosys_formal_case(f"c432_{label}", [sv_path], miter_sv, f_dir)
        formal_rows.append(
            {
                "config": "c432_orig",
                "check_type": label,
                **f_res,
            }
        )
        runtime_rows.append(
            {
                "stage": "yosys_formal",
                "target": f"c432_{label}",
                "seconds": round(f_res["seconds"], 4),
                "status": f_res["status"],
            }
        )

    for g in gate_counts:
        g_dir = ROOT / "generated" / "c432" / f"g{g:02d}"
        locked_bench_p = g_dir / f"c432_g{g}_locked.bench"
        open_sv = g_dir / f"c432_g{g}_open.sv"
        top_sv = g_dir / f"c432_g{g}_top.sv"
        fix_sv = g_dir / f"c432_g{g}_activity_fixture.sv"

        # 4a. open_bench
        locked_circ = bench_mod.parse(locked_bench_p, allow_key_ports=True)
        nkey = 2 * g
        miter_open = (
            ver_mod.primitives(locked_circ, npi, "bench_ref")
            + _miter_pair("bench_ref", f"c432_g{g}_open", nkey=nkey)
        )
        f_open = ec_mod.run_yosys_formal_case(
            f"c432_g{g}_open_bench",
            [*ec_mod.GATE_RTL_SOURCES, open_sv],
            miter_open,
            PILOT_RES_DIR / "formal" / f"c432_g{g}_open_bench",
        )
        formal_rows.append({"config": f"c432_g{g}", "check_type": "open_bench", **f_open})
        runtime_rows.append(
            {
                "stage": "yosys_formal",
                "target": f"c432_g{g}_open_bench",
                "seconds": round(f_open["seconds"], 4),
                "status": f_open["status"],
            }
        )

        # 4b. activated
        miter_act = _miter_pair("c432_orig", f"c432_g{g}_top")
        f_act = ec_mod.run_yosys_formal_case(
            f"c432_g{g}_activated",
            [orig_sv, *ec_mod.GATE_RTL_SOURCES, ec_mod.KEY_MEM_SOURCE, top_sv],
            miter_act,
            PILOT_RES_DIR / "formal" / f"c432_g{g}_activated",
        )
        formal_rows.append({"config": f"c432_g{g}", "check_type": "activated", **f_act})
        runtime_rows.append(
            {
                "stage": "yosys_formal",
                "target": f"c432_g{g}_activated",
                "seconds": round(f_act["seconds"], 4),
                "status": f_act["status"],
            }
        )

        # 4c. single_fault_fixture
        ninit = 4 * g
        top_mod = f"c432_g{g}_top"
        fix_mod = f"c432_g{g}_activity_fixture"
        lines = [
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
        miter_fix = "\n".join(lines) + "\n"
        f_fix = ec_mod.run_yosys_formal_case(
            f"c432_g{g}_single_fault_fixture",
            [*ec_mod.GATE_RTL_SOURCES, ec_mod.KEY_MEM_SOURCE, top_sv, fix_sv],
            miter_fix,
            PILOT_RES_DIR / "formal" / f"c432_g{g}_single_fault_fixture",
        )
        formal_rows.append({"config": f"c432_g{g}", "check_type": "single_fault_fixture", **f_fix})
        runtime_rows.append(
            {
                "stage": "yosys_formal",
                "target": f"c432_g{g}_single_fault_fixture",
                "seconds": round(f_fix["seconds"], 4),
                "status": f_fix["status"],
            }
        )

    # Step 5: Generic Yosys Synthesis (c432_orig + _top, _open, _activity_fixture)
    synth_results = []
    s_orig = ec_mod.run_yosys_synth(
        "c432_orig",
        [orig_sv],
        "c432_orig",
        PILOT_RES_DIR / "yosys_synth" / "c432_orig",
    )
    orig_logic_cells = s_orig["logic_cells"]
    synth_results.append(("c432_orig", "baseline_original", 0, s_orig))
    runtime_rows.append(
        {
            "stage": "yosys_synth",
            "target": "c432_orig",
            "seconds": round(s_orig["seconds"], 4),
            "status": s_orig["status"],
        }
    )

    for g in gate_counts:
        g_dir = ROOT / "generated" / "c432" / f"g{g:02d}"
        variants = [
            (f"c432_g{g}_top", "activated_top_const_folded", [ *ec_mod.GATE_RTL_SOURCES, ec_mod.KEY_MEM_SOURCE, g_dir / f"c432_g{g}_top.sv" ]),
            (f"c432_g{g}_open", "open_locked_external_keys", [ *ec_mod.GATE_RTL_SOURCES, g_dir / f"c432_g{g}_open.sv" ]),
            (f"c432_g{g}_activity_fixture", "parameterized_full_hardware", [ *ec_mod.GATE_RTL_SOURCES, ec_mod.KEY_MEM_SOURCE, g_dir / f"c432_g{g}_activity_fixture.sv" ]),
        ]
        for top_mod, role, srcs in variants:
            sr = ec_mod.run_yosys_synth(
                top_mod, srcs, top_mod, PILOT_RES_DIR / "yosys_synth" / top_mod
            )
            synth_results.append((top_mod, role, g, sr))
            runtime_rows.append(
                {
                    "stage": "yosys_synth",
                    "target": top_mod,
                    "seconds": round(sr["seconds"], 4),
                    "status": sr["status"],
                }
            )

    yosys_rows = []
    for top_mod, role, g, sr in synth_results:
        delta = sr["logic_cells"] - orig_logic_cells
        ovh = (delta / orig_logic_cells) * 100.0 if orig_logic_cells else 0.0
        yosys_rows.append(
            {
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
                "log_path": sr["log_path"],
            }
        )

    # Step 6: Post-execution baseline freeze check
    t_s = time.monotonic()
    post_freeze = freeze_mod.verify_manifest(ROOT / cfg["baseline_freeze_manifest"], "post_execution")
    runtime_rows.append(
        {
            "stage": "freeze_check_post",
            "target": "baseline_reference_manifest_68",
            "seconds": round(time.monotonic() - t_s, 4),
            "status": "PASS" if post_freeze["all_match"] else "FAIL",
        }
    )

    # Combine pre and post baseline integrity rows
    integrity_rows = pre_freeze["rows"] + post_freeze["rows"]

    # Write all CSV deliverables under TASK_L_DIR
    _write_csv(
        TASK_L_DIR / "c432_random_baseline_metrics.csv",
        list(metric_rows[0].keys()),
        metric_rows,
    )
    _write_csv(
        TASK_L_DIR / "functional_verification_summary.csv",
        list(func_rows[0].keys()),
        func_rows,
    )
    _write_csv(
        TASK_L_DIR / "formal_verification_summary.csv",
        list(formal_rows[0].keys()),
        formal_rows,
    )
    _write_csv(
        TASK_L_DIR / "yosys_resource_summary.csv",
        list(yosys_rows[0].keys()),
        yosys_rows,
    )
    _write_csv(
        TASK_L_DIR / "generalization_summary.csv",
        list(gen_rows[0].keys()),
        gen_rows,
    )
    _write_csv(
        TASK_L_DIR / "baseline_integrity.csv",
        list(integrity_rows[0].keys()),
        integrity_rows,
    )
    _write_csv(
        TASK_L_DIR / "execution_runtime_summary.csv",
        list(runtime_rows[0].keys()),
        runtime_rows,
    )

    summary = {
        "completed_utc": datetime.now(timezone.utc).isoformat(),
        "total_wall_seconds": round(time.monotonic() - t0_wall, 4),
        "pre_freeze_match": f"{pre_freeze['matched']}/{pre_freeze['total']}",
        "post_freeze_match": f"{post_freeze['matched']}/{post_freeze['total']}",
        "dataset_checks": f"{sum(1 for c in ds_manifest['integrity_checks'] if c['status'] == 'PASS')}/{len(ds_manifest['integrity_checks'])}",
        "functional_checks_total": len(func_rows),
        "functional_rtl_pass": sum(1 for r in func_rows if r["rtl_status"] == "PASS"),
        "functional_py_rtl_match": sum(1 for r in func_rows if r["python_rtl_match"] == "MATCH"),
        "formal_checks_total": len(formal_rows),
        "formal_pass": sum(1 for r in formal_rows if r["status"] == "PASS_EQUIVALENT"),
        "yosys_synth_total": len(yosys_rows),
        "yosys_synth_pass": sum(1 for r in yosys_rows if r["status"] == "PASS"),
    }
    (PILOT_RES_DIR / "pilot_summary.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
