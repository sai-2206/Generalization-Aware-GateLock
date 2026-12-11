#!/usr/bin/env python3
"""Read-only wrapper around frozen GateLock verification, simulation, and synthesis helpers."""

from __future__ import annotations

import json
import math
import random
import re
import statistics
import sys
from functools import reduce
from operator import or_
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS_DIR = ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import bench as bench_mod  # noqa: E402
import generate as gen_mod  # noqa: E402
import model_corruption as mc_mod  # noqa: E402
import sim_packed as sp_mod  # noqa: E402
import toolchain as tc_mod  # noqa: E402
import verify as ver_mod  # noqa: E402

GATE_RTL_SOURCES = [ROOT / p for p in gen_mod.GATE_SOURCES]
KEY_MEM_SOURCE = ROOT / gen_mod.MEMORY


def _diff_counts(gold: tuple[int, ...], test: tuple[int, ...], n_vecs: int, npo: int) -> dict:
    per_po_bits = [(g ^ t).bit_count() for g, t in zip(gold, test)]
    any_diff = reduce(or_, (g ^ t for g, t in zip(gold, test)), 0)
    mismatch_vecs = any_diff.bit_count()
    mismatch_bits = sum(per_po_bits)
    return {
        "mismatch_vectors": mismatch_vecs,
        "mismatch_bits": mismatch_bits,
        "vc_pct": (mismatch_vecs / n_vecs) * 100.0 if n_vecs else 0.0,
        "bc_pct": (mismatch_bits / (n_vecs * npo)) * 100.0 if (n_vecs and npo) else 0.0,
        "per_po_bits": per_po_bits,
        "per_po_bc_pct": [(b / n_vecs) * 100.0 if n_vecs else 0.0 for b in per_po_bits],
    }


def _po_dispersion(per_po_bc_pct: list[float]) -> dict:
    total = sum(per_po_bc_pct)
    active_pos = sum(1 for v in per_po_bc_pct if v > 0.0)
    npo = len(per_po_bc_pct)
    mean_v = statistics.mean(per_po_bc_pct) if npo else 0.0
    std_v = statistics.pstdev(per_po_bc_pct) if npo else 0.0
    if total <= 0.0 or npo <= 1:
        norm_entropy = 0.0
    else:
        probs = [v / total for v in per_po_bc_pct if v > 0.0]
        ent = -sum(p * math.log(p) for p in probs)
        norm_entropy = ent / math.log(npo)
    return {
        "active_pos": active_pos,
        "po_bc_min_pct": min(per_po_bc_pct) if per_po_bc_pct else 0.0,
        "po_bc_max_pct": max(per_po_bc_pct) if per_po_bc_pct else 0.0,
        "po_bc_std_pct": std_v,
        "po_norm_entropy": norm_entropy,
        "po_cv": (std_v / mean_v) if mean_v > 0.0 else 0.0,
    }


