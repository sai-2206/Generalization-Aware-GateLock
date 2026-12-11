"""Generate per-configuration XSim behavioral SAIF from the documented workload."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
from pathlib import Path
import re
import shutil
import sys

from bench import sha
from verify import ROOT, command, sources_hash, write_csv, xsim_sources

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-id", required=True)
    ap.add_argument("--top")
    ap.add_argument("--pilot", action="store_true")
    ap.add_argument("--jobs", type=int, default=1)
    ap.add_argument("--timeout", type=int, default=300)
    args = ap.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9_-]+", args.run_id):
        ap.error("Invalid run ID")
    configs = [c for c in json.loads((ROOT/"manifests/vivado_import.json").read_text())
               if (not args.top or c["top"] == args.top)
               and (not args.pilot or c["benchmark"]=="c432" and c["gates"] in (0,8))]
    if not configs:
        ap.error("Unknown top")
    out = ROOT/"results/vivado_activity"/args.run_id
    out.mkdir(parents=True)
    tcl = ROOT/"vivado/tcl/xsim_activity.tcl"
    def run(cfg):
        top = cfg["top"]
        w = out/top
        w.mkdir()
        power_files = [*cfg["sources"], cfg["activity_source"]]
        data = [cfg["vector_file"]]
        plusargs = ["-testplusarg", f"vectors={(ROOT/cfg['vector_file']).as_posix()}"]
        if cfg["activity_keys"]:
            plusargs += ["-testplusarg", f"keys={(ROOT/cfg['activity_keys']).as_posix()}"]
            data.append(cfg["activity_keys"])
        cmds = [(["xvlog", "-sv", *xsim_sources(power_files, w)], "compile.log"),
                (["xelab", "-mt", "2", "-debug", "typical", "power_tb", "-s", "power_snapshot"], "elaborate.log"),
                (["xsim", "power_snapshot", "-tclbatch", tcl.as_posix(), *plusargs], "simulation.log")]
        code, elapsed, log = 0, 0, w/"compile.log"
        for cmd, name in cmds:
            log = w/name
            code, t = command(cmd,log,w,args.timeout)
            elapsed += t
            if code != 0:
                break
            if name=="elaborate.log" and "Built simulation snapshot" not in log.read_text(errors="replace"):
                code = -1
                break
        saif = w/"activity.saif"
        contents = saif.read_text(errors="replace") if saif.is_file() else ""
        valid = (code == 0 and saif.is_file() and saif.stat().st_size > 0
                 and "PASS power_tb" in log.read_text(errors="replace")
                 and "SAIFILE" in contents[:4096] and re.search(r"\(INSTANCE\s+power_tb\b",contents)
                 and re.search(r"\(INSTANCE\s+dut\b",contents)
                 and re.search(r"\(DURATION\s+[1-9]\d*\)",contents))
        if valid:
            shutil.copyfile(saif,out/f"{top}.saif")
        status = "PASS" if valid else "TIMEOUT" if code is None else "ERROR"
        print(top,status,flush=True)
        return (top,status,code,round(elapsed,3),sources_hash([*power_files,*data,tcl.relative_to(ROOT).as_posix()]),
                sha(saif) if valid else "",sha(ROOT/data[0]),sha(ROOT/data[1]) if len(data)>1 else "",
                cfg["period_ns"],"power_tb/dut" if valid else "",log.relative_to(ROOT).as_posix())
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        rows = list(pool.map(run,configs))
    write_csv(out/"summary.csv",("top","status","exit","elapsed_s","source_sha256","saif_sha256",
              "vectors_sha256","keys_sha256","period_ns","hierarchy","artifact"),rows)
    return 0 if all(r[1]=="PASS" for r in rows) else 1

if __name__ == "__main__":
    sys.exit(main())

