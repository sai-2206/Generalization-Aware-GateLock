#!/usr/bin/env python3
"""Generate isolated RTL, locked BENCH, and selection manifests inside novelty_v1/generated/."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS_DIR = ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import bench as bench_mod  # noqa: E402
import generate as gen_mod  # noqa: E402


def write_method_variants(
    method_id: str,
    bench_name: str,
    bench_path: Path,
    circ: bench_mod.Circuit,
    selected_64: list[bench_mod.Gate],
    gate_counts: list[int],
    metadata: dict,
    out_root: Path | None = None,
) -> dict[int, Path]:
    """Emit _open.sv, _top.sv, _activity_fixture.sv, _locked.bench, and selection.json per G."""
    base_dir = out_root or (ROOT / "novelty_v1" / "generated" / method_id / bench_name)
    base_dir.mkdir(parents=True, exist_ok=True)
    src_sha = bench_mod.sha(bench_path)
    g_dirs: dict[int, Path] = {}

    for g in gate_counts:
        selected = selected_64[:g]
        g_dir = base_dir / f"g{g:02d}"
        g_dir.mkdir(parents=True, exist_ok=True)
        top = f"{bench_name}_g{g}"

        (g_dir / f"{top}_open.sv").write_text(
            gen_mod.rtl(circ, f"{top}_open", selected, "open"), encoding="utf-8", newline="\n"
        )
        (g_dir / f"{top}_top.sv").write_text(
            gen_mod.active_rtl(circ, f"{top}_top", selected), encoding="utf-8", newline="\n"
        )
        (g_dir / f"{top}_activity_fixture.sv").write_text(
            gen_mod.rtl(circ, f"{top}_activity_fixture", selected, "active"),
            encoding="utf-8",
            newline="\n",
        )
        (g_dir / f"{top}_locked.bench").write_text(
            gen_mod.locked_bench(circ, selected), encoding="utf-8", newline="\n"
        )

        sel_payload = {
            "benchmark": bench_name,
            "method_id": method_id,
            "python": sys.version.split()[0],
            "source_sha256": src_sha,
            "gates": g,
            "external_key_bits": 2 * g,
            "logical_memory_bits": 4 * g,
            "metadata": metadata,
            "selected": [
                {
                    "index": i,
                    "source_line": gate.line,
                    "source_gate_index": circ.source_gates.index(gate),
                    "output": gate.output,
                    "op": gate.op,
                    "a": gate.args[0],
                    "b": gate.args[1],
                    "k1": 2 * i,
                    "k2": 2 * i + 1,
                }
                for i, gate in enumerate(selected)
            ],
        }
        (g_dir / "selection.json").write_text(
            json.dumps(sel_payload, indent=2) + "\n", encoding="utf-8", newline="\n"
        )
        g_dirs[g] = g_dir
    return g_dirs
