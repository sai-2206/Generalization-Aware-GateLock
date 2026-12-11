"""Run independent Yosys equivalence and RTL simulations with auditable logs."""
import argparse
from collections import defaultdict
import concurrent.futures
import csv
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time

from bench import parse, sha
from generate import ROOT, GATE_SOURCES, MEMORY
from toolchain import command

C17 = sorted(str(p.relative_to(ROOT).as_posix()) for p in (ROOT / "rtl/c17").glob("*.sv"))
SMALL = sorted(str(p.relative_to(ROOT).as_posix()) for p in (ROOT / "rtl/idkll_example").glob("*.sv"))
COMBINED = "rtl/memory/key_mem.sv"

def xsim_sources(sources, work):
    """Give units without a directive the bench's time unit in run-local copies."""
    files = []
    for i, name in enumerate(sources):
        path = ROOT / name
        text = path.read_text(encoding="utf-8-sig")
        if not re.search(r"(?m)^\s*`timescale\b", text):
            path = work / f"timescale-{i}-{path.name}"
            path.write_text("`timescale 1ns/1ps\n" + text, encoding="utf-8")
        files.append(str(path.as_posix()))
    return files
def sources_hash(sources):
    h = hashlib.sha256()
    for p in sources:
        path = ROOT / p
        h.update(p.encode() + b"\0" + path.read_bytes() + b"\0")
    return h.hexdigest()

def primitives(circuit, npi, top):
    nkey = len(circuit.inputs) - npi
    ports = f"input [{npi-1}:0] data_i, output [{len(circuit.outputs)-1}:0] data_o"
    if nkey:
        ports += f", input [{nkey-1}:0] key_i"
    nets = {}
    lines = [f"module {top}({ports});"]
    for i, net in enumerate(circuit.inputs):
        nets[net] = f"data_i[{i}]" if i < npi else f"key_i[{i-npi}]"
    for i, g in enumerate(circuit.gates):
        target = f"b{i}"
        lines.append(f"wire {target};")
        lines.append(f"{g.op.lower()} ({target}, {', '.join(nets[n] for n in g.args)});")
        nets[g.output] = target
    for i, output in enumerate(circuit.outputs):
        lines.append(f"assign data_o[{i}] = {nets[output]};")
    return "\n".join(lines + ["endmodule", ""])

def ports(name, npi, npo, nkey=0, ninit=0, param=""):
    return (f"{name}{param} left(.data_i(data_i), .data_o(a)"
            f"{', .key_i(key_i)' if nkey else ''}{', .init_i(init_i)' if ninit else ''});")

def shared_ports(npi, nkey=0, ninit=0):
    extra = f", input [{nkey-1}:0] key_i" if nkey else ""
    extra += f", input [{ninit-1}:0] init_i" if ninit else ""
    return f"input [{npi-1}:0] data_i{extra}, output mismatch"

def pair(name, npi, npo, left, right, nkey=0, ninit=0):
    return (f"module {name}({shared_ports(npi,nkey,ninit)});\n"
            f"(* keep *) wire [{npo-1}:0] a,b;\n{left}\n{right}\n"
            "assign mismatch = |(a ^ b);\nendmodule\n")

def right(top, npi, npo, nkey=0, ninit=0, param=""):
    return ports(top, npi, npo, nkey, ninit, param).replace(" left(", " right(").replace("data_o(a)", "data_o(b)")

def c17_miter():
    c = ".n1(data_i[4]),.n2(data_i[3]),.n3(data_i[2]),.n6(data_i[1]),.n7(data_i[0])"
    return pair("miter", 5, 2, f"c17_orig left({c},.n22(a[1]),.n23(a[0]));",
                f"c17_gatelock_top right({c},.n22(b[1]),.n23(b[0]));")

def original_miter(name, circuit):
    npi, npo = len(circuit.inputs), len(circuit.outputs)
    inputs = ", ".join(f".{'N' if name == 'c1908' else 'n'}{pin}(data_i[{i}])" for i,pin in enumerate(circuit.inputs))
    outputs = ", ".join(f".{'N' if name == 'c1908' else 'n'}{pin}(b[{i}])" for i,pin in enumerate(circuit.outputs))
    rev = "c1908" if name == "c1908" else f"{name}_archive"
    return primitives(circuit, npi, "bench_ref") + pair(
        "miter", npi, npo, ports("bench_ref", npi, npo), f"{rev} right({inputs}, {outputs});")

