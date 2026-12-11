"""Collect usable Vivado report metrics and matched-stage overheads."""
import argparse
import csv
from pathlib import Path
import re

from verify import ROOT, write_csv

UTIL = {"luts": "Slice LUTs", "lut_logic": "LUT as Logic", "lut_memory": "LUT as Memory",
        "ffs":"Slice Registers", "slices":"Slice", "bram_tiles":"Block RAM Tile"}
POWER = {"total_w": "Total On-Chip Power (W)", "dynamic_w":"Dynamic (W)",
         "static_w":"Device Static (W)", "confidence":"Confidence Level",
         "junction_c":"Junction Temperature (C)", "logic_w":"Logic", "signals_w":"Signals",
         "clocks_w":"Clocks", "io_w":"I/O", "bram_w":"BRAM"}

def report_rows(path):
    if not path.is_file():
        return {}
    rows = {}
    for line in path.read_text(errors="replace").splitlines():
        if line.lstrip().startswith("|"):
            fields = [x.strip() for x in line.strip().strip("|").split("|")]
            if len(fields) > 1:
                rows.setdefault(fields[0].rstrip("* ").strip().casefold(), fields[1])
    return rows

def metric(rows, label):
    raw = rows.get(label.casefold(), "")
    sanitized = raw.replace(",", "")
    return float(sanitized) if re.fullmatch(r"[+-]?\d+(\.\d+)?", sanitized) else None

def timing(path):
    result = {}
    if path.is_file():
        with path.open(encoding="utf-8-sig", newline="") as f:
            for row in csv.DictReader(f):
                group = row.pop("path")
                for label, raw in row.items():
                    result[f"{group}_{label}"] = float(raw) if re.fullmatch(r"[+-]?\d+(\.\d+)?", raw or "") else None
    for group in ("data", "key"):
        report = path.with_name(f"timing_{group}.rpt")
        if not report.is_file():
            continue
        text = report.read_text(errors="replace")
        match = re.search(r"Data Path Delay:\s*([\d.]+)ns\s*\(logic\s+([\d.]+)ns.*?route\s+([\d.]+)ns", text)
        if match:
            for key, raw in zip(("delay_ns", "logic_delay_ns", "route_delay_ns"), match.groups()):
                field = f"{group}_{key}"
                if result.get(field) is None:
                    result[field] = float(raw)
    return result

def overhead(value, baseline):
    return 100*(value-baseline)/baseline if value is not None and baseline not in (None,0) else None

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--run-id", required=True)
    args = p.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9_-]+", args.run_id):
        p.error("Invalid run ID")
    out = ROOT / "results/vivado" / args.run_id
    with (out/"summary.csv").open(newline="", encoding="utf-8") as f:
        cases = list(csv.DictReader(f))
    rows = []
    for case in cases:
        for stage in ("synth","route"):
            report = out / case["top"] / stage
            raw_util = report_rows(report/"utilization.rpt")
            raw_power = report_rows(report/"power.rpt")
            util = {name:metric(raw_util,label) for name,label in UTIL.items()}
            power = {name:metric(raw_power,label) for name,label in POWER.items() if name != "confidence"}
            power["confidence"] = raw_power.get("confidence level")
            if stage == "synth":
                util["slices"] = None
            tm = timing(report/"timing.csv")
            data = {"benchmark":case["benchmark"], "top":case["top"], "variant":case["mode"],
                    "gates":int(case["gates"]), "stage":stage, "activity":case["activity"],
                    "execution_status":case["status"], "source_sha256":case["source_sha256"],
                    **util, **power, "package_io_count":None}
            for category in ("data","key"):
                for name in ("slack_ns","delay_ns","logic_delay_ns","route_delay_ns"):
                    key = f"{category}_{name}"
                    data[key] = tm.get(key)
            data["metrics_status"] = ("AVAILABLE" if data["data_delay_ns"] is not None
                                      and power["total_w"] is not None and util["luts"] is not None else "N/A")
            rows.append(data)
    baseline = {(r["benchmark"],r["stage"],r["activity"]):r for r in rows if r["variant"] == "original"}
    compared = ("luts","dynamic_w","total_w","data_delay_ns")
    for row in rows:
        for name in compared:
            orig = baseline.get((row["benchmark"],row["stage"],row["activity"]),{})
            original = orig.get(name)
            value = row[name]
            row[f"{name}_overhead_percent"] = overhead(value, original)
            row[f"{name}_absolute_delta"] = value-original if value is not None and original is not None else None
    write_csv(out/"metrics.csv", rows[0], (("N/A" if v is None else v for v in row.values()) for row in rows))
    for name in dict.fromkeys(row["benchmark"] for row in rows):
        group = [r for r in rows if r["benchmark"] == name]
        write_csv(out/f"{name}_metrics.csv", group[0],
                  (("N/A" if v is None else v for v in row.values()) for row in group))
    if not any(row["metrics_status"] == "AVAILABLE" for row in rows):
        print("No complete Vivado metrics to plot.")
        return
    plot(out, rows, compared)

def plot(out, rows, compared):
    import os
    os.environ.setdefault("MPLCONFIGDIR", str(out / "matplotlib_cache"))
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    for bench in dict.fromkeys(r["benchmark"] for r in rows):
        fig, axs = plt.subplots(2, 2, figsize=(10, 7), layout="constrained")
        any_data = False
        for ax, metric_name in zip(axs.flat, compared):
            field = f"{metric_name}_overhead_percent"
            for stage in ("synth","route"):
                for variant in ("open","activated"):
                    points = sorted((r["gates"],r[field]) for r in rows if r["benchmark"]==bench
                                    and r["stage"]==stage and r["variant"]==variant and r[field] is not None)
                    if points:
                        x, y = zip(*points)
                        ax.plot(x,y,"o-",label=f"{stage} {variant}")
                        any_data = True
            ax.set(xlabel="Gate replacements",ylabel="Overhead (%)",title=metric_name.replace("_"," "))
            ax.axhline(0,color="0.8")
            if ax.lines and len(ax.lines)>1:
                ax.legend()
        if any_data:
            fig.savefig(out/f"{bench}_overhead.png",dpi=160)
        plt.close(fig)

if __name__ == "__main__":
    main()

