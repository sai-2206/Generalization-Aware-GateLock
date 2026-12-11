"""Fresh tool controls and benchmark identity."""
import argparse
from importlib.metadata import version
import json
import re
import sys

from bench import candidates, parse, sha
from verify import ROOT, command, xsim_sources

SKIP_REASON = "Intentionally skipped (software-only evaluation scope)"

def main():
    cfg_path = ROOT / "config/project.json"
    cfg = json.loads(cfg_path.read_text(encoding="utf-8")) if cfg_path.is_file() else {}
    default_sw_only = bool(cfg.get("software_only", cfg.get("evaluation_mode") == "software_only"))

    p = argparse.ArgumentParser()
    p.add_argument("--run-id", required=True)
    p.add_argument("--timeout", type=int, default=180)
    mode_group = p.add_mutually_exclusive_group()
    mode_group.add_argument("--software-only", dest="software_only", action="store_true", default=default_sw_only)
    mode_group.add_argument("--include-vivado", dest="software_only", action="store_false")
    args = p.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9_-]+", args.run_id):
        p.error("Invalid run ID")
    out = ROOT / "results/preflight" / args.run_id
    out.mkdir(parents=True)
    def run(tag, *argv):
        path = out / f"{tag}.log"
        code, _ = command(argv, path, out, args.timeout)
        return code, path.read_text(errors="replace")
    skip_set = set(cfg.get("skip_tools", ["vivado", "xvlog", "xelab", "xsim"])) if args.software_only else set()
    tools = {}
    for exe in ("vivado", "xvlog", "xelab", "xsim", "yosys", "iverilog", "vvp"):
        if exe in skip_set:
            tools[exe] = {"status": "SKIPPED", "exit": None, "banner": "", "reason": SKIP_REASON}
            continue
        code, log = run(exe, exe, "-V" if exe in ("yosys", "iverilog", "vvp") else "-version")
        tools[exe] = {"status": "PASS" if code == 0 else "FAIL", "exit": code,
                      "banner": next((line for line in log.splitlines()[2:]
                      if re.search(r"vivado|yosys|icarus|xelab|xvlog|xsim", line, re.I)), "")}
    equal = "verification/formal/smoke.sv"
    test = "verification/tb/tb_smoke.sv"
    for top, check, marker, expected_code in [("equal", "verify", "no model found: SUCCESS!", 0),
                                              ("unequal", "falsify", "model found: FAIL!", 0)]:
        script = f"{top}.ys"
        (out / script).write_text(f'read_verilog "{(ROOT/equal).as_posix()}"\nprep -top {top}\n'
                                  f'sat -{check} -prove mismatch 0 -show-inputs\n', encoding="utf-8")
        code, log = run(top, "yosys", "-s", script)
        passed = (code == expected_code if expected_code == 0 else code != 0) and marker in log
        tools[f"formal_{top}"] = {"status": "PASS" if passed else "FAIL", "exit": code, "pass": passed}
    code, _ = run("compile_smoke", "iverilog", "-g2012", "-s", "tb_smoke", "-o",
                   "smoke.vvp", str(ROOT / equal), str(ROOT / test))
    scode, log = run("simulation_smoke", "vvp", "smoke.vvp") if code == 0 and (out/"smoke.vvp").is_file() else (None, "")
    ipass = code == scode == 0 and "ICARUS PASS" in log
    tools["icarus_smoke"] = {"status": "PASS" if ipass else "FAIL", "compile_exit": code,
                             "simulation_exit": scode, "pass": ipass}
    if args.software_only or "xsim" in skip_set:
        tools["xsim_smoke"] = {"status": "SKIPPED", "compile_exit": None, "elaborate_exit": None,
                               "simulation_exit": None, "pass": None, "reason": SKIP_REASON}
    else:
        code, _ = run("xsim_compile", "xvlog", "-sv", *xsim_sources([equal, test], out))
        elab, _ = run("xsim_elaborate", "xelab", "tb_smoke", "-s", "smoke") if code == 0 else (None, "")
        scode, log = run("xsim_control", "xsim", "smoke", "-runall") if elab == 0 else (None, "")
        xpass = code == elab == scode == 0 and "ICARUS PASS" in log
        tools["xsim_smoke"] = {"status": "PASS" if xpass else "FAIL", "compile_exit": code,
                               "elaborate_exit": elab, "simulation_exit": scode, "pass": xpass}
    if args.software_only or "vivado" in skip_set:
        tools["target_part"] = {"status": "SKIPPED", "pass": None, "reason": SKIP_REASON}
    else:
        (out/"part.tcl").write_text('if {[llength [get_parts -quiet xc7a35tcpg236-1]] != 1} {exit 1}\n'
                                    'puts "PART PRESENT xc7a35tcpg236-1"\nexit 0\n', encoding="utf-8")
        code, log = run("part", "vivado", "-mode", "batch", "-source", "part.tcl")
        tpass = code == 0 and "PART PRESENT xc7a35tcpg236-1" in log
        tools["target_part"] = {"status": "PASS" if tpass else "FAIL", "pass": tpass}
    benches = {}
    for path in sorted((ROOT / "benchmarks/original").glob("*.bench")):
        circ = parse(path)
        benches[path.stem] = {"inputs": len(circ.inputs), "outputs": len(circ.outputs), "assignments": len(circ.gates),
                              "eligible": len(candidates(circ)), "sha256": sha(path)}
    overall_pass = all(entry["status"] in ("PASS", "SKIPPED") for entry in tools.values())
    summary = {"evaluation_mode": "software_only" if args.software_only else "full",
               "overall_status": "PASS" if overall_pass else "FAIL",
               "python": sys.version, "python_executable": sys.executable,
               "packages": {k: version(k) for k in ("python-sat", "numpy", "matplotlib")},
               "tools": tools, "benchmarks": benches}
    (out/"summary.json").write_text(json.dumps(summary, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(summary, indent=2))
    return 0 if overall_pass else 1

if __name__ == "__main__":
    sys.exit(main())

