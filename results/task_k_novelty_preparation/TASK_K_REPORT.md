# TASK K — Novelty Preparation and Existing Implementation Audit Report

- **Project:** GateLock Base-Paper Reproduction & Proposed Novelty
- **Task:** Task K — Read-Only Novelty Preparation and Existing Implementation Audit
- **Proposed Novelty:** Generalization-Aware Fault-Impact-Based Gate Selection for Input-Dependent Logic Locking
- **Comparative Arms:** (1) Original Random Gate Selection, (2) Fault-Impact Greedy Selection, (3) Proposed Generalization-Aware Selection
- **Date:** 2026-11-29 | **Final Evaluation:** December 4, 2026
- **Status:** **INSPECTION COMPLETE (Frozen Baseline Untouched; Awaiting Methodology Sign-Off Before Implementation)**

---

## 1. Executive Summary

A read-only architectural and codebase inspection was performed across `GateLock_Base_Paper` to prepare for the comparative novelty study while keeping all frozen Task A–J baseline artifacts unchanged.

### Key Findings
1. **Selection Modules:**
   - **Random Selection (Active, Frozen):** Implemented in [generate.py](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/scripts/generate.py) (`random.Random(f"gatelock:select:{name}:{seed}")`) over two-input eligible gates from [bench.py](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/scripts/bench.py).
   - **Greedy Selection (Absent from Active Tree):** Historical `c880_greedy_select.py` (`SHA-256: 1b048ae62be55c25...`) is listed solely as `ARCHIVE ONLY` in [reuse_manifest.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/docs/reuse_manifest.csv) and was excluded from `GateLock_Base_Paper`. A generalized greedy fault-impact selector (`C432`, `C880`, `C1908`) must be implemented in the novelty workspace.
   - **Generalization-Aware Selection:** Proposed new functionality (not yet implemented).
2. **Dataset Split Status:** **No separate training, validation, or held-out evaluation datasets exist.** Currently each benchmark has only a single shared 20,000-vector file (`generated/<bench>/vectors.mem`, `seed=1`). Disjoint splits must be generated inside the novelty workspace to avoid data leakage.
3. **High-Leverage Reusable Core:** Existing helper functions in [bench.py](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/scripts/bench.py), [generate.py](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/scripts/generate.py), [model_corruption.py](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/scripts/model_corruption.py) (`0.016–0.25s` for 20,000-vector T1–T4 evaluation in Python!), [sim_packed.py](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/scripts/sim_packed.py), [verify.py](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/scripts/verify.py), [toolchain.py](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/scripts/toolchain.py), [gl_sat_attack.py](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/security/sat/gl_sat_attack.py), and [gl_bruteforce.py](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/security/bruteforce/gl_bruteforce.py) can be reused read-only without rewriting core GateLock RTL or miter logic.
4. **Prioritized Rollout:** Prioritize **C432** (36 PI, 7 PO, 160 gates, 101 eligible) as the fast initial validation pilot before scaling to **C880** (255 eligible) and **C1908** (378 eligible).

---

## 2. Existing Infrastructure vs. Proposed Functionality

