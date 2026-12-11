"""Build the canonical evidence index from completed run summaries."""
import argparse
import csv
import json
from pathlib import Path
import re

from verify import ROOT, write_csv
from bench import sha

HEADER = ("stage","benchmark","gates","external_key_bits","seed","run_id","source_sha256",
          "tool_version","status","artifact","reason")

def rel(path):
    return path.relative_to(ROOT).as_posix()

def read_rows(base):
    with (base/"summary.csv").open(newline="",encoding="utf-8") as file:
        return list(csv.DictReader(file))

def bench_case(name):
    match = re.match(r"(?:tb_)?(c\d+)(?:_g(\d+))?",name)
    return (match.group(1),int(match.group(2) or 0)) if match else (name,0)

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--units",required=True)
    p.add_argument("--formal",required=True)
    p.add_argument("--generation",required=True)
    p.add_argument("--t1",required=True)
    p.add_argument("--packed",required=True)
    p.add_argument("--model",required=True)
    p.add_argument("--vivado",required=True)
    p.add_argument("--theory",required=True)
    p.add_argument("--scalar")
    p.add_argument("--xsim")
    p.add_argument("--xsim-blocked", action="store_true")
    a = p.parse_args()
    if any(not re.fullmatch(r"[A-Za-z0-9_-]+",s) for s in vars(a).values() if isinstance(s,str)):
        p.error("Invalid run ID")
    results = ROOT/"results"
    configs = json.loads((ROOT/"manifests/vivado.json").read_text())
    seeds = {(c["benchmark"],c["gates"]):json.loads(
             (ROOT/f"generated/{c['benchmark']}/g{c['gates']:02}/selection.json").read_text())["seed"]
             for c in configs if c["mode"]=="activated"}
    ig = "Icarus Verilog 14.0 devel (s20260301-1293-g24acba16b-dirty)"
    yosys = "Yosys 0.71+128 (8759daead)"
    rows = []
    def add(stage,n,g,run,src,tool,st,artifact,reason="",seed=None):
        rows.append((stage,n,g,4 if n=="c17" and g==2 else 2*g,
                     seeds.get((n,g),"") if seed is None else seed,run,src,tool,st,artifact,reason))
    for result in read_rows(results/"simulation"/a.units):
        if result["case"]=="tb_small":
            for stage,n,g,detail in [(1,"IDKLL",1,"16 deterministic rows and Table II teaching sequence"),
                                      (2,"gate_library",1,"96 Table IV checks and activation"),
                                      (3,"LUT",0,"32 distributed and 4 combined memory rows")]:
                add(stage,n,g,a.units,result["source_sha256"],ig,result["status"],result["artifact"],detail)
            add(8,"IDKLL_and_library",1,a.units,result["source_sha256"],ig,result["status"],result["artifact"],
                "Truth-table fixed-key coverage for the example and all six gate cells")
        else:
            for stage,detail in [(5,"C17 benchmark functional check"),
                                 (6,"32 exhaustive inputs with an independent reference"),
                                 (8,"All 16 keys x 32 inputs in the C17 unit test")]:
                add(stage,"c17",2,a.units,result["source_sha256"],ig,result["status"],result["artifact"],detail)
    generation = results/"generation"/a.generation/"checks.json"
    generation_path = rel(generation)
    parsed_checks = json.loads(generation.read_text())
    for cfg in configs:
        if cfg["mode"]!="activated":
            continue
        n,g = cfg["benchmark"],cfg["gates"]
        selected = ROOT/f"generated/{n}/g{g:02}/selection.json"
        add(4,n,g,a.generation,sha(selected),"Python 3.12.10",parsed_checks["status"],generation_path,
            "Parser controls and deterministic nested selection")
        add(7,n,g,"","", "", "NOT_RUN","","Automated fixed-key recovery was excluded")
        if g==8:
            add(8,n,g,"","", "", "NOT_RUN","","Benchmark-wide fixed-key search was excluded")
    for result in read_rows(results/"formal"/a.formal):
        name,g = bench_case(result["case"])
        if name=="c17":
            g=2
        stage = 5 if result["check"].startswith("original_") else 4 if result["check"]=="open_bench" else 6
        add(stage,name,g,a.formal,result["source_sha256"],yosys,result["status"],result["artifact"],result["check"])
    for run in filter(None,(a.t1,a.packed,a.scalar,a.xsim)):
        folder = results/"simulation"/run
        if (folder/"summary.csv").is_file():
            summary = read_rows(folder)
        else:
            summary = []
            for case in sorted(folder.glob("tb_c*")):
                n,g = bench_case(case.name)
                if not g:
                    continue
                log = case/"simulation.log"
                text = log.read_text(errors="replace") if log.is_file() else ""
                artifact = log if text else case/"compile.log"
                if f"PASS {case.name}" in text:
                    st = "PASS"
                elif "TIMEOUT after" in text:
                    st = "TIMEOUT"
                else:
                    st = "INCOMPLETE"
                summary.append({"case":case.name,"source_sha256":"","status":st,
                                "artifact":rel(artifact),"check":"iverilog_scalar"})
        for result in summary:
            n,g = bench_case(result["case"])
            if not g:
                continue
            title = ("T1, canonical RTL" if run==a.t1 else "T1–T4, lifted 256-lane RTL"
                     if run==a.packed else "T1–T4, scalar canonical RTL")
            add(6,n,g,run,result["source_sha256"],"XSim" if run==a.xsim else ig,
                result["status"],result["artifact"],title)
    model = results/"simulation"/a.model
    for result in read_rows(model):
        n,g = bench_case(result["case"])
        add(6,n,g,a.model,result["source_sha256"],"Python 3.12.10",result["status"],rel(model/"corruption.csv"),
            "Independent Paper Table IV cross-check of T1–T4")
    theory = results/"theory"/a.theory/"table_vi.csv"
    add(8,"Table_VI",0,a.theory,sha(ROOT/"security/theory/calculate.py"),"Python Decimal 3.12.10",
        "PASS" if theory.is_file() else "NOT_RUN",rel(theory),"Arithmetic, not attack measurements")
    for result in read_rows(results/"vivado"/a.vivado):
        add(9,result["benchmark"],int(result["gates"]),a.vivado,result["source_sha256"],"Vivado launch probe",
            result["status"],result["artifact"],f"{result['top']}: {result['reason']}")
    if not a.xsim:
        for n,g in seeds:
            add(6,n,g,"","","XSim","BLOCKED" if a.xsim_blocked else "NOT_RUN",
                f"results/vivado/{a.vivado}/version.log","No XSim results indexed")
    write_csv(results/"status.csv",HEADER,rows)

if __name__=="__main__":
    main()

