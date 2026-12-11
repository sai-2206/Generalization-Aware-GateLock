# TASK L — Novelty Methodology Finalization and C432 Comparative Pilot

**Date:** 2026-11-29  
**Study Title:** Generalization-Aware Fault-Impact-Based Gate Selection for Input-Dependent Logic Locking  
**Workspace:** `novelty_v1/` (isolated from frozen Task A–J baseline)  
**Evaluation Mode:** Software-only (`Python 3.12.10`, `Yosys 0.71+140`, `Icarus Verilog 14.0 devel --jobs 1` sequential; Vivado/XSim intentionally skipped)

---

## 1. Executive Summary

Task L finalized the comparative study methodology ([novelty_methodology_specification.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_l_novelty_pilot/novelty_methodology_specification.md)), established the isolated `novelty_v1/` software-only evaluation infrastructure, generated 20,000 fresh unique C432 input vectors partitioned cleanly into `train` (`10,000`), `val` (`5,000`), and held-out `test` (`5,000`), and validated the complete end-to-end verification, simulation, synthesis, and generalization-gap pipeline against the frozen canonical C432 random baseline (`seed = 1`, $G \in \{8, 16, 32, 64\}$).

**Implementation Status Disclosure:** In strict accordance with Task L scope, Method 1 (frozen `seed=1` random baseline) is fully validated on C432, and the shared evaluation infrastructure (`eval_common.py`, `dataset_gen.py`, `check_baseline_freeze.py`, `run_c432_pilot.py`) is operational. Method 2 (Fault-Impact Greedy Selection), Method 3 (Proposed Generalization-Aware Selection), secondary random seeds (`2..5`), and benchmarks `c880`/`c1908` are **not yet implemented** pending approval of open algorithmic Decisions `L-D1`, `L-D2`, and `L-D3` documented in [novelty_methodology_specification.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_l_novelty_pilot/novelty_methodology_specification.md).

### Validation Summary

| Check Suite | Scope | Result | Supporting Artifact |
|---|---|---|---|
| Frozen Baseline Integrity (Pre & Post) | All `68` Task J canonical artifacts | `68/68 MATCH` (pre & post) | [baseline_integrity.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_l_novelty_pilot/baseline_integrity.csv) |
| C432 Dataset Generation & Disjointness | `10,000` train / `5,000` val / `5,000` test vs `20,000` historical | `11/11 PASS` (`0` overlap) | [dataset_integrity.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_l_novelty_pilot/dataset_integrity.csv) |
| Sequential Icarus RTL Sim (`T1`–`T4`) & Python Cross-Check | `4` configs $\times$ `3` new splits $\times$ `4` tests | `48/48 PASS`, `48/48 MATCH` | [functional_verification_summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_l_novelty_pilot/functional_verification_summary.csv) |
| Yosys Formal Equivalence (`sat -verify`) | `c432_orig` ref/gen + `4` $\times$ (`open`, `activated`, `fixture`) | `14/14 PASS_EQUIVALENT` | [formal_verification_summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_l_novelty_pilot/formal_verification_summary.csv) |
| Generic Yosys Synthesis (`$scopeinfo` excluded) | `c432_orig` + `4` $\times$ (`_top`, `_open`, `_activity_fixture`) | `13/13 PASS` | [yosys_resource_summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_l_novelty_pilot/yosys_resource_summary.csv) |

---

## 2. Phase L2 — Isolated Workspace & Dataset Verification

### 2.1 `novelty_v1/` Workspace Components Created
- Configuration: [novelty_v1.json](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/novelty_v1/config/novelty_v1.json) and [README.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/novelty_v1/README.md)
- Pipeline scripts:
  - [check_baseline_freeze.py](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/novelty_v1/pipeline/check_baseline_freeze.py)
  - [dataset_gen.py](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/novelty_v1/pipeline/dataset_gen.py)
  - [eval_common.py](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/novelty_v1/pipeline/eval_common.py) (imports `bench.py`, `generate.py`, `model_corruption.py`, `sim_packed.py`, `toolchain.py`, `verify.py` read-only)
  - [run_c432_pilot.py](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/novelty_v1/pipeline/run_c432_pilot.py)

### 2.2 C432 Dataset Manifest & Disjointness Proof

