"""Check port order and record current source hashes and reuse verification pointers."""
import argparse
import csv
from pathlib import Path
import re
import shutil

from bench import parse, sha
from verify import ROOT, write_csv

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--units",required=True)
    ap.add_argument("--formal",required=True)
    a = ap.parse_args()
    n = "c1908"
    bench = parse(ROOT/f"benchmarks/original/{n}.bench")
    text = re.sub(r"//[^\n]*", "", (ROOT/"reference/rtl/c1908.v").read_text())
    groups = re.search(r"module\s+c1908\s*\(([^)]*)\)\s*;\s*input\s+([^;]*);\s*output\s+([^;]*);",text,re.S)
    if not groups:
        raise ValueError("Could not parse the supplied Verilog interface")
    ports = [tuple(n.strip() for n in group.split(",")) for group in groups.groups()]
    ins, outs = tuple(f"N{i}" for i in bench.inputs),tuple(f"N{i}" for i in bench.outputs)
    if ports != [(*ins,*outs),ins,outs]:
        raise ValueError("C1908 Verilog declaration order differs from BENCH")
    proof = ROOT/"results/formal"/a.formal
    with (proof/"summary.csv").open(newline="", encoding="utf-8") as f:
        verification = {(r["case"],r["check"]):(r["status"],r["artifact"]) for r in csv.DictReader(f)}
    units = ROOT/"results/simulation"/a.units
    with (units/"summary.csv").open(newline="", encoding="utf-8") as f:
        tests = {r["case"]:(r["status"],r["artifact"]) for r in csv.DictReader(f)}
    docs = ROOT/"docs"
    audit = docs/"reuse_manifest.csv"
    with audit.open(newline="",encoding="utf-8") as f:
        reader = csv.DictReader(f)
        rows = [row for row in reader if row["disposition"] != "NEW"]
        fields = reader.fieldnames
    used = {}
    for row in rows:
        dest = row["destination"]
        if not dest or not (ROOT/dest).is_file():
            continue
        used[dest]=row["source"]
        result = None
        if dest.startswith(("rtl/gates/","rtl/memory/")):
            result=tests["tb_small"]
        elif dest.startswith("rtl/c17/") or dest.startswith("verification/tb/tb_c17"):
            result=tests["tb_c17_gatelock"]
        elif dest.startswith(("reference/rtl/","benchmarks/original/")):
            result=verification[(Path(dest).stem.removesuffix("_orig"),"original_reference")]
        if result:
            row["verification"] = f"{row['verification']}; {result[0]} {result[1]}".lstrip("; ")
    generated = []
    for folder in ("benchmarks","config","generated","manifests","reference/rtl","rtl","scripts","security","verification","vivado"):
        for path in sorted((ROOT/folder).rglob("*")):
            if path.is_file() and "__pycache__" not in path.parts:
                path_name=path.relative_to(ROOT).as_posix()
                digest=sha(path)
                generated.append((path_name,digest,used.get(path_name,""),"REUSED_OR_MODIFIED" if path_name in used else "NEW"))
                if path_name not in used:
                    rows.append(dict(zip(fields,("",digest,"canonical source or fixture","NEW",path_name,
                                                    "Created for the base-paper implementation","See results/status.csv"))))
    with audit.open("w",newline="",encoding="utf-8") as f:
        out=csv.DictWriter(f,fieldnames=fields)
        out.writeheader()
        out.writerows(rows)
    write_csv(docs/"source_manifest.csv",("path","sha256","source","disposition"),generated)
    print("PASS: C1908 BENCH and Verilog PI, PO and module order agree.")
    print(f"Recorded {len(generated)} canonical file hashes.")

if __name__ == "__main__":
    main()

