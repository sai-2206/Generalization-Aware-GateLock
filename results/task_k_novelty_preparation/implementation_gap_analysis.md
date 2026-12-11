# Implementation Gap Analysis for Novelty Comparative Study

**Proposed Novelty:** Generalization-Aware Fault-Impact-Based Gate Selection for Input-Dependent Logic Locking  
**Date:** 2026-11-29  
**Scope:** Read-only gap assessment against frozen baseline (`GateLock_Base_Paper`)

---

## 1. Existing vs. Missing Capabilities Summary

| Capability Area | Existing in `GateLock_Base_Paper` | Missing / Gap for Proposed Comparative Study |
|---|---|---|
| **Random Gate Selection** | **Present (Frozen):** `scripts/generate.py` uses `random.Random(f"gatelock:select:{name}:{seed}")` over `bench.candidates(circuit)` for nested `G={8,16,32,64}`. | Needs multi-seed wrapper (if multi-seed variance is approved) and novelty-workspace emitter that does not overwrite frozen `generated/`. |
| **Fault-Impact Greedy Selection** | **Absent from active workspace:** Legacy `c880_greedy_select.py` is recorded only as `ARCHIVE ONLY` in `docs/reuse_manifest.csv` (`Gate_LOCK_HST/Gate_Lock_claude/c880/scripts/`), and was C880-specific. | Need a generalized, benchmark-agnostic fault-impact greedy selector (`C432`, `C880`, `C1908`) supporting configurable corruption objectives and deterministic tie-breaking. |
| **Generalization-Aware Selection** | **Absent:** No existing implementation or specification in the workspace. | Need full design and implementation once methodology parameters (objective, cross-validation/split regularization, tie-breaking) are approved. |
| **Train / Validation / Held-Out Datasets** | **Absent:** Only a single shared 20,000-vector `generated/<bench>/vectors.mem` (`seed=1`) exists per benchmark. | Need disjoint, seed-separated `train`, `validation`, and `held_out_test` vector datasets per benchmark with cryptographic uniqueness/non-overlap verification. |
| **Parameterizable Circuit & TB Generator** | **Partial:** `rtl()`, `active_rtl()`, `locked_bench()` in `scripts/generate.py` are pure/reusable, but `main()` hardcodes `generated/` and `manifests/vivado.json`. | Need novelty-scoped generator wrapper emitting designs, manifests, and TBs strictly under the versioned novelty directory. |
| **Yosys Synthesis & Area Comparison** | **Partial:** Task I validated `synth -top <top>; stat` on `c432_orig` and `c432_g8_top` manually (`$scopeinfo` cells identified). No automated Yosys PPA collector exists. | Need a standardized Yosys synthesis runner/parser that runs identical settings across all selectors and **excludes `$scopeinfo` metadata cells** from logic counts. |
| **Packed RTL & Formal Verification Runners** | **Partial:** `sim_packed.py`, `verify.py`, `execute_task_f.py` hardcode `manifests/vivado.json` and `generated/`. | Need selector-parameterized wrappers calling `verify.py`/`sim_packed.py` helpers against novelty manifests (with `--jobs 1` for Windows Icarus). |
| **Cross-Selector Statistical Reporting** | **Absent:** Existing aggregators cover only the single random baseline (`seed=1`). | Need paired comparison tables and plots (Random vs. Greedy vs. Generalization-Aware across train/val/held-out corruption, generalization gap, SAT DIPs/status, Yosys cell overhead). |

---

## 2. Specific Technical Gaps to Address Before Implementation

1. **Data Leakage Prevention:** Using `generated/<bench>/vectors.mem` for both greedy/generalization-aware gate scoring and final T1–T4 evaluation would leak test vectors into gate selection. Disjoint training/validation/test generation must be built first.
2. **Baseline Artifact Isolation:** `generate.py`, `verify.py`, `sim_packed.py`, `model_corruption.py`, `gl_sat_attack.py`, and `gl_bruteforce.py` default to `generated/` and `manifests/`. All novelty scripts must accept explicit `--out-dir` / manifest paths and include an automated pre/post check against `results/task_j_baseline_closure/baseline_reference_manifest.csv` so no frozen file is ever touched.
3. **Yosys `$scopeinfo` Filtering:** Yosys `0.71+140` emits `$scopeinfo` cells in hierarchical/flattened SV designs (`16` cells in `c432_g8_top`, `0` in `c432_orig`). Any automated Yosys `stat` parser must filter out `$scopeinfo` (and report raw vs. logic-only cell counts transparently).
4. **SAT `dips` Metric Normalization:** `gl_sat_attack.py` logs `dips = iterations` (`actual_dips + 1`). Novelty comparison tables must record `actual_dips = len(dip_trace)` alongside solver iterations for clarity.
5. **Windows Icarus Parallelism:** Novelty RTL simulation wrappers must default to `--jobs 1` on Windows to avoid intermittent `0xC0000005` driver exits.
