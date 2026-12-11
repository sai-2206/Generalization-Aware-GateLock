#!/usr/bin/env python3
"""Aggregate Task E functional simulation results across Vivado XSim and Icarus Verilog."""

import argparse
import csv
import json
import hashlib
from pathlib import Path

def parse_args():
    p = argparse.ArgumentParser(description="Aggregate GateLock functional verification matrix results.")
    p.add_argument("--root", type=Path, default=None, help="Root directory of GateLock_Base_Paper")
    p.add_argument("--out-dir", type=Path, default=None, help="Output directory for generated CSV reports")
    return p.parse_args()

ARGS = parse_args() if __name__ == "__main__" else argparse.Namespace(root=None, out_dir=None)
ROOT = ARGS.root.resolve() if ARGS.root else Path(__file__).resolve().parents[2]
TASK_E_DIR = ARGS.out_dir.resolve() if ARGS.out_dir else ROOT / "results/task_e_benchmark_matrix"
SIM_DIR = ROOT / "results/simulation"

RUN_MAP = {
    "xsim": {
        "tb_c432_g8": SIM_DIR / "checkpoint_xsim/tb_c432_g8",
        "tb_c432_g16": SIM_DIR / "group1_xsim/tb_c432_g16",
        "tb_c432_g32": SIM_DIR / "group1_xsim/tb_c432_g32",
        "tb_c432_g64": SIM_DIR / "group1_xsim/tb_c432_g64",
        "tb_c880_g8": SIM_DIR / "group2_xsim/tb_c880_g8",
        "tb_c880_g16": SIM_DIR / "group2_xsim/tb_c880_g16",
        "tb_c880_g32": SIM_DIR / "group2_xsim/tb_c880_g32",
        "tb_c880_g64": SIM_DIR / "group2_xsim_g64/tb_c880_g64",
        "tb_c1908_g8": SIM_DIR / "group3_xsim/tb_c1908_g8",
        "tb_c1908_g16": SIM_DIR / "group3_xsim/tb_c1908_g16",
        "tb_c1908_g32": SIM_DIR / "group3_xsim/tb_c1908_g32",
        "tb_c1908_g64": SIM_DIR / "group3_xsim_g64/tb_c1908_g64",
    },
    "iverilog": {
        "tb_c432_g8": SIM_DIR / "checkpoint_iverilog/tb_c432_g8",
        "tb_c432_g16": SIM_DIR / "group1_iverilog/tb_c432_g16",
        "tb_c432_g32": SIM_DIR / "group1_iverilog/tb_c432_g32",
        "tb_c432_g64": SIM_DIR / "group1_iverilog_g64_retry/tb_c432_g64",
        "tb_c880_g8": SIM_DIR / "group2_iverilog/tb_c880_g8",
        "tb_c880_g16": SIM_DIR / "group2_iverilog/tb_c880_g16",
        "tb_c880_g32": SIM_DIR / "group2_iverilog_rem/tb_c880_g32",
        "tb_c880_g64": SIM_DIR / "group2_iverilog_rem/tb_c880_g64",
        "tb_c1908_g8": SIM_DIR / "group3_iverilog/tb_c1908_g8",
        "tb_c1908_g16": SIM_DIR / "group3_iverilog/tb_c1908_g16",
        "tb_c1908_g32": SIM_DIR / "group3_iverilog/tb_c1908_g32",
        "tb_c1908_g64": SIM_DIR / "group3_iverilog/tb_c1908_g64",
    }
}

CASES = [
    ("c432", "g8", 7, 8, "tb_c432_g8"),
    ("c432", "g16", 7, 16, "tb_c432_g16"),
    ("c432", "g32", 7, 32, "tb_c432_g32"),
    ("c432", "g64", 7, 64, "tb_c432_g64"),
    ("c880", "g8", 26, 8, "tb_c880_g8"),
    ("c880", "g16", 26, 16, "tb_c880_g16"),
    ("c880", "g32", 26, 32, "tb_c880_g32"),
    ("c880", "g64", 26, 64, "tb_c880_g64"),
    ("c1908", "g8", 25, 8, "tb_c1908_g8"),
    ("c1908", "g16", 25, 16, "tb_c1908_g16"),
    ("c1908", "g32", 25, 32, "tb_c1908_g32"),
    ("c1908", "g64", 25, 64, "tb_c1908_g64"),
]

