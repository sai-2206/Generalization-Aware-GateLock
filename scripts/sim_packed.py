"""Four-state bit-parallel RTL simulation of the prescribed benchmark workload.

One lane represents one existing scalar RTL test vector. All gates are lifted
pointwise with standard bitwise operators. Canonical locked gate assign
expressions are read from the sole gate library and lifted without changing
their functions. This bench is an additional test fixture; it isn't synthesized.
"""
import argparse
import concurrent.futures
import csv
import json
from pathlib import Path
import random
import re
import sys

from bench import parse
from generate import LOGIC, ROOT, original_expression
from verify import command, sources_hash, write_csv

LANES = 256
HEADER = ("case","test","setting","mismatch_vectors","mismatch_bits","vectors","bits","vc_percent","bc_percent")

def expressions():
    result = {}
    for kind in LOGIC:
        p = ROOT/f"rtl/gates/locked_{kind.lower()}.sv"
        text = re.sub(r"//[^\n]*","",p.read_text(encoding="utf-8-sig"))
        m = re.search(r"assign\s+Y[1-6]\s*=\s*([ABK12&|~()\s]+);",text)
        if not m:
            raise ValueError(f"Unsupported locked gate source {p}")
        result[kind] = m.group(1)
    return result

def lifted(circuit, selected, eqs, create_locked):
    # Each port column stores LANES binary values of a given original PI or PO.
    npi,npo,g = len(circuit.inputs),len(circuit.outputs),len(selected)
    top = "lift_locked" if create_locked else "lift_original"
    ports = f"input wire [{LANES*npi-1}:0] data_i, output wire [{LANES*npo-1}:0] data_o"
    if create_locked:
        ports += f", input wire [{2*g-1}:0] fixed_i, input wire [{4*g-1}:0] init_i, input wire use_fixed"
    nets = {n:f"data_i[{i*LANES} +: {LANES}]" for i,n in enumerate(circuit.inputs)}
    nets.update({gate.output:f"v_{gate.output}" for gate in circuit.gates})
    out = [f"module {top}({ports});"]
    for gate in circuit.gates:
        net = nets[gate.output]
        out.append(f"wire [{LANES-1}:0] {net};")
        pick = selected.get(gate.output)
        if pick is None:
            out.append(f"assign {net} = {original_expression(gate,nets)};")
            continue
        a,b = (nets[n] for n in gate.args)
        for key, high, low in [(1,3,1),(2,2,0)]:
            idx = 2*pick+key-1
            out.append(f"wire [{LANES-1}:0] k{key}_{pick} = use_fixed ? {{{LANES}{{fixed_i[{idx}]}}}} : "
                       f"(({a} & {{{LANES}{{init_i[{4*pick+high}]}}}}) | "
                       f"(~{a} & {{{LANES}{{init_i[{4*pick+low}]}}}}));")
        mapping = {"A": a, "B": b, "K1":f"k1_{pick}", "K2":f"k2_{pick}"}
        expr = re.sub(r"\b(?:A|B|K1|K2)\b",lambda m:mapping[m.group()],eqs[gate.op])
        out.append(f"assign {net} = {expr};")
    for i,name in enumerate(circuit.outputs):
        out.append(f"assign data_o[{i*LANES} +: {LANES}] = {nets[name]};")
    return "\n".join(out + ["endmodule",""])

def transpose(vectors, width):
    columns = []
    for offset in range(0,len(vectors),LANES):
        batch = vectors[offset:offset+LANES]
        padded = batch + ["0"*width]*(LANES-len(batch))
        columns.append("".join("".join(row[bit] for row in reversed(padded)) for bit in range(width)))
    return "\n".join(columns)+"\n"

def bench(top,g,npi,npo,count,seed):
    name = top.split("_g",1)[0].removeprefix("tb_")
    alt = sum(1 << i for i in range(0,g*2,2))
    rng = random.Random(f"gatelock:fixed-pattern:{name}:{seed}:{g}")
    ran = rng.getrandbits(g*2)
    substitutions = {"TOP":top,"G":g,"PI":npi,"PO":npo,"N":count,"L":LANES,
                     "ALT":f"{g*2}'h{alt:x}","RAN":f"{g*2}'h{ran:x}"}
    s = (ROOT/"verification/tb/packed.sv.in").read_text(encoding="utf-8")
    for k,v in substitutions.items():
        s = s.replace(f"@{k}@",str(v))
    return s

