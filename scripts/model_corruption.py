"""Independent bit-parallel cross-check of the prescribed T1–T4 stimuli.

Each Python integer packs one scalar signal over the existing functional
vectors. Use the paper's deterministic table, separate from the RTL equations.
This verifies the sampled fault workload and compares against available RTL logs.
"""
import argparse
from collections import defaultdict
import csv
import json
import operator
from functools import reduce
import random
import re
import sys
from time import monotonic

from bench import LOGIC, parse, sha
from verify import ROOT, sources_hash, write_csv

PAPER_IV_K_AB = (
    0b010101,0b011010,0b100101,0b010110, 0b111111,0b111111,0b111111,0b111111,
    0b000010,0b000000,0b000001,0b000000, 0b101010,0b100101,0b011010,0b101001,
)
COMBINE = {"AND":operator.and_, "NAND":operator.and_, "OR":operator.or_,
           "NOR":operator.or_, "XOR":operator.xor, "XNOR":operator.xor}

def pack(text, inputs):
    chunks = [[] for _ in inputs]
    for v in text.splitlines():
        if len(v) != len(inputs) or any(bit not in "01" for bit in v):
            raise ValueError(f"Invalid vector {v!r}")
        for part, bit in zip(chunks, v[::-1]):
            part.append(bit)
    return dict(zip(inputs, (int("".join(bits),2) for bits in chunks))), len(chunks[0])

def locked_table(kind, a, b, k1, k2, ones):
    position = 5 - LOGIC.index(kind)
    total = 0
    terms = [(signal ^ ones, signal) for signal in (k1,k2,a,b)]
    for row, outputs in enumerate(PAPER_IV_K_AB):
        if (outputs >> position) & 1:
            total |= terms[0][(row>>3)&1] & terms[1][(row>>2)&1] & terms[2][(row>>1)&1] & terms[3][row&1]
    return total

def evaluate(circ, primary, ones, lock_indices, bad=None, fixed=None):
    signals = dict(primary)
    for gate in circ.gates:
        args = [signals[n] for n in gate.args]
        i = lock_indices.get(gate.output)
        if i is not None:
            a,b = args
            if fixed is None:
                local = a ^ ones if bad == "all" or bad == i else a
                k1 = k2 = local
            else:
                k1 = ones if fixed >> (2*i) & 1 else 0
                k2 = ones if fixed >> (2*i+1) & 1 else 0
            y = locked_table(gate.op,a,b,k1,k2,ones)
        elif gate.op in {"NOT","BUF"}:
            y = args[0] ^ (ones if gate.op == "NOT" else 0)
        else:
            y = reduce(COMBINE[gate.op],args)
            if gate.op in {"NAND","NOR","XNOR"}:
                y ^= ones
        signals[gate.output] = y
    return tuple(signals[name] for name in circ.outputs)

