#!/usr/bin/env python3
"""Deterministic gate selectors (Random baseline, Greedy reference, and Generalization-Aware)."""

from __future__ import annotations

import math
import random
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS_DIR = ROOT / "scripts"
if str(SCRIPTS_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPTS_DIR))

import bench as bench_mod  # noqa: E402
import model_corruption as mc_mod  # noqa: E402


def _eval_t2_per_po_bits(
    circ: bench_mod.Circuit,
    primary: dict[str, int],
    ones: int,
    gold: tuple[int, ...],
    lock_indices: dict[str, int],
) -> list[int]:
    out = mc_mod.evaluate(circ, primary, ones, lock_indices, bad="all", fixed=None)
    return [(g ^ x).bit_count() for g, x in zip(gold, out)]


def _norm_entropy(per_po_bits: list[int], npo: int) -> float:
    total = sum(per_po_bits)
    if total <= 0 or npo <= 1:
        return 0.0
    probs = [b / total for b in per_po_bits if b > 0]
    return (-sum(p * math.log(p) for p in probs)) / math.log(npo)


def select_random(circ: bench_mod.Circuit, seed: int, bench_name: str, max_g: int = 64) -> list[bench_mod.Gate]:
    pool = bench_mod.candidates(circ)
    random.Random(f"gatelock:select:{bench_name}:{seed}").shuffle(pool)
    return pool[:max_g]


def select_greedy_ref(
    circ: bench_mod.Circuit,
    train_vectors: list[str],
    max_g: int = 64,
    tie_tol: float = 1e-12,
) -> tuple[list[bench_mod.Gate], list[dict]]:
    """Incremental T2 all-bad Bit Corruption greedy reference selector (train only)."""
    pool = bench_mod.candidates(circ)
    gate_to_src_idx = {g.output: i for i, g in enumerate(circ.source_gates)}
    pool_sorted = sorted(pool, key=lambda g: gate_to_src_idx[g.output])

    text = "\n".join(train_vectors) + "\n"
    primary, count = mc_mod.pack(text, circ.inputs)
    ones = (1 << count) - 1
    gold = mc_mod.evaluate(circ, primary, ones, {}, bad=None, fixed=None)

    selected: list[bench_mod.Gate] = []
    remaining = list(pool_sorted)
    trace: list[dict] = []

    for step in range(max_g):
        base_map = {g.output: idx for idx, g in enumerate(selected)}
        best_gate = None
        best_score = -1.0
        best_src_idx = 10**9
        for cand in remaining:
            trial_map = dict(base_map)
            trial_map[cand.output] = step
            per_po = _eval_t2_per_po_bits(circ, primary, ones, gold, trial_map)
            bc_pct = (sum(per_po) / (count * len(circ.outputs))) * 100.0
            src_idx = gate_to_src_idx[cand.output]
            if (bc_pct > best_score + tie_tol) or (
                abs(bc_pct - best_score) <= tie_tol and src_idx < best_src_idx
            ):
                best_score = bc_pct
                best_gate = cand
                best_src_idx = src_idx
        assert best_gate is not None
        selected.append(best_gate)
        remaining.remove(best_gate)
        trace.append(
            {
                "step": step + 1,
                "output": best_gate.output,
                "op": best_gate.op,
                "source_gate_index": best_src_idx,
                "train_t2_bc_pct": round(best_score, 6),
            }
        )
    return selected, trace


def select_generalization_aware(
    circ: bench_mod.Circuit,
    train_vectors: list[str],
    max_g: int = 64,
    lam: float = 1.0,
    alpha: float = 5.0,
    num_folds: int = 5,
    tie_tol: float = 1e-12,
) -> tuple[list[bench_mod.Gate], list[dict]]:
    """5-fold variance & PO-entropy regularized incremental selector (train only)."""
    pool = bench_mod.candidates(circ)
    gate_to_src_idx = {g.output: i for i, g in enumerate(circ.source_gates)}
    pool_sorted = sorted(pool, key=lambda g: gate_to_src_idx[g.output])

    npo = len(circ.outputs)
    fold_size = len(train_vectors) // num_folds
    folds = []
    for k in range(num_folds):
        lo = k * fold_size
        hi = len(train_vectors) if k == num_folds - 1 else (k + 1) * fold_size
        sub = train_vectors[lo:hi]
        f_primary, f_count = mc_mod.pack("\n".join(sub) + "\n", circ.inputs)
        f_ones = (1 << f_count) - 1
        f_gold = mc_mod.evaluate(circ, f_primary, f_ones, {}, bad=None, fixed=None)
        folds.append((f_primary, f_ones, f_count, f_gold))

    selected: list[bench_mod.Gate] = []
    remaining = list(pool_sorted)
    trace: list[dict] = []

    for step in range(max_g):
        base_map = {g.output: idx for idx, g in enumerate(selected)}
        best_gate = None
        best_obj = -1e18
        best_stats: tuple[float, float, float] = (0.0, 0.0, 0.0)
        best_src_idx = 10**9

        for cand in remaining:
            trial_map = dict(base_map)
            trial_map[cand.output] = step
            fold_bcs = []
            agg_po = [0] * npo
            for (fp, fo, fc, fg) in folds:
                p_bits = _eval_t2_per_po_bits(circ, fp, fo, fg, trial_map)
                fold_bcs.append((sum(p_bits) / (fc * npo)) * 100.0)
                for j in range(npo):
                    agg_po[j] += p_bits[j]
            mean_bc = statistics.mean(fold_bcs)
            std_bc = statistics.pstdev(fold_bcs)
            norm_ent = _norm_entropy(agg_po, npo)
            obj = mean_bc - lam * std_bc + alpha * norm_ent
            src_idx = gate_to_src_idx[cand.output]

            if (obj > best_obj + tie_tol) or (
                abs(obj - best_obj) <= tie_tol and src_idx < best_src_idx
            ):
                best_obj = obj
                best_gate = cand
                best_stats = (mean_bc, std_bc, norm_ent)
                best_src_idx = src_idx

        assert best_gate is not None
        selected.append(best_gate)
        remaining.remove(best_gate)
        trace.append(
            {
                "step": step + 1,
                "output": best_gate.output,
                "op": best_gate.op,
                "source_gate_index": best_src_idx,
                "fold_mean_bc_pct": round(best_stats[0], 6),
                "fold_std_bc_pct": round(best_stats[1], 6),
                "train_po_norm_entropy": round(best_stats[2], 6),
                "objective": round(best_obj, 6),
            }
        )
    return selected, trace