def run(cfg,work,eqs,timeout):
    name,g = cfg["benchmark"],cfg["gates"]
    top = cfg["simulation_top"]
    loc = f"benchmarks/original/{name}.bench"
    plans = f"generated/{name}/g{g:02}/selection.json"
    path = f"generated/{name}/vectors.mem"
    sel = json.loads((ROOT/plans).read_text())
    circ = parse(ROOT/loc)
    npi,npo = len(circ.inputs),len(circ.outputs)
    selected = {r["output"]:r["index"] for r in sel["selected"]}
    vectors = (ROOT/path).read_text().splitlines()
    if any(len(v)!=npi or any(b not in "01" for b in v) for v in vectors):
        raise ValueError("Malformed packed input vectors")
    d = work/top
    d.mkdir()
    (d/"vectors.mem").write_text(transpose(vectors,npi),encoding="utf-8")
    hdl = lifted(circ,{},eqs,False) + lifted(circ,selected,eqs,True) + bench(top,g,npi,npo,len(vectors),sel["seed"])
    (d/"packed.sv").write_text(hdl,encoding="utf-8")
    ccode, elapsed = command(["iverilog","-g2012","-s",top,"-o","sim.vvp","packed.sv"],d/"compile.log",d,timeout)
    scode = -1
    if ccode == 0 or ccode in {3221225477,-1073741819} and (d/"sim.vvp").is_file():
        scode, t = command(["vvp","sim.vvp"],d/"simulation.log",d,timeout)
        elapsed += t
    log = d/"simulation.log"
    data = log.read_text(errors="replace") if log.is_file() else ""
    rows = []
    for line in data.splitlines():
        if line.startswith("METRIC,"):
            _,test,setting,*m = line.split(",")
            v,b,vc,bc = map(int,m)
            rows.append((top,test,setting,v,b,vc,bc,100*v/vc,100*b/bc))
    status = ("PASS" if scode==0 and len(rows)==g+6 and f"PASS {top}" in data
              else "TIMEOUT" if None in (ccode,scode) else "FAIL" if "FATAL" in data.upper() else "ERROR")
    sources = [loc,plans,path,"scripts/sim_packed.py","verification/tb/packed.sv.in",
               *[f"rtl/gates/locked_{k.lower()}.sv" for k in LOGIC]]
    return (top,"iverilog_packed",status,ccode,scode,round(elapsed,3),sources_hash(sources),
            (log if log.is_file() else d/"compile.log").relative_to(ROOT).as_posix()), rows

def main():
    global LANES
    p = argparse.ArgumentParser()
    p.add_argument("--run-id",required=True)
    p.add_argument("--lanes",type=int,default=256,choices=(256,512,1024,2048))
    p.add_argument("--jobs",type=int,default=3)
    p.add_argument("--case", action="append", default=[], help="Select one or more simulation tops")
    p.add_argument("--timeout",type=int,default=180)
    args = p.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9_-]+",args.run_id):
        p.error("Invalid run ID")
    LANES = args.lanes
    work = ROOT/"results/simulation"/args.run_id
    work.mkdir(parents=True)
    cfgs = [c for c in json.loads((ROOT/"manifests/vivado.json").read_text()) if c["mode"]=="activated" and (not args.case or c["simulation_top"] in args.case)]
    if not cfgs:
        p.error("No matching benchmark simulation tops")
    eqs = expressions()
    command(["iverilog","-V"],work/"version.log",work,30)
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as pool:
        records = list(pool.map(lambda cfg:run(cfg,work,eqs,args.timeout),cfgs))
    write_csv(work/"summary.csv",("case","check","status","compile_exit","simulation_exit","seconds",
              "source_sha256","artifact"),(r for r,_ in records))
    write_csv(work/"corruption.csv",HEADER,(m for _,metrics in records for m in metrics))
    for row,_ in records:
        print(row[0],row[2],row[5])
    return 0 if all(r[2]=="PASS" for r,_ in records) else 1

if __name__=="__main__":
    sys.exit(main())

