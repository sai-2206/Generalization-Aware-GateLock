import csv
from pathlib import Path

csv_path = Path("GateLock_Base_Paper/results/task_e3_reconciliation/reconciled_functional_summary.csv")
with open(csv_path, "r", encoding="utf-8") as f:
    r = csv.DictReader(f)
    print("Benchmark    | Config | Sim Engine       | Status | T1 Match  | T2 Bit Err % | T3 Mean Err % | T4 Mean Err %")
    print("-" * 95)
    for row in r:
        if row["simulator"] in ("xsim", "iverilog_packed") or (row["simulator"] == "iverilog_scalar" and row["status"] == "TIMEOUT"):
            print(f"{row['case']:12s} | {row['config']:6s} | {row['simulator']:16s} | {row['status']:7s} | {row['t1_activated_bit_match_pct']:9s} | {row['t2_deactivated_bit_corruption_pct']:12s} | {row['t3_bit_corruption_mean_pct']:13s} | {row['t4_fixed_keys_mean_bit_corruption_pct']:13s}")
