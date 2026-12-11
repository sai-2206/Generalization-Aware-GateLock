import json
import sys
from pathlib import Path

ROOT = Path("GateLock_Base_Paper")
sys.path.insert(0, str(ROOT / "scripts"))
import verify

configs = json.loads((ROOT / "manifests/vivado.json").read_text())
cases = list(verify.formal_cases(configs))

print(f"Total formal cases generated: {len(cases)}")
print("\nInventory of cases:")
for i, case in enumerate(cases):
    top, label, sources, hdl, rename = case
    print(f"{i+1:2d}. top={top:20s} label={label:25s} rename={str(rename):30s} sources={len(sources)}")