| Component | Existing Capability (Read-Only / Frozen) | Proposed Novelty Extension (`novelty_v1/`) |
|---|---|---|
| **Netlist Parsing & Pool** | `scripts/bench.py` (`parse`, `candidates`) | Reuse directly via import (`DIRECT_IMPORT`) |
| **Gate Selection** | `scripts/generate.py` (Random `seed=1` only) | Implement `greedy_fault_selector.py` and `generalization_aware_selector.py` in `novelty_v1/selectors/` |
| **Datasets** | Single `generated/<bench>/vectors.mem` (`20,000` vectors) | Generate strictly disjoint `train`, `val`, `test` `.mem` splits under `novelty_v1/datasets/` |
| **RTL / BENCH Emission** | `scripts/generate.py` (`rtl`, `active_rtl`, `locked_bench`) + `rtl/gates/*.sv`, `rtl/memory/gl_key2.sv` | Wrap helper functions in `novelty_v1/pipeline/generate_variants.py` writing only to `novelty_v1/generated/` |
| **Fast Scoring / Model** | `scripts/model_corruption.py` (`pack`, `evaluate`, `T1–T4`) | Reuse `pack`/`evaluate` as core Python bit-parallel fault-impact evaluator |
| **RTL Functional Sim** | `scripts/sim_packed.py` (256..2048-lane Icarus SV), `scripts/verify.py`, `verification/tb/*.sv.in` | Wrap in `novelty_v1/pipeline/verify_sim.py` using `--jobs 1` for Windows Icarus |
| **Formal Equivalence** | `scripts/verify.py` (`primitives`, `pair`), `scripts/execute_task_f.py` | Wrap in `novelty_v1/pipeline/verify_formal.py` (36 checks/selector: `open_bench`, `activated`, `single_fault_fixture`) |
| **Synthesis / Area** | Task I Yosys smoke (`synth -top <top>; stat`) | Automate in `novelty_v1/pipeline/run_yosys_synth.py` with identical settings, **excluding `$scopeinfo` cells** |
| **Security Attacks** | `security/sat/gl_sat_attack.py` (`sat_attack`), `security/bruteforce/gl_bruteforce.py` (`exhaustive_brute_force`) | Wrap in `novelty_v1/pipeline/run_security.py` (recording `actual_dips = len(dip_trace)`) |
| **Freeze Guard** | [baseline_reference_manifest.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_j_baseline_closure/baseline_reference_manifest.csv) (68 hashes) | Verify all 68 frozen hashes before/after every novelty run |

See [existing_component_inventory.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_k_novelty_preparation/existing_component_inventory.csv), [reusable_modules.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_k_novelty_preparation/reusable_modules.csv), and [implementation_gap_analysis.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_k_novelty_preparation/implementation_gap_analysis.md) for full details.

---

## 3. Frozen Baseline Artifacts (Must Remain Unchanged)

Per Task J's [baseline_reference_manifest.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_j_baseline_closure/baseline_reference_manifest.csv), **68 core baseline files** (plus all Task A–J result directories under `results/`) are frozen:
- `config/project.json`, `manifests/benchmarks.json`, `manifests/vivado.json`
- `benchmarks/original/{c432,c880,c1908}.bench`
- `rtl/gates/locked_{and,nand,or,nor,xor,xnor}.sv`, `rtl/memory/{gl_key2,key_mem}.sv`
- `generated/<bench>/<bench>_orig.sv`, `generated/<bench>/vectors.mem`, and all 12 `g{08,16,32,64}/` directories (`selection.json`, `_open.sv`, `_top.sv`, `_locked.bench`)
- All existing automation/security scripts (`scripts/*.py`, `security/**/*.py`)

---

## 4. Software-Only Computational Budget Estimate

Using measured runtimes from `results/simulation/model-03/summary.csv`, `results/task_e3_reconciliation/reconciled_runtime_summary.csv`, `results/task_f_formal_verification/TASK_F_REPORT.md`, `results/sat/sat-01/summary.csv`, `results/bruteforce/bf-01/summary.csv`, and Task I:

### 4.1 Phase 1 — C432 Initial Validation Pilot (101 eligible gates, $G \in \{8, 16, 32, 64\}$)
- **Selector Scoring (Python bit-parallel `model_corruption.py` style):**
  - Incremental greedy up to $G=64$ evaluates $\sum_{t=0}^{63}(101 - t) = 4,448$ candidate evaluations.
  - At $\sim 0.5\text{--}2\text{ ms}$ per 10,000-vector Python bit-parallel gate-list evaluation on C432 (160 gates), full $G=64$ greedy selection takes **$\sim 3\text{--}10\text{ s}$**; a $K=5$-fold generalization-aware sweep over e.g. 5 $\lambda$ values takes **$\sim 15\text{--}60\text{ s}$**.