def formal_cases(configs):
    yield "c17", "activated", ["rtl/gates/locked_nand.sv", COMBINED, *C17], c17_miter(), None
    for cfg in configs:
        name, g, mode = cfg["benchmark"], cfg["gates"], cfg["mode"]
        original = f"benchmarks/original/{name}.bench"
        circuit = parse(ROOT / original)
        npi, npo = len(circuit.inputs), len(circuit.outputs)
        if mode == "original":
            sv = f"reference/rtl/{name}_{'orig.sv' if name != 'c1908' else 'unused'}"
            if name == "c1908":
                sv = "reference/rtl/c1908.v"
            rename = None if name == "c1908" else f"rename {name}_orig {name}_archive"
            yield name, "original_reference", [sv], original_miter(name, circuit), rename
            yield name, "original_generated", cfg["sources"], (
                primitives(circuit, npi, "bench_ref") + pair("miter", npi, npo,
                ports("bench_ref", npi, npo), right(cfg["top"], npi, npo))), None
            continue
        top = f"{name}_g{g}"
        folder = f"generated/{name}/g{g:02}"
        base = f"generated/{name}/{name}_orig.sv"
        if mode == "activated":
            hdl = pair("miter", npi, npo, ports(f"{name}_orig", npi, npo), right(cfg["top"], npi, npo))
            yield top, "activated", [base, *cfg["sources"]], hdl, None
            fixture = f"{top}_activity_fixture"
            # Check the exact fault fixture used by T3 against each production INIT parameterization.
            sub = []
            for i in range(g):
                value = (int("c"*g,16) & ~(15 << (4*i))) | (3 << (4*i))
                setup = f"{4*g}'h{value:x}"
                test = f"single_{i}"
                ref = f"{top}_top #(.INITS({setup})) reference_dut(.data_i(data_i), .data_o(a));"
                actual = f"{fixture} fixture_dut(.data_i(data_i), .init_i({setup}), .data_o(b));"
                sub.append(pair(test, npi, npo, ref, actual))
            body = f"module miter(input [{npi-1}:0] data_i, output mismatch);\n(* keep *) wire [{g-1}:0] fails;\n"
            body += "\n".join(f"single_{i} c{i}(data_i, fails[{i}]);" for i in range(g))
            body += "\nassign mismatch = |fails;\nendmodule\n"
            yield top, "single_fault_fixture", [*cfg["sources"], f"{folder}/{fixture}.sv"], "".join(sub) + body, None
        else:
            bench = parse(ROOT / f"{folder}/{top}_locked.bench", allow_key_ports=True)
            if bench.inputs != (*circuit.inputs, *(f"keyinput{i}" for i in range(2*g))) or bench.outputs != circuit.outputs:
                raise ValueError(f"{top}: BENCH port mapping mismatch")
            hdl = primitives(bench, npi, "bench_ref") + pair("miter", npi, npo,
                ports("bench_ref", npi, npo, 2*g), right(cfg["top"], npi, npo, 2*g), 2*g)
            yield top, "open_bench", cfg["sources"], hdl, None