HEADER = ("case","test","setting","mismatch_vectors","mismatch_bits","vectors","bits","vc_percent","bc_percent")

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--run-id",required=True)
    p.add_argument("--compare-rtl",nargs="*",default=[])
    args = p.parse_args()
    if not all(re.fullmatch(r"[A-Za-z0-9_-]+",name) for name in [args.run_id,*args.compare_rtl]):
        p.error("Invalid run ID")
    out = ROOT/"results/simulation"/args.run_id
    out.mkdir(parents=True)
    rows, report = [], []
    for name in ("c432","c880","c1908"):
        circuit_loc = f"benchmarks/original/{name}.bench"
        vector_loc = f"generated/{name}/vectors.mem"
        circ = parse(ROOT/circuit_loc)
        primary, count = pack((ROOT/vector_loc).read_text(),circ.inputs)
        ones = (1 << count)-1
        golden = evaluate(circ,primary,ones,{})
        for g in (8,16,32,64):
            start = monotonic()
            loc = f"generated/{name}/g{g:02}/selection.json"
            selection = json.loads((ROOT/loc).read_text())
            if selection["source_sha256"] != sha(ROOT/circuit_loc):
                raise ValueError(f"Selection input hash differs for {name} g{g}")
            seed = selection["seed"]
            pool = {row["output"]:row["index"] for row in selection["selected"]}
            case = f"tb_{name}_g{g}"
            scenarios = [("T1","good",None,None),("T2","all_bad","all",None)]
            scenarios += [("T3",str(i),i,None) for i in range(g)]
            width = 2*g
            rng = random.Random(f"gatelock:fixed-pattern:{name}:{seed}:{g}")
            fixed = [0,(1<<width)-1,sum(1<<i for i in range(0,width,2)),rng.getrandbits(width)]
            scenarios += [("T4",f"{k:0{width}b}",None,k) for k in fixed]
            for test, setting, bad, key in scenarios:
                actual = evaluate(circ,primary,ones,pool,bad,key)
                mismatch = [a ^ b for a,b in zip(actual,golden)]
                v = reduce(operator.or_,mismatch).bit_count()
                b = sum(x.bit_count() for x in mismatch)
                if test == "T1" and v != 0:
                    raise AssertionError(f"{case} activated model mismatch")
                rows.append((case,test,setting,v,b,count,count*len(golden),100*v/count,100*b/(count*len(golden))))
            report.append((case,"PASS",seed,round(monotonic()-start,3),
                           sources_hash([circuit_loc,vector_loc,loc,"scripts/model_corruption.py"])))
            print(case, "PASS", flush=True)
    write_csv(out/"corruption.csv",HEADER,rows)
    write_csv(out/"summary.csv",("case","status","seed","seconds","source_sha256"),report)
    by_case = defaultdict(list)
    for row in rows:
        if row[1]=="T3":
            by_case[row[0]].append(row)
    t3 = []
    for case, subset in by_case.items():
        vc = [row[-2] for row in subset]
        bc = [row[-1] for row in subset]
        t3.append((case,len(subset),min(vc),sum(vc)/len(vc),max(vc),min(bc),sum(bc)/len(bc),max(bc)))
    write_csv(out/"single_fault_summary.csv",("case","gates","vc_min","vc_mean","vc_max","bc_min","bc_mean","bc_max"),t3)
    model = {(r[0],r[1],r[2]): tuple(r[3:7]) for r in rows}
    compared = []
    for run in args.compare_rtl:
        folder = ROOT/"results/simulation"/run
        paths = [q for q in (folder/"corruption.csv",folder/"activation.csv") if q.is_file()]
        for path in paths:
            with path.open(newline="",encoding="utf-8") as f:
                for raw in csv.DictReader(f):
                    case,test,setting = raw["case"].removesuffix("_t1"),raw["test"],raw["setting"]
                    given = tuple(int(raw[k]) for k in HEADER[3:7])
                    wanted = model[(case.removesuffix("_t1"),test,setting)]
                    compared.append((run,case,test,setting,"PASS" if given==wanted else "FAIL",str(given),str(wanted)))
        if not paths:
            # A long-running matrix may already have committed peer simulation logs.
            for path in sorted(folder.glob("*/simulation.log")):
                case = path.parent.name
                lines = path.read_text(errors="replace").splitlines()
                if f"PASS {case}" not in lines or not case.startswith(("tb_c432_", "tb_c880_", "tb_c1908_")):
                    continue
                for line in lines:
                    if line.startswith("METRIC,"):
                        _,test,setting,*raw = line.split(",")
                        given = tuple(map(int,raw))
                        wanted = model[(case.removesuffix("_t1"),test,setting)]
                        compared.append((run,case,test,setting,"PASS" if given==wanted else "FAIL",str(given),str(wanted)))
    write_csv(out/"rtl_crosscheck.csv",("run","case","test","setting","status","rtl","model"),compared)
    if any(r[4] != "PASS" for r in compared):
        raise AssertionError("RTL and independent model metrics disagree")
    print(f"Matched {len(compared)} available RTL metric rows")

if __name__=="__main__":
    main()

