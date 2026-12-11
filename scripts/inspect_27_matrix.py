import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
cfgs = json.loads((ROOT / "manifests/vivado.json").read_text(encoding="utf-8"))
benches = json.loads((ROOT / "manifests/benchmarks.json").read_text(encoding="utf-8"))

print(f"Total configs in manifests/vivado.json: {len(cfgs)}")
print(f"{'#':<3} | {'Bench':<6} | {'Gates':<5} | {'Mode':<9} | {'Top':<20} | {'PI':<3} | {'PO':<3} | {'KeyIn':<5} | {'MemInit':<7} | {'Sources'}")
print("-" * 85)

for i, c in enumerate(cfgs, 1):
    b = c["benchmark"]
    g = c["gates"]
    m = c["mode"]
    top = c["top"]
    pi = benches[b]["inputs"]
    po = benches[b]["outputs"]
    key_in = 2 * g if m == "open" else 0
    mem_init = 4 * g if m == "activated" else 0
    src_count = len(c["sources"])
    print(f"{i:<3} | {b:<6} | {g:<5} | {m:<9} | {top:<20} | {pi:<3} | {po:<3} | {key_in:<5} | {mem_init:<7} | {src_count} files")

# Verify the count per benchmark
by_bench = {}
for c in cfgs:
    by_bench.setdefault(c["benchmark"], []).append(c)

print("\nSummary by benchmark:")
for b, items in by_bench.items():
    print(f"  {b}: {len(items)} designs (Original + 4 Open + 4 Activated)")
