import sys
from pathlib import Path

ROOT = Path("GateLock_Base_Paper")
sys.path.insert(0, str(ROOT / "scripts"))
import toolchain

log = ROOT / "scripts/yosys_version.log"
code, elapsed = toolchain.command(["yosys", "-V"], log, ROOT / "scripts", 30)
print(f"Yosys exit code: {code}, elapsed: {elapsed:.3f}s")
if log.exists():
    print("Log contents:")
    print(log.read_text())
