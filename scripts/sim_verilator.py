"""Run the unchanged SystemVerilog benchmark benches with Verilator's native backend."""
import argparse
import concurrent.futures
import csv
import json
import os
from pathlib import Path
import re
import shutil
import sys

from verify import ROOT, command, sources_hash, write_csv

def simulate(cfg, root, suite, compiler, engine, timeout, allow_t1_only):
    top = cfg["simulation_top"]
    sources = cfg["simulation_sources"]
    vector = f"generated/{cfg['benchmark']}/vectors.mem"
    work = root / top
    work.mkdir()
    obj = work / "obj"
    expected = 1 if allow_t1_only else cfg["gates"] + 6
    code, gen = command([engine, "--cc", "--exe", "--main", "--timing", "--top-module", top,
                         "--prefix", "Sim", "-Wno-fatal", "--Mdir", str(obj),
                         *[str(ROOT / p) for p in sources]], work / "generate.log", work, timeout)
    cc, run, code_cc, code_run = 0, 0, -1, -1
    output = work / "simulation.log"
    if code == 0:
        inc = suite / "include"
        project_cpp = sorted(str(p) for p in obj.glob("Sim*.cpp"))
        runtimes = [str(inc / (f"verilated{name}.cpp")) for name in ("", "_threads", "_timing")]
        exe = work / ("sim.exe" if os.name == "nt" else "sim")
        code_cc, cc = command([compiler, "-std=c++20", "-O1", "-pthread", "-I", str(inc),
                               "-I", str(inc/"vltstd"), "-I", str(obj), *project_cpp, *runtimes,
                               "-o", str(exe)], work / "native_compile.log", work, timeout)
        if code_cc == 0:
            code_run, run = command([str(exe), f"+vectors={ROOT/vector}"], output, work, timeout)
    logs = output.read_text(errors="replace") if output.is_file() else ""
    metrics = []
    for line in logs.splitlines():
        if line.startswith("METRIC,"):
            _, test, setting, v, b, vn, bn = line.split(",")
            vc, bc, vectors, bits = map(int, (v,b,vn,bn))
            metrics.append((top,test,setting,vc,bc,vectors,bits,100*vc/vectors,100*bc/bits))
    status = ("TIMEOUT" if None in (code,code_cc,code_run) else "PASS"
              if code_run == 0 and len(metrics) == expected and f"PASS {top}" in logs else "ERROR")
    artifact = next(p for p in (output, work/"native_compile.log",work/"generate.log") if p.is_file())
    row = (top,"verilator",status,code,code_cc,code_run,round(gen+cc+run,3),
           sources_hash([*sources,vector]),artifact.relative_to(ROOT).as_posix())
    return row, metrics

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-id", required=True)
    ap.add_argument("--case", help="Limit to one simulation top")
    ap.add_argument("--verilator-root", type=Path, required=True)
    ap.add_argument("--compiler", default="g++")
    ap.add_argument("--engine", default="verilator_bin" if os.name == "nt" else "verilator")
    ap.add_argument("--jobs", type=int, default=4)
    ap.add_argument("--timeout", type=int, default=300)
    args = ap.parse_args()
    if not re.fullmatch(r"[\w-]+", args.run_id, re.ASCII):
        ap.error("Invalid run ID")
    suite = args.verilator_root.resolve()
    os.environ["VERILATOR_ROOT"] = str(suite)
    configs = [cfg for cfg in json.loads((ROOT/"manifests/vivado.json").read_text())
               if cfg["mode"] == "activated" and (not args.case or cfg["simulation_top"] == args.case)]
    if not configs:
        ap.error("Unknown case")
    root = ROOT / "results/simulation" / args.run_id
    root.mkdir(parents=True)
    command([args.engine, "--version"], root / "version.log", root, 30)
    rows = []
    metrics = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        for row, results in pool.map(lambda cfg: simulate(cfg,root,suite,args.compiler,args.engine,args.timeout,False), configs):
            rows.append(row)
            metrics.extend(results)
            print(row[:3], flush=True)
    write_csv(root/"summary.csv", ("case","check","status","generate_exit","compile_exit","simulation_exit",
              "seconds","source_sha256","artifact"), rows)
    write_csv(root/"corruption.csv", ("case","test","setting","mismatch_vectors","mismatch_bits",
              "vectors","bits","vc_percent","bc_percent"), metrics)
    return 0 if all(row[2] == "PASS" for row in rows) else 1

if __name__ == "__main__":
    sys.exit(main())