def evaluate_python_split(
    circ: bench_mod.Circuit,
    lock_indices: dict[str, int],
    vectors: list[str],
    bench_name: str,
    seed: int,
) -> dict:
    g = len(lock_indices)
    npo = len(circ.outputs)
    text = "\n".join(vectors) + "\n"
    primary, count = mc_mod.pack(text, circ.inputs)
    ones = (1 << count) - 1

    gold = mc_mod.evaluate(circ, primary, ones, {}, bad=None, fixed=None)
    t1_out = mc_mod.evaluate(circ, primary, ones, lock_indices, bad=None, fixed=None)
    t1 = _diff_counts(gold, t1_out, count, npo)

    t2_out = mc_mod.evaluate(circ, primary, ones, lock_indices, bad="all", fixed=None)
    t2 = _diff_counts(gold, t2_out, count, npo)
    t2_disp = _po_dispersion(t2["per_po_bc_pct"])

    t3_rows = []
    for idx in range(g):
        out_i = mc_mod.evaluate(circ, primary, ones, lock_indices, bad=idx, fixed=None)
        d_i = _diff_counts(gold, out_i, count, npo)
        t3_rows.append(
            {
                "gate_idx": idx,
                "mismatch_vectors": d_i["mismatch_vectors"],
                "mismatch_bits": d_i["mismatch_bits"],
                "vc_pct": d_i["vc_pct"],
                "bc_pct": d_i["bc_pct"],
            }
        )

    t3_vcs = [r["vc_pct"] for r in t3_rows]
    t3_bcs = [r["bc_pct"] for r in t3_rows]

    fixed_pattern = random.Random(f"gatelock:fixed-pattern:{bench_name}:{seed}:{g}").getrandbits(2 * g)
    t4_out = mc_mod.evaluate(circ, primary, ones, lock_indices, bad=None, fixed=fixed_pattern)
    t4 = _diff_counts(gold, t4_out, count, npo)

    return {
        "vector_count": count,
        "g": g,
        "npo": npo,
        "outputs": list(circ.outputs),
        "t1": {
            "mismatch_vectors": t1["mismatch_vectors"],
            "mismatch_bits": t1["mismatch_bits"],
            "pass": t1["mismatch_vectors"] == 0 and t1["mismatch_bits"] == 0,
        },
        "t2": {
            "mismatch_vectors": t2["mismatch_vectors"],
            "mismatch_bits": t2["mismatch_bits"],
            "vc_pct": t2["vc_pct"],
            "bc_pct": t2["bc_pct"],
            "per_po_bc_pct": {
                po: pct for po, pct in zip(circ.outputs, t2["per_po_bc_pct"])
            },
            **t2_disp,
        },
        "t3": {
            "mean_vc_pct": statistics.mean(t3_vcs) if t3_vcs else 0.0,
            "std_vc_pct": statistics.pstdev(t3_vcs) if t3_vcs else 0.0,
            "min_vc_pct": min(t3_vcs) if t3_vcs else 0.0,
            "max_vc_pct": max(t3_vcs) if t3_vcs else 0.0,
            "mean_bc_pct": statistics.mean(t3_bcs) if t3_bcs else 0.0,
            "std_bc_pct": statistics.pstdev(t3_bcs) if t3_bcs else 0.0,
            "min_bc_pct": min(t3_bcs) if t3_bcs else 0.0,
            "max_bc_pct": max(t3_bcs) if t3_bcs else 0.0,
            "zero_impact_gates": sum(1 for v in t3_bcs if v == 0.0),
            "per_gate": t3_rows,
        },
        "t4": {
            "pattern_hex": f"0x{fixed_pattern:0{(2 * g + 3) // 4}x}",
            "mismatch_vectors": t4["mismatch_vectors"],
            "mismatch_bits": t4["mismatch_bits"],
            "vc_pct": t4["vc_pct"],
            "bc_pct": t4["bc_pct"],
        },
    }