| Split | Vectors | Unique | Width | Seed Tag | SHA-256 (Prefix) | Dataset File |
|---|---:|---:|---:|---|---|---|
| `train` | `10,000` | `10,000` | `36` | `gatelock:novelty_v1:c432:train:v1` | `ca8f6143edab...` | [train_vectors.mem](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/novelty_v1/datasets/c432/train_vectors.mem) |
| `val` | `5,000` | `5,000` | `36` | `gatelock:novelty_v1:c432:val:v1` | `91fcdb1e6bd7...` | [val_vectors.mem](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/novelty_v1/datasets/c432/val_vectors.mem) |
| `test` | `5,000` | `5,000` | `36` | `gatelock:novelty_v1:c432:test:v1` | `5a8b4777b836...` | [test_vectors.mem](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/novelty_v1/datasets/c432/test_vectors.mem) |
| `historical_baseline` | `20,000` | `20,000` | `36` | `gatelock:bench:c432:1` (frozen) | `c2fc5b1415fb...` | [vectors.mem](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/generated/c432/vectors.mem) |

Full digest records and `11/11 PASS` verification checks (`0` collisions skipped; `0` pairwise overlap across `train`, `val`, `test`, and `historical_baseline`) are stored in [dataset_manifest.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_l_novelty_pilot/dataset_manifest.csv) and [dataset_integrity.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_l_novelty_pilot/dataset_integrity.csv).

---

## 3. Phase L3 — C432 Frozen Random Baseline Validation

### 3.1 Fault-Response & Generalization Gap Summary (Seed = 1)

Across all four nested random configurations (`G = 8, 16, 32, 64`) and all splits (`train`, `val`, `test`, `historical_baseline`), golden active simulation (`T1`) produced exact `0` vector/bit mismatches (`PASS`). Full per-split metrics are in [c432_random_baseline_metrics.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_l_novelty_pilot/c432_random_baseline_metrics.csv) and [generalization_summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_l_novelty_pilot/generalization_summary.csv).

| $G$ | Split | T2 VC% | T2 BC% | T2 Active POs | T2 $H_{\text{norm}}$ | T3 Mean VC% | T3 Mean BC% | T4 VC% | T4 BC% |
|---:|---|---:|---:|:---:|---:|---:|---:|---:|---:|
| `8` | `train` | `57.08` | `25.4900` | `7/7` | `0.9634` | `21.7750` | `9.3996` | `46.59` | `23.0843` |
| `8` | `val` | `56.58` | `25.5914` | `7/7` | `0.9647` | `21.8125` | `9.5754` | `46.38` | `23.5229` |
| `8` | `test` (held-out) | `57.80` | `26.5143` | `7/7` | `0.9628` | `22.3600` | `9.8239` | `48.00` | `24.3514` |
| `8` | `historical_20k` | `57.465` | `25.9700` | `7/7` | `0.9620` | `22.0287` | `9.6028` | `46.91` | `23.5593` |
| `16` | `train` | `60.22` | `28.4286` | `7/7` | `0.9598` | `18.0919` | `7.7211` | `55.90` | `26.0386` |
| `16` | `val` | `59.96` | `28.7657` | `7/7` | `0.9613` | `18.0113` | `7.7646` | `55.42` | `26.1486` |
| `16` | `test` (held-out) | `61.54` | `29.6400` | `7/7` | `0.9591` | `18.4788` | `8.0084` | `56.60` | `26.9800` |
| `16` | `historical_20k` | `61.06` | `29.1779` | `7/7` | `0.9580` | `18.3100` | `7.8854` | `56.66` | `26.5986` |
| `32` | `train` | `87.96` | `35.8943` | `7/7` | `0.9522` | `16.8350` | `6.6537` | `74.08` | `30.0557` |
| `32` | `val` | `87.12` | `35.9514` | `7/7` | `0.9524` | `16.8206` | `6.7145` | `73.16` | `30.2686` |
| `32` | `test` (held-out) | `87.90` | `36.6743` | `7/7` | `0.9521` | `17.0063` | `6.8366` | `74.88` | `31.1057` |
| `32` | `historical_20k` | `87.815` | `36.2286` | `7/7` | `0.9521` | `16.9569` | `6.7654` | `74.04` | `30.3021` |
| `64` | `train` | `97.76` | `36.8014` | `7/7` | `0.9488` | `18.9291` | `7.2766` | `80.66` | `33.4843` |
| `64` | `val` | `97.68` | `36.9543` | `7/7` | `0.9486` | `18.8938` | `7.3197` | `79.76` | `33.3429` |
| `64` | `test` (held-out) | `98.10` | `37.5000` | `7/7` | `0.9490` | `19.2175` | `7.5205` | `81.04` | `34.4000` |
| `64` | `historical_20k` | `97.605` | `37.1679` | `7/7` | `0.9489` | `19.1243` | `7.4241` | `81.085` | `33.9250` |

