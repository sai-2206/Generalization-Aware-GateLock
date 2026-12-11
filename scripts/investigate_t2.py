import csv
from pathlib import Path

ROOT = Path("GateLock_Base_Paper")
SIM = ROOT / "results/simulation"

dirs = [
    ("c432_g8", SIM / "checkpoint_xsim/tb_c432_g8"),
    ("c432_g16", SIM / "group1_xsim/tb_c432_g16"),
    ("c432_g32", SIM / "group1_xsim/tb_c432_g32"),
    ("c432_g64", SIM / "group1_xsim/tb_c432_g64"),
    ("c880_g8", SIM / "group2_xsim/tb_c880_g8"),
    ("c880_g16", SIM / "group2_xsim/tb_c880_g16"),
    ("c880_g32", SIM / "group2_xsim/tb_c880_g32"),
    ("c880_g64", SIM / "group2_xsim_g64/tb_c880_g64"),
    ("c1908_g8", SIM / "group3_xsim/tb_c1908_g8"),
    ("c1908_g16", SIM / "group3_xsim/tb_c1908_g16"),
    ("c1908_g32", SIM / "group3_xsim/tb_c1908_g32"),
    ("c1908_g64", SIM / "group3_xsim_g64/tb_c1908_g64"),
]

print("=== RAW XSIM SIMULATION.LOG T2 METRICS ===")
for name, d in dirs:
    f = d / "simulation.log"
    if not f.exists():
        print(f"{name}: MISSING")
    else:
        for line in f.read_text(errors="replace").splitlines():
            if "METRIC,T2" in line or "METRIC, T2" in line:
                # METRIC,T2,all_bad,vc,bc,vn,bn
                parts = line.strip().removeprefix("INFO: ").split(",")
                vc, bc, vn, bn = int(parts[3]), int(parts[4]), int(parts[5]), int(parts[6])
                ber = 100.0 * bc / bn
                print(f"{name:10s}: bc={bc:6d}, bn={bn:7d}, BER={ber:8.4f}%  raw: {line.strip()}")

print("\n=== RAW PACKED SIMULATION.LOG T2 METRICS ===")
packed_dirs = [
    ("c432_g8", SIM / "packed_val_c432_g8/tb_c432_g8"),
    ("c432_g16", SIM / "packed_val_c432_g16/tb_c432_g16"),
    ("c880_g8", SIM / "packed_val_c880_g8/tb_c880_g8"),
    ("c1908_g8", SIM / "packed_val_c1908_g8/tb_c1908_g8"),
    ("c432_g64", SIM / "packed_c432_g64/tb_c432_g64"),
    ("c880_g64", SIM / "packed_c880_g64/tb_c880_g64"),
    ("c1908_g64", SIM / "packed_c1908_g64/tb_c1908_g64"),
]
for name, d in packed_dirs:
    f = d / "simulation.log"
    if not f.exists():
        print(f"{name}: MISSING")
    else:
        for line in f.read_text(errors="replace").splitlines():
            if "METRIC,T2" in line:
                parts = line.strip().removeprefix("INFO: ").split(",")
                vc, bc, vn, bn = int(parts[3]), int(parts[4]), int(parts[5]), int(parts[6])
                ber = 100.0 * bc / bn
                print(f"{name:10s}: bc={bc:6d}, bn={bn:7d}, BER={ber:8.4f}%  raw: {line.strip()}")

print("\n=== RAW SCALAR IVERILOG SIMULATION.LOG T2 METRICS ===")
scalar_dirs = [
    ("c432_g8", SIM / "checkpoint_iverilog/tb_c432_g8"),
    ("c432_g16", SIM / "group1_iverilog/tb_c432_g16"),
    ("c432_g32", SIM / "group1_iverilog/tb_c432_g32"),
    ("c880_g8", SIM / "group2_iverilog/tb_c880_g8"),
    ("c880_g16", SIM / "group2_iverilog/tb_c880_g16"),
    ("c880_g32", SIM / "group2_iverilog_rem/tb_c880_g32"),
    ("c1908_g8", SIM / "group3_iverilog/tb_c1908_g8"),
    ("c1908_g16", SIM / "group3_iverilog/tb_c1908_g16"),
    ("c1908_g32", SIM / "group3_iverilog/tb_c1908_g32"),
]
for name, d in scalar_dirs:
    f = d / "simulation.log"
    if not f.exists():
        print(f"{name}: MISSING")
    else:
        for line in f.read_text(errors="replace").splitlines():
            if "METRIC,T2" in line:
                parts = line.strip().removeprefix("INFO: ").split(",")
                vc, bc, vn, bn = int(parts[3]), int(parts[4]), int(parts[5]), int(parts[6])
                ber = 100.0 * bc / bn
                print(f"{name:10s}: bc={bc:6d}, bn={bn:7d}, BER={ber:8.4f}%  raw: {line.strip()}")
