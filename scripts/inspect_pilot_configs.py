import json
from pathlib import Path

ROOT = Path("GateLock_Base_Paper")
configs = json.loads((ROOT / "manifests/vivado.json").read_text())
pilot_configs = [c for c in configs if c["benchmark"] == "c432" and c["gates"] in (0, 8)]

print(f"Found {len(pilot_configs)} pilot configs in vivado.json:")
for c in pilot_configs:
    print(f"\n--- Top: {c['top']} (Mode: {c['mode']}, Gates: {c['gates']}) ---")
    print(f"  Part: {c['part']}")
    print(f"  Period ns: {c['period_ns']}")
    print(f"  Constraints: {c['constraints']}")
    print(f"  Sources ({len(c['sources'])}):")
    for s in c['sources']:
        print(f"    {s}")