def formal(case, out, timeout):
    top, label, sources, hdl, rename = case
    work = out / f"{top}_{label}"
    work.mkdir()
    (work / "miter.sv").write_text(hdl, encoding="utf-8")
    read = "read_verilog -sv " + " ".join(f'"{(ROOT / p).as_posix()}"' for p in sources)
    ys = [read]
    if rename:
        ys.append(rename)
    ys += ["read_verilog -sv miter.sv", "hierarchy -check -top miter",
           "prep -top miter -flatten", "opt -full",
           "sat -verify -prove mismatch 0 -show-inputs -show-outputs -show a -show b"]
    # In the combined fixture miter outputs a/b are inside the submodules.
    if label == "single_fault_fixture":
        ys[-1] = "sat -verify -prove mismatch 0 -show-inputs -show-outputs -show fails"
    (work / "prove.ys").write_text("\n".join(ys) + "\n", encoding="utf-8")
    code, elapsed = command(["yosys", "-s", "prove.ys"], work / "yosys.log", work, timeout)
    log = (work / "yosys.log").read_text(errors="replace")
    status = ("TIMEOUT" if code is None else "PASS_EQUIVALENT" if code == 0 and "no model found: SUCCESS!" in log
              else "FAIL_COUNTEREXAMPLE" if "model found: FAIL!" in log else "ERROR")
    return {"case": top, "check": label, "status": status, "exit_code": code, "seconds": round(elapsed, 3),
            "source_sha256": sources_hash(sources), "miter_sha256": sha(work / "miter.sv"),
            "artifact": (work / "yosys.log").relative_to(ROOT).as_posix()}

def simulation(case, out, timeout, engine, expected_metrics=None):
    top, sources, vector = case
    work = out / top
    work.mkdir()
    files = [(ROOT / f).as_posix() for f in sources]
    if engine == "iverilog":
        compile_cmd = ["iverilog", "-g2012", "-s", top, "-o", "sim.vvp", *files]
        ccode, elapsed = command(compile_cmd, work / "compile.log", work, timeout)
        usable = ccode == 0 and (work / "sim.vvp").is_file()
        sim_cmd = ["vvp", "sim.vvp"]
        if vector:
            sim_cmd += [f"+vectors={(ROOT / vector).as_posix()}", "+wave=sample.vcd"]
    else:
        ccode, elapsed = command(["xvlog", "-sv", *xsim_sources(sources, work)], work / "compile.log", work, timeout)
        usable = ccode == 0 and not re.search(r"(?m)^ERROR:", (work/"compile.log").read_text(errors="replace"))
        if usable:
            ccode, t = command(["xelab", "-mt", "2", "-debug", "typical", top, "-s", top], work / "elaborate.log", work, timeout)
            elapsed += t
            usable = ccode == 0 and (work/"xsim.dir"/top/("xsimk.exe" if os.name=="nt" else "xsimk")).is_file()
        ports_to_capture = " ".join(f"/{top}/{name}" for name in ("x","golden","good","bad"))
        wave = (f"open_vcd sample.vcd\nlog_vcd [get_objects {{{ports_to_capture}}}]\nrun 16 ns\nclose_vcd\n"
                if vector else "log_wave -r /\n")
        (work / "waves.tcl").write_text(wave + "run all\nquit\n", encoding="utf-8")
        sim_cmd = ["xsim", top, "-tclbatch", "waves.tcl", "-wdb", "sample.wdb"]
        if vector:
            sim_cmd += ["-testplusarg", f"vectors={(ROOT / vector).as_posix()}"]
    log = work / "simulation.log"
    scode = None
    if usable:
        scode, t = command(sim_cmd, log, work, timeout)
        elapsed += t
    text = log.read_text(errors="replace") if log.exists() else ""
    status = ("TIMEOUT" if ccode is None or usable and scode is None else "PASS"
              if usable and scode == 0 and f"PASS {top}" in text else "FAIL" if "FATAL" in text.upper() else "ERROR")
    metrics = []
    named = defaultdict(list)
    for line in text.splitlines():
        fields = line.strip().removeprefix("INFO: ").split(",")
        if fields[0] == "METRIC":
            test, setting = fields[1:3]
            vc, bc, vn, bn = map(int, fields[3:])
            metrics.append((top, test, setting, vc, bc, vn, bn, 100*vc/vn, 100*bc/bn))
        elif fields[0] in SMALL_HEADERS:
            named[fields[0]].append(fields[1:])
    expected = expected_metrics if expected_metrics is not None else (int(top.rsplit("_g",1)[1])+6 if vector else 0)
    if status == "PASS" and len(metrics) != expected:
        status = "ERROR"
    for key, rows in named.items():
        with (work / (key.lower() + ".csv")).open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(SMALL_HEADERS[key])
            writer.writerows(rows)
    return {"case": top, "check": engine, "status": status, "compile_exit": ccode, "simulation_exit": scode,
            "seconds": round(elapsed, 3), "source_sha256": sources_hash(sources + ([vector] if vector else [])),
            "artifact": (log if log.exists() else work / "compile.log").relative_to(ROOT).as_posix()}, metrics