def run_icarus_packed_sim(
    circ: bench_mod.Circuit,
    lock_indices: dict[str, int],
    vectors: list[str],
    bench_name: str,
    g: int,
    seed: int,
    work_dir: Path,
    timeout: int = 300,
) -> dict:
    """Sequential (--jobs 1 equivalent) packed Icarus T1-T4 simulation and parse."""
    work_dir.mkdir(parents=True, exist_ok=True)
    npi = len(circ.inputs)
    npo = len(circ.outputs)
    count = len(vectors)
    top_name = f"{bench_name}_g{g}_top"

    eqs = sp_mod.expressions()
    orig_lifted_sv = sp_mod.lifted(circ, {}, eqs, create_locked=False)
    lifted_sv = sp_mod.lifted(circ, lock_indices, eqs, create_locked=True)
    tb_sv = sp_mod.bench(top_name, g, npi, npo, count, seed)
    mem_text = sp_mod.transpose(vectors, npi)

    orig_sv_path = work_dir / f"{bench_name}_orig_lifted.sv"
    sv_path = work_dir / f"{bench_name}_g{g}_lifted.sv"
    tb_path = work_dir / "tb_packed.sv"
    mem_path = work_dir / "vectors.mem"
    orig_sv_path.write_text(orig_lifted_sv, encoding="utf-8")
    sv_path.write_text(lifted_sv, encoding="utf-8")
    tb_path.write_text(tb_sv, encoding="utf-8")
    mem_path.write_text(mem_text, encoding="utf-8")

    compile_log = work_dir / "compile.log"
    sim_log = work_dir / "sim.log"
    vvp_path = work_dir / "sim.vvp"

    c_code = None
    c_sec_total = 0.0
    compile_attempts = 0
    for attempt in range(1, 4):
        compile_attempts = attempt
        c_code, c_sec = tc_mod.command(
            ["iverilog", "-g2012", "-o", vvp_path.name, orig_sv_path.name, sv_path.name, tb_path.name],
            compile_log,
            work_dir,
            timeout,
        )
        c_sec_total += c_sec
        if c_code == 0:
            break
        # Retry only transient Windows iverilog 0xC0000005 (3221225477) driver exit crash
        if c_code != 3221225477:
            break

    if c_code != 0:
        return {
            "status": "FAIL_COMPILE",
            "compile_exit": c_code,
            "compile_attempts": compile_attempts,
            "compile_seconds": c_sec_total,
            "sim_exit": None,
            "sim_seconds": 0.0,
            "compile_log": str(compile_log.relative_to(ROOT)).replace("\\", "/"),
            "sim_log": str(sim_log.relative_to(ROOT)).replace("\\", "/"),
            "parsed_rows": [],
        }

    s_code, s_sec = tc_mod.command(["vvp", vvp_path.name], sim_log, work_dir, timeout)
    sim_text = sim_log.read_text(encoding="utf-8", errors="replace")
    parsed_rows = []
    # Match METRIC,<T1|T2|T3|T4>,<setting>,<vec_err>,<bit_err>,<N>,<N*PO> emitted by packed.sv.in
    for line in sim_text.splitlines():
        line_s = line.strip()
        if not line_s.startswith("METRIC,"):
            continue
        parts = [p.strip() for p in line_s.split(",")]
        if len(parts) >= 7 and parts[1] in ("T1", "T2", "T3", "T4"):
            vec_err = int(parts[3])
            bit_err = int(parts[4])
            tot_vec = int(parts[5])
            tot_bit = int(parts[6])
            parsed_rows.append(
                {
                    "test": parts[1],
                    "setting": parts[2],
                    "mismatch_vectors": vec_err,
                    "mismatch_bits": bit_err,
                    "vc_pct": (vec_err / tot_vec) * 100.0 if tot_vec else 0.0,
                    "bc_pct": (bit_err / tot_bit) * 100.0 if tot_bit else 0.0,
                }
            )

    passed_banner = "PASS" in sim_text
    return {
        "status": "PASS" if (s_code == 0 and passed_banner) else "FAIL_SIM",
        "compile_exit": c_code,
        "compile_attempts": compile_attempts,
        "compile_seconds": c_sec_total,
        "sim_exit": s_code,
        "sim_seconds": s_sec,
        "compile_log": str(compile_log.relative_to(ROOT)).replace("\\", "/"),
        "sim_log": str(sim_log.relative_to(ROOT)).replace("\\", "/"),
        "raw_lines": [ln for ln in sim_text.splitlines() if ln.strip()],
        "parsed_rows": parsed_rows,
    }


def run_yosys_formal_case(
    case_name: str,
    sources: list[Path],
    miter_sv: str,
    work_dir: Path,
    timeout: int = 300,
) -> dict:
    work_dir.mkdir(parents=True, exist_ok=True)
    miter_path = work_dir / "miter.sv"
    prove_path = work_dir / "prove.ys"
    log_path = work_dir / "yosys.log"
    miter_path.write_text(miter_sv, encoding="utf-8")

    quoted_sources = " ".join(f'"{p.as_posix()}"' for p in sources)
    ys_lines = [
        f"read_verilog -sv {quoted_sources}",
        "read_verilog -sv miter.sv",
        "hierarchy -check -top miter",
        "prep -top miter -flatten",
        "opt -full",
        "sat -verify -prove mismatch 0 -show-inputs -show-outputs",
    ]
    prove_path.write_text("\n".join(ys_lines) + "\n", encoding="utf-8")

    code, sec = tc_mod.command(["yosys", "-s", prove_path.name], log_path, work_dir, timeout)
    log_text = log_path.read_text(encoding="utf-8", errors="replace")
    proved = (code == 0) and ("no model found: SUCCESS!" in log_text)
    vars_match = re.findall(r"(\d+)\s+variables,\s+(\d+)\s+clauses", log_text)
    sat_vars = int(vars_match[-1][0]) if vars_match else None
    sat_clauses = int(vars_match[-1][1]) if vars_match else None
    return {
        "case": case_name,
        "status": "PASS_EQUIVALENT" if proved else "FAIL",
        "exit_code": code,
        "seconds": sec,
        "sat_variables": sat_vars,
        "sat_clauses": sat_clauses,
        "log_path": str(log_path.relative_to(ROOT)).replace("\\", "/"),
    }