- **Verification & Security per Selector (4 C432 configs: `g8, g16, g32, g64`):**
  - Yosys Formal Equivalence (12 checks: `open_bench`, `activated`, `single_fault_fixture`): **$\sim 15\text{--}25\text{ s}$** (parallel `--jobs 3`).
  - Yosys Synthesis (`c432_orig` + 4 open + 4 top = 9 runs): **$\sim 10\text{--}15\text{ s}$**.
  - Packed Icarus RTL Sim (`sim_packed.py` at 2048 lanes, `--jobs 1`): **$< 60\text{ s}$** (even at 256 lanes: `3.6s` + `6.1s` + `~15s` + `43.4s` $\approx 68\text{ s}$).
  - Conventional SAT (`gl_sat_attack.py`, 4 configs): **$< 0.2\text{ s}$**.
  - 16-bit Brute Force (`gl_bruteforce.py`, `G=8` only): **$\sim 10\text{ s}$**.
- **Total C432 Pilot Budget (All 3 Selectors):** **$\sim 5\text{--}8\text{ minutes}$** end-to-end!

### 4.2 Phase 2 — Full Matrix Scaling (C432 + C880 + C1908, 36 Locked Configs = 3 Selectors $\times$ 3 Benchmarks $\times$ 4 $G$)
- **Greedy / Gen-Aware Selection:**
  - C880 (383 gates, 255 eligible $\implies 14,304$ marginal evaluations up to $G=64$): **$\sim 20\text{--}60\text{ s}$** per selector.
  - C1908 (880 gates, 378 eligible $\implies 22,176$ marginal evaluations up to $G=64$): **$\sim 60\text{--}180\text{ s}$** per selector (if incremental prefix caching of upstream gates is used, $\sim 2\text{--}4\times$ faster!).
- **Full Verification & Security across All 3 Selectors (36 designs):**
  - Yosys Formal Equivalence ($3 \times 36 = 108$ proofs): **$\sim 4\text{--}5\text{ minutes}$** (baseline 43 proofs took `77.4s` wall).
  - Yosys Synthesis ($3 \times 24 + 3$ originals $= 75$ runs): **$\sim 1.5\text{--}3\text{ minutes}$**.
  - Packed Icarus RTL Sim (2048 lanes, `--jobs 1` on Windows): **$\sim 8\text{--}12\text{ minutes}$** (baseline 256-lane `g64` took `43.4s + 59.4s + 102.5s = 205.3s`).
  - Conventional SAT (36 cases): **$< 2\text{ s}$**.
  - Bounded 16-bit Brute Force (`G=8`, $3 \times 3 = 9$ cases): **$\sim 3.5\text{ minutes}$** (`9.7s + 21.2s + 38.3s = 69.2s` per selector).
- **Total Full Comparative Study Wall-Clock Budget:** **$\sim 25\text{--}35\text{ minutes}$** on the current Windows host — completely feasible well ahead of the December 4, 2026 evaluation!

---

## 5. Next Steps (Awaiting Owner Decisions)

Before implementing `novelty_v1/`, please review and approve the six items in [methodology_decisions_pending.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_k_novelty_preparation/methodology_decisions_pending.md):
1. Train / validation / held-out test dataset sizes and disjointness policy.
2. Exact baseline greedy fault-impact objective (incremental `T2` BC/VC vs. static `T3`, or external archive `c880_greedy_select.py` alignment).
3. Mathematical formulation of the generalization-aware objective & validation tuning protocol.
4. Nested prefix (`G=8 \subset 16 \subset 32 \subset 64`) vs. independent per-$G$ selection.
5. Single `seed=1` vs. multi-seed random baseline comparison.
6. Yosys synthesis comparison settings (generic `synth` vs. `synth_xilinx`, both excluding `$scopeinfo`).

---

## 6. Task K Deliverable Index

- [TASK_K_REPORT.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_k_novelty_preparation/TASK_K_REPORT.md)
- [existing_component_inventory.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_k_novelty_preparation/existing_component_inventory.csv)
- [reusable_modules.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_k_novelty_preparation/reusable_modules.csv)
- [implementation_gap_analysis.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_k_novelty_preparation/implementation_gap_analysis.md)
- [proposed_workspace_structure.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_k_novelty_preparation/proposed_workspace_structure.md)
- [methodology_decisions_pending.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_k_novelty_preparation/methodology_decisions_pending.md)
- [TASK_K_REVIEW_BUNDLE.txt](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_k_novelty_preparation/TASK_K_REVIEW_BUNDLE.txt)