SMALL_HEADERS = {
    "TRUTH": ("key_K1K2","AB","AND_NAND_OR_NOR_XOR_XNOR","idkll_locked","original_xor"),
    "FIXED_GATE": ("gate_index","key_K1K2","matching_inputs_of_4"),
    "COMBINED": ("address","row"), "DISTRIBUTED": ("init","address","row"),
    "TABLE_II": ("chosen_input","survivor_mask"), "C17_INPUT": ("input","golden","activated","swapped"),
    "C17_FIXED": ("key","matching_inputs","total_inputs"), "C17_BAD": ("mismatching_inputs","total_inputs"),
}

def sim_cases(configs, units=False):
    yield "tb_small", [*GATE_SOURCES, *SMALL, MEMORY, COMBINED, "verification/tb/tb_small.sv"], None
    yield "tb_c17_gatelock", ["rtl/gates/locked_nand.sv", COMBINED, *C17, "verification/tb/tb_c17_gatelock.sv"], None
    if not units:
        for cfg in configs:
            if cfg["mode"] == "activated":
                top = cfg["simulation_top"]
                yield top, cfg["simulation_sources"], f"generated/{cfg['benchmark']}/vectors.mem"

def write_csv(dest, keys, rows):
    with dest.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(keys)
        writer.writerows(rows)

def main():
    p = argparse.ArgumentParser()
    p.add_argument("mode", choices=("formal","sim","units"))
    p.add_argument("--engine", choices=("iverilog","xsim"), default="iverilog")
    p.add_argument("--run-id", required=True)
    p.add_argument("--jobs", type=int, default=2)
    p.add_argument("--timeout", type=int, default=300)
    p.add_argument("--case", action="append", help="Run only the named simulation tops")
    args = p.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9_-]+", args.run_id):
        p.error("Invalid run ID")
    configs = json.loads((ROOT / "manifests/vivado.json").read_text())
    goal = "formal" if args.mode == "formal" else "simulation"
    out = ROOT / "results" / goal / args.run_id
    out.mkdir(parents=True)
    metric_rows = []
    if args.mode == "formal":
        cases = list(formal_cases(configs))
        runner = lambda case: (formal(case, out, args.timeout), [])
        tool = "yosys"
    else:
        cases = list(sim_cases(configs, args.mode == "units"))
        if args.case:
            cases = [case for case in cases if case[0] in args.case]
            if len(cases) != len(set(args.case)):
                p.error("Unknown simulation top")
        runner = lambda case: simulation(case, out, args.timeout, args.engine)
        tool = "iverilog" if args.engine == "iverilog" else "xsim"
    version_code, _ = command([tool, "-V" if tool != "xsim" else "-version"], out / "version.log", out, 30)
    rows = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.jobs) as executor:
        for row, metrics in executor.map(runner, cases):
            print(row["case"], row["check"], row["status"], row["seconds"], flush=True)
            metric_rows.extend(metrics)
            rows.append(row)
    write_csv(out / "summary.csv", rows[0], (row.values() for row in rows))
    if metric_rows:
        write_csv(out / "corruption.csv", ("case","test","setting","mismatch_vectors","mismatch_bits",
                  "vectors","bits","vc_percent","bc_percent"), metric_rows)
        write_csv(out / "single_fault_summary.csv", ("case","gates","vc_min","vc_mean","vc_max","bc_min","bc_mean","bc_max"),
                  ((case, len(group), min(vc), sum(vc)/len(vc), max(vc), min(bc), sum(bc)/len(bc), max(bc))
                   for case in dict.fromkeys(r[0] for r in metric_rows)
                   if (group := [r for r in metric_rows if r[0] == case and r[1] == "T3"])
                   and (vc := [r[-2] for r in group]) and (bc := [r[-1] for r in group])))
    return 0 if all(row["status"].startswith("PASS") for row in rows) else 1

if __name__ == "__main__":
    sys.exit(main())

