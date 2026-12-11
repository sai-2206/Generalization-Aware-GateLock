import csv
from pathlib import Path

csv_path = Path("GateLock_Base_Paper/results/formal/corrected-formal/summary.csv")
with open(csv_path, "r", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))

print(f"Total rows in corrected-formal/summary.csv: {len(rows)}")
status_counts = {}
for r in rows:
    status_counts[r["status"]] = status_counts.get(r["status"], 0) + 1

print("Status counts:", status_counts)
print("\nFirst 5 rows:")
for r in rows[:5]:
    print(r)
print("\nLast 5 rows:")
for r in rows[-5:]:
    print(r)