def _parse_yosys_stat_block(log_text: str, top_module: str) -> dict:
    header = f"=== {top_module} ==="
    idx = log_text.rfind(header)
    if idx < 0:
        raise ValueError(f"Could not find stat block '{header}' in Yosys log")
    tail = log_text[idx:]
    end_idx = tail.find("End of script")
    if end_idx > 0:
        tail = tail[:end_idx]

    def _extract_int(label: str) -> int:
        m = re.search(rf"^\s*(\d+)\s+{re.escape(label)}\s*$", tail, re.MULTILINE)
        return int(m.group(1)) if m else 0

    wires = _extract_int("wires")
    wire_bits = _extract_int("wire bits")
    public_wires = _extract_int("public wires")
    public_wire_bits = _extract_int("public wire bits")
    ports = _extract_int("ports")
    port_bits = _extract_int("port bits")
    raw_cells = _extract_int("cells")

    cell_types: dict[str, int] = {}
    in_cells = False
    for ln in tail.splitlines():
        if re.match(r"^\s*\d+\s+cells\s*$", ln):
            in_cells = True
            continue
        if in_cells:
            m = re.match(r"^\s+(\d+)\s+(\S+)\s*$", ln)
            if m:
                cell_types[m.group(2)] = int(m.group(1))
            elif ln.strip() == "" or not ln.startswith(" "):
                in_cells = False

    scopeinfo = cell_types.get("$scopeinfo", 0)
    logic_cells = raw_cells - scopeinfo
    return {
        "wires": wires,
        "wire_bits": wire_bits,
        "public_wires": public_wires,
        "public_wire_bits": public_wire_bits,
        "ports": ports,
        "port_bits": port_bits,
        "raw_total_cells": raw_cells,
        "scopeinfo_cells": scopeinfo,
        "logic_cells": logic_cells,
        "cell_types": cell_types,
    }


def run_yosys_synth(
    variant_id: str,
    sources: list[Path],
    top_module: str,
    work_dir: Path,
    timeout: int = 300,
) -> dict:
    work_dir.mkdir(parents=True, exist_ok=True)
    ys_path = work_dir / "synth.ys"
    log_path = work_dir / "yosys.log"
    quoted_sources = " ".join(f'"{p.as_posix()}"' for p in sources)
    ys_lines = [
        f"read_verilog -sv {quoted_sources}",
        f"hierarchy -check -top {top_module}",
        "proc",
        "flatten",
        "opt -full",
        f"synth -top {top_module}",
        "stat",
    ]
    ys_path.write_text("\n".join(ys_lines) + "\n", encoding="utf-8")

    code, sec = tc_mod.command(["yosys", "-s", ys_path.name], log_path, work_dir, timeout)
    log_text = log_path.read_text(encoding="utf-8", errors="replace")
    ok = (code == 0) and ("Found and reported 0 problems." in log_text)
    stats = _parse_yosys_stat_block(log_text, top_module) if code == 0 else {}
    return {
        "variant_id": variant_id,
        "top_module": top_module,
        "status": "PASS" if ok else "FAIL",
        "exit_code": code,
        "seconds": sec,
        "log_path": str(log_path.relative_to(ROOT)).replace("\\", "/"),
        **stats,
    }
