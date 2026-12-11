from pathlib import Path

root = Path("GateLock_Base_Paper")
targets = [b"15.3585", b"34.1950", b"20.3015", b"17.9868", b"9.7712"]

for p in root.rglob("*"):
    if p.is_file() and not any(x in str(p) for x in ["task_e2_final_closure", "trace_bad_numbers", "find_pattern", ".git"]):
        try:
            data = p.read_bytes()
            for t in targets:
                if t in data:
                    print(f"FOUND {t} in {p}")
        except Exception:
            pass
