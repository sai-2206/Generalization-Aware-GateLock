"""Run the four-state T1 bench across the entire matrix."""
import argparse
import concurrent.futures
import json
from pathlib import Path
import re
import sys

from verify import ROOT, command, simulation, write_csv

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-id", required=True)
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--engine", choices=["iverilog","xsim"], default="iverilog")
    ap.add_argument("--timeout", type=int, default=300)
    args = ap.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9_-]+", args.run_id):
        ap.error("Invalid run ID")
    configs = json.loads((ROOT/"manifests/vivado.json").read_text())
    benches = json.loads((ROOT/"manifests/benchmarks.json").read_text())
    out = ROOT/"results/simulation"/args.run_id
    files = out/"testbenches"
    files.mkdir(parents=True)
    template = (ROOT/"verification/tb/activation.sv.in").read_text(encoding="utf-8")
    cases = []
    for cfg in configs:
        if cfg["mode"] != "activated":
            continue
        name, g, cfg_top = cfg["benchmark"], cfg["gates"], cfg["top"]
        ports = json.loads((ROOT/f"generated/{name}/g{g:02}/ports.json").read_text())
        top = f"tb_{name}_g{g}_t1"
        tb = files/f"{top}.sv"
        text = template
        for key, value in {"TOP":cfg_top.removesuffix("_top"),"NAME":name,"PI":benches[name]["inputs"],
                           "PO":benches[name]["outputs"],"N":ports["vector_count"]}.items():
            text = text.replace(f"@{key}@",str(value))
        tb.write_text(text,encoding="utf-8")
        cases.append((top,[*cfg["sources"],f"generated/{name}/{name}_orig.sv",tb.relative_to(ROOT).as_posix()],
                      ports["vectors"]))
    command([args.engine,"-V" if args.engine == "iverilog" else "-version"],out/"version.log",out,30)
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        records = list(pool.map(lambda c: simulation(c,out,args.timeout,args.engine,expected_metrics=1), cases))
    write_csv(out/"summary.csv",records[0][0],(r.values() for r,_ in records))
    write_csv(out/"activation.csv",("case","test","setting","mismatch_vectors","mismatch_bits","vectors","bits",
              "vc_percent","bc_percent"),(m for _,metrics in records for m in metrics))
    for row,_ in records:
        print(row["case"],row["status"],row["seconds"])
    return 0 if all(row["status"] == "PASS" for row,_ in records) else 1

if __name__=="__main__":
    sys.exit(main())