def parse_sim_metrics(log_file):
    metrics = []
    if not log_file.exists():
        return None
    text = log_file.read_text(errors="replace")
    for line in text.splitlines():
        fields = line.strip().removeprefix("INFO: ").split(",")
        if fields[0] == "METRIC":
            test, setting = fields[1:3]
            vc, bc, vn, bn = map(int, fields[3:])
            metrics.append({
                "test": test,
                "setting": setting,
                "vc": vc,
                "bc": bc,
                "vn": vn,
                "bn": bn,
                "vc_pct": 100.0 * vc / vn,
                "bc_pct": 100.0 * bc / bn,
            })
    return metrics

def parse_run_timing(case_dir, engine, case_name, g_count):
    expected_metrics = g_count + 6
    timings = {
        "compile_s": 0.0, "elaborate_s": 0.0, "sim_s": 0.0, "total_s": 0.0,
        "compile_code": None, "elaborate_code": None, "sim_code": None,
        "status": "NOT_STARTED", "metric_count": 0, "expected_metrics": expected_metrics
    }
    sim_log_path = case_dir / "simulation.log"
    sim_log = sim_log_path.read_text(errors="replace") if sim_log_path.exists() else ""
    metrics = parse_sim_metrics(sim_log_path) or []
    timings["metric_count"] = len(metrics)

    if engine == "xsim":
        c_json = case_dir / "compile.log.json"
        e_json = case_dir / "elaborate.log.json"
        s_json = case_dir / "simulation.log.json"
        if c_json.exists():
            d = json.loads(c_json.read_text())
            timings["compile_s"] = d["seconds"]
            timings["compile_code"] = d["exit_code"]
        if e_json.exists():
            d = json.loads(e_json.read_text())
            timings["elaborate_s"] = d["seconds"]
            timings["elaborate_code"] = d["exit_code"]
        if s_json.exists():
            d = json.loads(s_json.read_text())
            timings["sim_s"] = d["seconds"]
            timings["sim_code"] = d["exit_code"]
        timings["total_s"] = round(timings["compile_s"] + timings["elaborate_s"] + timings["sim_s"], 3)
    else:
        c_json = case_dir / "compile.log.json"
        s_json = case_dir / "simulation.log.json"
        if c_json.exists():
            d = json.loads(c_json.read_text())
            timings["compile_s"] = d["seconds"]
            timings["compile_code"] = d["exit_code"]
        if s_json.exists():
            d = json.loads(s_json.read_text())
            timings["sim_s"] = d["seconds"]
            timings["sim_code"] = d["exit_code"]
        timings["total_s"] = round(timings["compile_s"] + timings["sim_s"], 3)

    # Determine status rigorously
    if timings["compile_code"] is not None and timings["compile_code"] != 0:
        timings["status"] = "ERROR"
    elif engine == "xsim" and timings["elaborate_code"] is not None and timings["elaborate_code"] != 0:
        timings["status"] = "ERROR"
    elif "TIMEOUT" in sim_log or (s_json.exists() and json.loads(s_json.read_text()).get("failure") == "TIMEOUT"):
        timings["status"] = "TIMEOUT"
    elif "FATAL" in sim_log.upper():
        timings["status"] = "FAIL"
    elif timings["sim_code"] == 0 and f"PASS {case_name}" in sim_log:
        if timings["metric_count"] == expected_metrics:
            timings["status"] = "PASS"
        else:
            timings["status"] = "INCOMPLETE"
    elif not sim_log_path.exists():
        timings["status"] = "NOT_STARTED"
    else:
        timings["status"] = "INCOMPLETE"

    return timings

def check_status():
    status_report = []
    all_ready = True
    for engine in ["xsim", "iverilog"]:
        for benchmark, g_str, npo, g_count, case in CASES:
            p = RUN_MAP[engine][case]
            timing = parse_run_timing(p, engine, case, g_count)
            status_report.append((engine, case, timing["status"], timing["total_s"]))
            if timing["status"] != "PASS":
                all_ready = False
    return all_ready, status_report

