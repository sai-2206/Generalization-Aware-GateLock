"""Prepare exact Vivado filesets and optionally run the non-project FPGA matrix."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import csv
import hashlib
import json
from pathlib import Path
import os
import random
import re
import shutil
import sys

from verify import ROOT, C17, SMALL, COMBINED, command, sources_hash
from generate import GATE_SOURCES, MEMORY

TCL = "vivado/tcl/run_core.tcl"
XDC = "vivado/constraints/registered.xdc"

def registered(cfg, pi, po):
    g, top = cfg["gates"], cfg["top"]
    data = f"input wire [{pi-1}:0] data_i"
    out = f"output reg [{po-1}:0] data_o"
    key = f", input wire [{2*g-1}:0] key_i" if cfg["mode"] == "open" else ""
    key_regs = f"    reg [{2*g-1}:0] key_q;\n" if key else ""
    key_sample = "        key_q <= key_i;\n" if key else ""
    key_connection = ", .key_i(key_q)" if key else ""
    return (f"module {top}_registered(input wire clk, {data}{key}, {out});\n"
            f"    reg [{pi-1}:0] launch_q;\n"
            f"    wire [{po-1}:0] result;\n" + key_regs +
            f"    {top} core(.data_i(launch_q){key_connection}, .data_o(result));\n"
            "    always @(posedge clk) begin\n"
            "        launch_q <= data_i;\n" + key_sample +
            "        data_o <= result;\n"
            "    end\nendmodule\n")

def activities(cfg, pi, po, count, seed, measured_period):
    top = cfg["top"]
    g = cfg["gates"]
    vectors = f"generated/{cfg['benchmark']}/vectors.mem"
    width = g*2 if cfg["mode"] == "open" else 0
    rng = random.Random(f"gatelock:power-key:{cfg['benchmark']}:{seed}:{g}")
    keys = "".join(f"{rng.getrandbits(width):0{width}b}\n" for _ in range(count)) if width else None
    extra = f"  reg [{width-1}:0] key, keys [0:{count-1}];\n  string key_path;\n" if width else ""
    conn = ", .key_i(key)" if width else ""
    load = ('    if (!$value$plusargs("keys=%s", key_path)) $fatal(1, "Missing keys plusarg");\n'
            "    $readmemb(key_path, keys);\n") if width else ""
    assign = "      key = keys[i];\n" if width else ""
    tb = (f"`timescale 1ns/1ps\nmodule power_tb;\n"
          f"  reg [{pi-1}:0] data, vectors [0:{count-1}];\n"
          f"  wire [{po-1}:0] response;\n  string vector_path;\n" + extra +
          f"  {top} dut(.data_i(data), .data_o(response){conn});\n"
          '  initial begin\n    if (!$value$plusargs("vectors=%s", vector_path))\n'
          f'      vector_path = "{vectors}";\n'
          "    $readmemb(vector_path, vectors);\n" + load +
          f"    for (integer i=0; i<{count}; i=i+1) begin\n"
          f"      data = vectors[i];\n{assign}      #{measured_period};\n"
          '      if (^response === 1\'bx) $fatal(1, "Unresolved response");\n'
          "    end\n    $display(\"PASS power_tb\");\n    $finish;\n  end\nendmodule\n")
    return tb, keys

def prepare(configs):
    benches = json.loads((ROOT / "manifests/benchmarks.json").read_text())
    rows = []
    for cfg in configs:
        n, g = cfg["benchmark"], cfg["gates"]
        stats = benches[n]
        dims = stats["inputs"], stats["outputs"]
        top = cfg["top"]
        d = ROOT / "vivado/wrappers"
        d.mkdir(parents=True, exist_ok=True)
        wrapper = f"vivado/wrappers/{top}_registered.sv"
        (ROOT / wrapper).write_text(registered(cfg,*dims), encoding="utf-8", newline="\n")
        sim_ports = json.loads((ROOT / f"generated/{n}/g{g or 8:02}/ports.json").read_text())
        folder = ROOT / f"vivado/activity/{top}"
        folder.mkdir(parents=True, exist_ok=True)
        tb, keys = activities(cfg, *dims, sim_ports["vector_count"], sim_ports["seed"], cfg["period_ns"])
        (folder / "power_tb.sv").write_text(tb, encoding="utf-8", newline="\n")
        if keys is not None:
            (folder / "keys.mem").write_text(keys, encoding="utf-8", newline="\n")
        rows.append({**cfg, "vector_file": sim_ports["vectors"],
                     "functional_simulation_only_files": [p for p in cfg["simulation_sources"] if p not in cfg["sources"]],
                     "activity_top": "power_tb", "activity_source": f"vivado/activity/{top}/power_tb.sv",
                     "activity_keys": f"vivado/activity/{top}/keys.mem" if keys is not None else None,
                     "registered_top": top+"_registered", "registered_sources": [*cfg["sources"], wrapper],
                     "registered_constraints": [XDC]})
    (ROOT / "manifests/vivado_import.json").write_text(json.dumps(rows, indent=2) + "\n", encoding="utf-8")
    unit = [{"simulation_top": "tb_small", "design_sources": [*GATE_SOURCES,*SMALL,MEMORY,COMBINED],
             "schematic_tops": ["idkll_original","idkll_locked","idkll_key_memory","idkll_top",
                                "locked_and","locked_nand","locked_or","locked_nor","locked_xor","locked_xnor"],
             "constraints": [], "simulation_sources": [*GATE_SOURCES,*SMALL,MEMORY,COMBINED,"verification/tb/tb_small.sv"]},
            {"simulation_top": "tb_c17_gatelock", "original_top": "c17_orig", "open_top": "c17_locked",
             "activated_top": "c17_gatelock_top", "constraints": [],
             "design_sources": ["rtl/gates/locked_nand.sv",COMBINED,*C17],
             "simulation_sources": ["rtl/gates/locked_nand.sv",COMBINED,*C17,"verification/tb/tb_c17_gatelock.sv"]}]
    (ROOT / "manifests/unit_import.json").write_text(json.dumps(unit, indent=2) + "\n", encoding="utf-8")

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--prepare", action="store_true", help="Generate GUI manifests, activity fixtures and wrapper HDL")
    p.add_argument("--run-id")
    p.add_argument("--top", action="append", help="Select one or more core tops")
    p.add_argument("--pilot", action="store_true", help="Select C432 original, G8 open and G8 activated")
    p.add_argument("--registered", action="store_true", help="Evaluate matched registered wrappers")
    p.add_argument("--jobs", type=int, default=1)
    p.add_argument("--vivado", default=os.environ.get("GATELOCK_VIVADO","vivado"))
    p.add_argument("--timeout", type=int, default=1800)
    p.add_argument("--saif-dir", type=Path, help="Optional directory containing <top>.saif files for every selected top")
    p.add_argument("--strip-path", default="power_tb/dut")
    args = p.parse_args()
    configs = json.loads((ROOT / "manifests/vivado.json").read_text())
    if args.prepare:
        prepare(configs)
        if not args.run_id:
            return 0
    if not args.run_id or not re.fullmatch(r"[A-Za-z0-9_-]+", args.run_id):
        p.error("Supply a valid --run-id for a batch run")
    if args.top:
        configs = [c for c in configs if c["top"] in args.top]
        if len(configs) != len(set(args.top)):
            p.error("Unknown top")
    if args.pilot:
        configs = [c for c in configs if c["benchmark"] == "c432" and c["gates"] in (0, 8)]
        if len(configs) != 3:
            p.error("Pilot requires three cases")
    if args.registered and args.saif_dir:
        p.error("SAIF fixtures are for the combinational cores")
    imports = {c["top"]:c for c in json.loads((ROOT/"manifests/vivado_import.json").read_text())}
    out = ROOT / "results/vivado" / args.run_id
    out.mkdir(parents=True, exist_ok=True)
    executable = args.vivado
    version_code, _ = command([executable,"-version"], out / "version.log", out, 90)
    version_text = (out / "version.log").read_text(errors="replace")
    usable = version_code == 0 and "Vivado v" in version_text
    version = next((line.strip() for line in version_text.splitlines() if line.startswith("Vivado v")), "")
    def evaluate(cfg):
        imported = imports[cfg["top"]]
        top = imported["registered_top"] if args.registered else cfg["top"]
        sources = imported["registered_sources"] if args.registered else cfg["sources"]
        xdc = (imported["registered_constraints"] if args.registered else cfg["constraints"])[0]
        d = out / top
        d.mkdir(exist_ok=True)
        saif = (args.saif_dir / f"{top}.saif").resolve().as_posix() if args.saif_dir else "-"
        input_files = [*sources, xdc, TCL]
        digest = sources_hash(input_files)
        manifest = d / "input.txt"
        manifest.write_text("\n".join([ROOT.resolve().as_posix(),top,cfg["part"],str(cfg["period_ns"]),
                                      xdc,saif,args.strip_path,"registered" if args.registered else "core",*sources]) + "\n",
                            encoding="utf-8")
        log = d / "console.log"
        synth = route = False
        if not usable:
            status = "BLOCKED"
            reason = f"Vivado version probe did not run successfully (exit {version_code})"
            elapsed = 0.0
        elif args.saif_dir and not Path(saif).is_file():
            status, reason, elapsed = "BLOCKED", "Requested SAIF is missing", 0.0
        elif (d/"synth.dcp").is_file() and (d/"route.dcp").is_file() and log.is_file() and f"GATELOCK ROUTE PASS {top}" in log.read_text(errors="replace"):
            synth = route = True
            status = "PASS"
            log_json = log.with_name(log.name + ".json")
            elapsed = 0.0
            if log_json.is_file():
                try:
                    elapsed = json.loads(log_json.read_text(encoding="utf-8")).get("duration_s", 0.0)
                except Exception:
                    pass
            reason = f"reused completed run (synth_marker=True; route_marker=True)"
        else:
            code, elapsed = command([executable,"-mode","batch","-source",(ROOT/TCL).resolve().as_posix(),
                                      "-tclargs",manifest.resolve().as_posix(),d.resolve().as_posix()],log,d,args.timeout)
            transcript = log.read_text(errors="replace")
            synth = f"GATELOCK SYNTH PASS {top}" in transcript and (d/"synth.dcp").is_file()
            route = f"GATELOCK ROUTE PASS {top}" in transcript and (d/"route.dcp").is_file()
            status = "TIMEOUT" if code is None else "PASS" if code == 0 and synth and route else "INCOMPLETE" if synth else "ERROR"
            reason = f"exit={code}; synth_marker={synth}; route_marker={route}"
        row = {"benchmark":cfg["benchmark"], "top":top, "gates":cfg["gates"], "mode":cfg["mode"],
                     "status":status, "reason":reason, "elapsed_s":round(elapsed,3), "source_sha256":digest,
                     "synth_complete":synth,"route_complete":route,"part":cfg["part"],"period_ns":cfg["period_ns"],
                     "measurement":"registered" if args.registered else "core","tool_version":version,
                     "constraint_sha256":hashlib.sha256((ROOT/xdc).read_bytes()).hexdigest(),
                     "activity":"SAIF" if args.saif_dir else "vectorless",
                     "saif_sha256":hashlib.sha256(Path(saif).read_bytes()).hexdigest() if Path(saif).is_file() else "",
                     "artifact":(log if log.exists() else out/"version.log").relative_to(ROOT).as_posix()}
        print(f"{top} {status}", flush=True)
        return row
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        rows = list(pool.map(evaluate, configs))
    with (out / "summary.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f,fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)
    return 0 if all(r["status"] == "PASS" for r in rows) else 1

if __name__ == "__main__":
    sys.exit(main())

