"""Check the generated Vivado source manifests with an independent RTL elaborator."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import re
import sys

from verify import ROOT, command, sources_hash, write_csv

def validate(cfg, out, timeout):
    top, sources = cfg
    log = out/f"{top}.log"
    bracket = '"'
    hdl = " ".join(f'{bracket}{(ROOT/p).as_posix()}{bracket}' for p in sources)
    yosys = f"read_verilog -sv {hdl}; hierarchy -check -top {top}; proc; flatten; check -assert"
    code, sec = command(["yosys","-p",yosys],log,out,timeout)
    return (top,"PASS" if code==0 else "TIMEOUT" if code is None else "ERROR",
            round(sec,3),sources_hash(sources),log.relative_to(ROOT).as_posix())

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-id",required=True)
    ap.add_argument("--jobs",type=int,default=3)
    args = ap.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9_-]+",args.run_id):
        ap.error("Invalid run ID")
    out = ROOT/"results"/"preflight"/args.run_id
    out.mkdir(parents=True)
    configs = json.loads((ROOT/"manifests/vivado_import.json").read_text())
    targets = []
    for cfg in configs:
        for key in ("sources","simulation_sources","constraints","registered_sources","registered_constraints"):
            assert len(cfg[key])==len(set(cfg[key])) and all((ROOT/p).is_file() for p in cfg[key]), (cfg["top"],key)
        for key in ("vector_file","activity_source","activity_keys"):
            assert cfg[key] is None or (ROOT/cfg[key]).is_file(), (cfg["top"],key)
        targets += [(cfg["top"],cfg["sources"]), (cfg["registered_top"],cfg["registered_sources"])]
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        results = list(pool.map(lambda c: validate(c,out,60),targets))
    write_csv(out/"summary.csv",("top","status","seconds","source_sha256","artifact"),results)
    print(f"{sum(r[1]=='PASS' for r in results)}/{len(results)} manifests elaborated")
    return 0 if all(r[1]=="PASS" for r in results) else 1

if __name__=="__main__":
    sys.exit(main())

