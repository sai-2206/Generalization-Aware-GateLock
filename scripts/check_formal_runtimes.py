import csv
from pathlib import Path

csv_path = Path("GateLock_Base_Paper/results/formal/corrected-formal/summary.csv")
with open(csv_path, "r", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

total_seconds = sum(float(r["seconds"]) for r in rows)
print(f"Total historical runtime across 43 checks: {total_seconds:.2f} seconds ({total_seconds/60:.2f} minutes)")
print("\nTop 10 longest checks:")
sorted_rows = sorted(rows, key=lambda r: float(r["seconds"]), reverse=True)
for r in sorted_rows[:10]:
    print(f"  {r['case']:15s} {r['check']:25s}: {float(r['seconds']):7.2f}s")
