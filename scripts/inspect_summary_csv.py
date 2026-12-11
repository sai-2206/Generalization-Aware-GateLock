import csv
from pathlib import Path

csv_path = Path("GateLock_Base_Paper/results/task_e2_final_closure/final_benchmark_functional_summary.csv")
with open(csv_path, "r", encoding="utf-8") as f:
    r = csv.DictReader(f)
    for row in r:
        if row["simulator"] == "xsim":
            print(f"{row['case']:12s} | T1_vc_pct: {row['t1_activated_vector_match_pct']} | T2_vc_pct: {row['t2_deactivated_vector_corruption_pct']:9s} | T2_bc_pct: {row['t2_deactivated_bit_corruption_pct']:9s} | T3_mean: {row['t3_bit_corruption_mean_pct']:8s} | T4_mean: {row['t4_fixed_keys_mean_bit_corruption_pct']:8s}")
