from pathlib import Path

root = Path("GateLock_Base_Paper")
targets = ["34.1950", "15.3585", "20.3015", "20.9127", "22.0950", "9.7712", "11.2330", "13.9114", "17.9868"]

for p in root.rglob("*"):
    if p.is_file() and p.suffix in [".csv", ".md", ".json", ".txt", ".py", ".rpt", ".log"]:
        if "task_e2_final_closure" in str(p) or "find_pattern" in str(p):
            continue
        try:
            content = p.read_text(errors="replace")
            for t in targets:
                if t in content:
                    print(f"FOUND {t} in {p}")
        except Exception:
            pass
