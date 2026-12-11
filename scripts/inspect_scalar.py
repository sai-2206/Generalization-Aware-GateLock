import csv
from pathlib import Path

csv_path = Path("GateLock_Base_Paper/results/task_e3_reconciliation/reconciled_functional_summary.csv")
with open(csv_path, "r", encoding="utf-8") as f:
    r = csv.DictReader(f)
    print("SCALAR IVERILOG RUNS:")
    for row in r:
        if row["simulator"] == "iverilog_scalar" and row["status"] == "PASS":
            print(f"{row['case']:12s} | {row['config']:6s} | {row['t1_activated_bit_match_pct']:9s} | {row['t2_deactivated_bit_corruption_pct']:12s} | {row['t3_bit_corruption_mean_pct']:13s} | {row['t4_fixed_keys_mean_bit_corruption_pct']:13s}")