def generate_csvs(dest_dir):
    dest_dir.mkdir(parents=True, exist_ok=True)

    # 1. Source Integrity Audit
    pre_file = ROOT / "results/task_e_benchmark_matrix/pre_execution_hashes.csv"
    if not pre_file.exists():
        pre_file = TASK_E_DIR / "pre_execution_hashes.csv"
    integrity_rows = []
    if pre_file.exists():
        with pre_file.open("r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                rel = row["file"]
                full = ROOT / rel
                curr_hash = hashlib.sha256(full.read_bytes()).hexdigest() if full.exists() else "FILE_MISSING"
                status = "MATCH" if curr_hash == row["sha256"] else "MODIFIED"
                category = ("Canonical RTL" if rel.startswith("rtl/") else
                            "Testbench" if rel.startswith("verification/") else
                            "Stimulus / Memory" if rel.endswith(".mem") else
                            "Manifest / Config" if rel.endswith(".json") else "Generated Netlist")
                integrity_rows.append({
                    "relative_path": rel,
                    "category": category,
                    "pre_execution_sha256": row["sha256"],
                    "post_execution_sha256": curr_hash,
                    "status": status
                })
        with (dest_dir / "source_integrity.csv").open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["relative_path", "category", "pre_execution_sha256", "post_execution_sha256", "status"])
            writer.writeheader()
            writer.writerows(integrity_rows)
        print("Generated source_integrity.csv")

    # 2. Runtime Summary
    runtime_rows = []
    for benchmark, g_str, npo, g_count, case in CASES:
        x_time = parse_run_timing(RUN_MAP["xsim"][case], "xsim", case, g_count)
        i_time = parse_run_timing(RUN_MAP["iverilog"][case], "iverilog", case, g_count)
        ratio = round(i_time["total_s"] / x_time["total_s"], 2) if x_time["total_s"] > 0 and i_time["status"] == "PASS" else "N/A"
        runtime_rows.append({
            "case": case,
            "benchmark": benchmark,
            "locked_gates": g_count,
            "xsim_compile_s": x_time["compile_s"],
            "xsim_elaborate_s": x_time["elaborate_s"],
            "xsim_sim_s": x_time["sim_s"],
            "xsim_total_s": x_time["total_s"],
            "xsim_status": x_time["status"],
            "iverilog_compile_s": i_time["compile_s"],
            "iverilog_sim_s": i_time["sim_s"],
            "iverilog_total_s": i_time["total_s"],
            "iverilog_status": i_time["status"],
            "iverilog_to_xsim_ratio": ratio
        })
    with (dest_dir / "runtime_summary.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(runtime_rows[0].keys()))
        writer.writeheader()
        writer.writerows(runtime_rows)
    print("Generated runtime_summary.csv")

    # 3. Functional Summary & Simulator Comparison
    func_summary_rows = []
    comp_rows = []

    for benchmark, g_str, npo, g_count, case in CASES:
        x_dir = RUN_MAP["xsim"][case]
        i_dir = RUN_MAP["iverilog"][case]
        x_time = parse_run_timing(x_dir, "xsim", case, g_count)
        i_time = parse_run_timing(i_dir, "iverilog", case, g_count)

        x_metrics = parse_sim_metrics(x_dir / "simulation.log") or []
        i_metrics = parse_sim_metrics(i_dir / "simulation.log") or []

        for eng, m_list, timing in [("xsim", x_metrics, x_time), ("iverilog", i_metrics, i_time)]:
            st = timing["status"]
            t1 = next((m for m in m_list if m["test"] == "T1"), None)
            t2 = next((m for m in m_list if m["test"] == "T2"), None)
            t3_list = [m for m in m_list if m["test"] == "T3"]
            t4_list = [m for m in m_list if m["test"] == "T4"]

            t3_vc = [m["vc_pct"] for m in t3_list] if t3_list else []
            t3_bc = [m["bc_pct"] for m in t3_list] if t3_list else []
            t4_bc = sum(m["bc_pct"] for m in t4_list) / len(t4_list) if t4_list else None

            # Rigorous reporting: don't claim PASS or measured 0 if incomplete/timeout
            if st == "PASS":
                final_status = "PASS" if t1 and t1["vc"] == 0 and t1["bc"] == 0 else "FAIL"
                unknown_xz = "VERIFIED_0"
            else:
                final_status = st
                unknown_xz = "NOT_EVALUATED"

            func_summary_rows.append({
                "case": case,
                "benchmark": benchmark,
                "config": g_str,
                "simulator": eng,
                "status": final_status,
                "t1_activated_vectors_matched": f"{t1['vn'] - t1['vc']}/{t1['vn']}" if (st == "PASS" and t1) else "NOT_AVAILABLE",
                "t1_activated_vector_match_pct": f"{100.0 - t1['vc_pct']:.4f}%" if (st == "PASS" and t1) else "NOT_AVAILABLE",
                "t1_activated_bits_matched": f"{t1['bn'] - t1['bc']}/{t1['bn']}" if (st == "PASS" and t1) else "NOT_AVAILABLE",
                "t1_activated_bit_match_pct": f"{100.0 - t1['bc_pct']:.4f}%" if (st == "PASS" and t1) else "NOT_AVAILABLE",
                "t2_deactivated_vector_corruption_pct": f"{t2['vc_pct']:.4f}%" if (st == "PASS" and t2) else "NOT_AVAILABLE",
                "t2_deactivated_bit_corruption_pct": f"{t2['bc_pct']:.4f}%" if (st == "PASS" and t2) else "NOT_AVAILABLE",
                "t3_single_fault_count": len(t3_list) if st == "PASS" else 0,
                "t3_bit_corruption_min_pct": f"{min(t3_bc):.4f}%" if (st == "PASS" and t3_bc) else "NOT_AVAILABLE",
                "t3_bit_corruption_mean_pct": f"{sum(t3_bc)/len(t3_bc):.4f}%" if (st == "PASS" and t3_bc) else "NOT_AVAILABLE",
                "t3_bit_corruption_max_pct": f"{max(t3_bc):.4f}%" if (st == "PASS" and t3_bc) else "NOT_AVAILABLE",
                "t4_fixed_keys_mean_bit_corruption_pct": f"{t4_bc:.4f}%" if (st == "PASS" and t4_bc is not None) else "NOT_AVAILABLE",
                "unknown_states_xz": unknown_xz
            })

        # Compare row by row against XSim reference metrics
        for idx, xm in enumerate(x_metrics):
            im = i_metrics[idx] if (i_time["status"] == "PASS" and idx < len(i_metrics)) else None
            if im is not None and xm["test"] == im["test"] and xm["setting"] == im["setting"]:
                match_status = "YES" if (xm["vc"] == im["vc"] and xm["bc"] == im["bc"]) else "DISCREPANCY"
                disc_bc = xm["bc"] - im["bc"]
                iver_vc = im["vc"]
                iver_bc = im["bc"]
                iver_pct = f"{im['bc_pct']:.4f}%"
            else:
                match_status = "NOT_COMPARABLE"
                disc_bc = "NOT_AVAILABLE"
                iver_vc = "NOT_AVAILABLE"
                iver_bc = "NOT_AVAILABLE"
                iver_pct = "NOT_AVAILABLE"

            comp_rows.append({
                "case": case,
                "benchmark": benchmark,
                "config": g_str,
                "test": xm["test"],
                "setting": xm["setting"],
                "xsim_vc": xm["vc"],
                "xsim_bc": xm["bc"],
                "xsim_bc_pct": f"{xm['bc_pct']:.4f}%",
                "iverilog_vc": iver_vc,
                "iverilog_bc": iver_bc,
                "iverilog_bc_pct": iver_pct,
                "discrepancy_bc": disc_bc,
                "exact_match": match_status
            })

    with (dest_dir / "benchmark_functional_summary.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(func_summary_rows[0].keys()))
        writer.writeheader()
        writer.writerows(func_summary_rows)
    print("Generated benchmark_functional_summary.csv")

    with (dest_dir / "simulator_comparison.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(comp_rows[0].keys()))
        writer.writeheader()
        writer.writerows(comp_rows)
    print("Generated simulator_comparison.csv")

def main():
    ready, status_report = check_status()
    print("=" * 65)
    print(f"{'ENGINE':<10} {'CASE':<16} {'STATUS':<14} {'TIME (s)':<10}")
    print("-" * 65)
    for eng, case, st, sec in status_report:
        print(f"{eng:<10} {case:<16} {st:<14} {sec:<10.2f}")
    print("=" * 65)

    xsim_passes = sum(1 for e, c, s, _ in status_report if e == "xsim" and s == "PASS")
    iver_passes = sum(1 for e, c, s, _ in status_report if e == "iverilog" and s == "PASS")
    iver_timeouts = sum(1 for e, c, s, _ in status_report if e == "iverilog" and s == "TIMEOUT")

    print(f"Summary: Vivado XSim Passed: {xsim_passes}/12 | Icarus Verilog Passed: {iver_passes}/12 | Icarus Timeouts: {iver_timeouts}/12")
    if not ready:
        print("OVERALL STATUS: INCOMPLETE (Awaiting G64 secondary verification resolution)")
    else:
        print("OVERALL STATUS: ALL 24 MATRIX RUNS COMPLETE AND PASSED")

    out_target = TASK_E_DIR
    print(f"Emitting CSV deliverables to: {out_target}")
    generate_csvs(out_target)

if __name__ == "__main__":
    main()