**Baseline Generalization Behavior (Random Seed = 1):** Because random selection is input-independent (no overfitting to `train`), absolute `|train - test|` generalization gaps fall entirely within Monte Carlo finite-sample noise:
- `T2 VC%` `|train - test|`: `0.72` pp (`G=8`), `1.32` pp (`G=16`), `0.06` pp (`G=32`), `0.34` pp (`G=64`).
- `T2 BC%` `|train - test|`: `1.0243` pp (`G=8`), `1.2114` pp (`G=16`), `0.7800` pp (`G=32`), `0.6986` pp (`G=64`).
- Zero-impact gates under `T3`: `0` out of $G$ across all `G` and splits.

### 3.2 Sequential Icarus Cross-Check & Windows Stability Telemetry

- All `48` functional test evaluations (`12` sequential `iverilog`/`vvp` invocations $\times$ `T1, T2, T3 sum, T4 seeded`) completed with `rtl_status = PASS` and `python_rtl_match = MATCH` (zero vector/bit discrepancy vs `model_corruption.py`).
- Bounded retry handling captured 3 transient Windows `iverilog` driver exit violations (`exit = 3221225477` / `0xC0000005` during compilation of `c432_g8 val` requiring `2` attempts, `c432_g8 test` requiring `3` attempts, and `c432_g32 train` requiring `3` attempts). Zero `vvp` runtime failures occurred.

### 3.3 Yosys Formal Equivalence & Generic Resource Characterization

- **Formal Equivalence (`14/14 PASS_EQUIVALENT`):** Verified `c432_original_reference` (`0.219s`), `c432_original_generated` (`0.172s`), and `open_bench`, `activated`, and `single_fault_fixture` for all four $G \in \{8, 16, 32, 64\}$ (`0.187s` to `8.297s` for `g64 single_fault_fixture`).
- **Generic Yosys Synthesis (`13/13 PASS`, excluding `$scopeinfo`):**

| Config ($G$) | Role / Module | Raw Cells | `$scopeinfo` Excluded | Net Logic Cells | Delta vs `c432_orig` | Logic Overhead % |
|---:|---|---:|---:|---:|---:|---:|
| `0` | `c432_orig` | `122` | `0` | `122` | `0` | `0.00%` |
| `8` | `c432_g8_top` (activated) | `138` | `16` | `122` | `0` | `0.00%` |
| `8` | `c432_g8_open` | `164` | `8` | `156` | `+34` | `+27.87%` |
| `8` | `c432_g8_activity_fixture` | `165` | `8` | `157` | `+35` | `+28.69%` |
| `16` | `c432_g16_top` (activated) | `155` | `32` | `123` | `+1` | `+0.82%` |
| `16` | `c432_g16_open` | `202` | `16` | `186` | `+64` | `+52.46%` |
| `16` | `c432_g16_activity_fixture` | `214` | `16` | `198` | `+76` | `+62.30%` |
| `32` | `c432_g32_top` (activated) | `187` | `64` | `123` | `+1` | `+0.82%` |
| `32` | `c432_g32_open` | `256` | `32` | `224` | `+102` | `+83.61%` |
| `32` | `c432_g32_activity_fixture` | `269` | `32` | `237` | `+115` | `+94.26%` |
| `64` | `c432_g64_top` (activated) | `250` | `128` | `122` | `0` | `0.00%` |
| `64` | `c432_g64_open` | `353` | `64` | `289` | `+167` | `+136.89%` |
| `64` | `c432_g64_activity_fixture` | `384` | `64` | `320` | `+198` | `+162.30%` |

These figures confirm that evaluating `_top` alone masks locking overhead due to constant `INIT=4'b1100` folding (`0%–0.82%` net delta), whereas `_open` (`+27.87%` to `+136.89%`) and `_activity_fixture` (`+28.69%` to `+162.30%`) transparently expose locked gate and LUT memory complexity. Full cell-type breakdowns (`$_AND_`, `$_NAND_`, `$_MUX_`, etc.) are logged in [yosys_resource_summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_l_novelty_pilot/yosys_resource_summary.csv).

---

## 4. Runtime Summary and Next Steps

Total end-to-end C432 validation wall time was `105.672s` ([execution_runtime_summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_l_novelty_pilot/execution_runtime_summary.csv)), dominated by sequential `c432_g64` Icarus simulations (`23.125s` train, `11.656s` val, `11.625s` test) and `c432_g64_single_fault_fixture` Yosys SAT (`8.297s`).

Before proceeding to selector implementation (Task M), review and sign off on pending algorithmic Decisions **L-D1** (greedy baseline objective), **L-D2** (generalization-aware objective & tuning grid), and **L-D3** (`c880`/`c1908` split scaling) in [novelty_methodology_specification.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_l_novelty_pilot/novelty_methodology_specification.md).
