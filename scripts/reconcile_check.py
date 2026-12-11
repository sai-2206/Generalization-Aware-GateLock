import csv
import json
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SIM = ROOT / "results/simulation"

# All 12 benchmarks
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

XSIM_MAP = {
    "tb_c432_g8": SIM / "checkpoint_xsim/tb_c432_g8",
    "tb_c432_g16": SIM / "group1_xsim/tb_c432_g16",
    "tb_c432_g32": SIM / "group1_xsim/tb_c432_g32",
    "tb_c432_g64": SIM / "group1_xsim/tb_c432_g64",
    "tb_c880_g8": SIM / "group2_xsim/tb_c880_g8",
    "tb_c880_g16": SIM / "group2_xsim/tb_c880_g16",
    "tb_c880_g32": SIM / "group2_xsim/tb_c880_g32",
    "tb_c880_g64": SIM / "group2_xsim_g64/tb_c880_g64",
    "tb_c1908_g8": SIM / "group3_xsim/tb_c1908_g8",
    "tb_c1908_g16": SIM / "group3_xsim/tb_c1908_g16",
    "tb_c1908_g32": SIM / "group3_xsim/tb_c1908_g32",
    "tb_c1908_g64": SIM / "group3_xsim_g64/tb_c1908_g64",
}

SCALAR_MAP = {
    "tb_c432_g8": SIM / "checkpoint_iverilog/tb_c432_g8",
    "tb_c432_g16": SIM / "group1_iverilog/tb_c432_g16",
    "tb_c432_g32": SIM / "group1_iverilog/tb_c432_g32",
    "tb_c432_g64": SIM / "group1_iverilog_g64_retry/tb_c432_g64",
    "tb_c880_g8": SIM / "group2_iverilog/tb_c880_g8",
    "tb_c880_g16": SIM / "group2_iverilog/tb_c880_g16",
    "tb_c880_g32": SIM / "group2_iverilog_rem/tb_c880_g32",
    "tb_c880_g64": SIM / "group2_iverilog_rem/tb_c880_g64",
    "tb_c1908_g8": SIM / "group3_iverilog/tb_c1908_g8",
    "tb_c1908_g16": SIM / "group3_iverilog/tb_c1908_g16",
    "tb_c1908_g32": SIM / "group3_iverilog/tb_c1908_g32",
    "tb_c1908_g64": SIM / "group3_iverilog/tb_c1908_g64",
}

PACKED_MAP = {
    "tb_c432_g8": SIM / "packed_val_c432_g8/tb_c432_g8",
    "tb_c432_g16": SIM / "packed_val_c432_g16/tb_c432_g16",
    "tb_c880_g8": SIM / "packed_val_c880_g8/tb_c880_g8",
    "tb_c1908_g8": SIM / "packed_val_c1908_g8/tb_c1908_g8",
    "tb_c432_g64": SIM / "packed_c432_g64/tb_c432_g64",
    "tb_c880_g64": SIM / "packed_c880_g64/tb_c880_g64",
    "tb_c1908_g64": SIM / "packed_c1908_g64/tb_c1908_g64",
}

def parse_metrics_from_log(log_path):
    if not log_path.exists():
        return None
    metrics = []
    text = log_path.read_text(errors="replace")
    for line in text.splitlines():
        line_clean = line.strip().removeprefix("INFO: ")
        if line_clean.startswith("METRIC,"):
            parts = line_clean.split(",")
            test = parts[1]
            setting = parts[2]
            vc = int(parts[3])
            bc = int(parts[4])
            vn = int(parts[5])
            bn = int(parts[6])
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

print("Checking XSim vs Secondary metric agreement...")
total_comparisons = 0
exact_matches = 0

for b, g_str, npo, g_count, case in CASES:
    x_log = XSIM_MAP[case] / "simulation.log"
    x_metrics = parse_metrics_from_log(x_log)
    
    if g_count == 64:
        sec_type = "packed"
        sec_log = PACKED_MAP[case] / "simulation.log"
    else:
        sec_type = "scalar"
        sec_log = SCALAR_MAP[case] / "simulation.log"
        
    sec_metrics = parse_metrics_from_log(sec_log)
    
    expected_rows = g_count + 6
    assert len(x_metrics) == expected_rows, f"XSim {case} expected {expected_rows} rows, got {len(x_metrics)}"
    assert len(sec_metrics) == expected_rows, f"Sec {case} expected {expected_rows} rows, got {len(sec_metrics)}"
    
    for xm, sm in zip(x_metrics, sec_metrics):
        total_comparisons += 1
        assert xm["test"] == sm["test"]
        assert xm["setting"] == sm["setting"]
        assert xm["vn"] == sm["vn"]
        assert xm["bn"] == sm["bn"]
        
        diff_vc = xm["vc"] - sm["vc"]
        diff_bc = xm["bc"] - sm["bc"]
        if diff_vc == 0 and diff_bc == 0:
            exact_matches += 1
        else:
            print(f"DISCREPANCY in {case} {xm['test']} {xm['setting']}: XSim=({xm['vc']},{xm['bc']}) Sec=({sm['vc']},{sm['bc']})")

print(f"Total metric comparisons: {total_comparisons}")
print(f"Exact matches (zero discrepancy): {exact_matches}")
assert total_comparisons == 432
assert exact_matches == 432
print("SUCCESS: All 432 raw metric comparisons are 100% bit-for-bit identical!")
