from pathlib import Path

root = Path("GateLock_Base_Paper")
target = "15.3585"

for p in root.rglob("*"):
    if p.is_file() and p.suffix in [".csv", ".md", ".json", ".txt", ".py"]:
        try:
            content = p.read_text(errors="replace")
            if target in content:
                print(f"FOUND {target} in {p}")
                for line in content.splitlines():
                    if target in line:
                        print("  -->", line[:120])
        except Exception:
            pass
