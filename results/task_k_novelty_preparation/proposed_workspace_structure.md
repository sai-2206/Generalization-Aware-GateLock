# Proposed Versioned Workspace Structure for Novelty Experiments

**Date:** 2026-11-29  
**Design Principle:** Strict isolation from all frozen Task A–J baseline artifacts (`benchmarks/`, `config/`, `generated/`, `manifests/`, `reference/`, `rtl/`, `scripts/`, `security/`, `verification/`, `vivado/`, `results/task_*`).

---

## 1. Proposed Directory Layout

All novelty code, datasets, generated circuits, and results live in a dedicated versioned directory tree under the project root:

```text
GateLock_Base_Paper/
  novelty_v1/                              # Versioned novelty workspace (v1)
    README.md                              # Novelty protocol, CLI commands, and scope
    config/
      novelty_v1.json                      # Approved split sizes, seeds, objectives, Yosys settings
    datasets/
      c432/
        train_vectors.mem                  # Disjoint training set (for selector scoring)
        val_vectors.mem                    # Disjoint validation set (for generalization tuning)
        test_vectors.mem                   # Disjoint held-out evaluation set (+ baseline vectors.mem cross-check)
        split_manifest.json                # Seeds, PRNG domain tags, SHA-256, zero-overlap proof
      c880/ ...
      c1908/ ...
    selectors/
      __init__.py
      common.py                            # Imports scripts/bench.py & scripts/model_corruption.py helpers (read-only)
      random_selector.py                   # Wraps/mirrors baseline random selection (seed=1 + optional multi-seed)
      greedy_fault_selector.py             # Generalized fault-impact greedy selector (C432, C880, C1908)
      generalization_aware_selector.py     # Proposed generalization-aware fault-impact selector
    pipeline/
      generate_variants.py                 # Calls scripts/generate.py rtl()/active_rtl()/locked_bench() -> novelty_v1/generated/
      verify_formal.py                     # Yosys formal equivalence (open_bench, activated, fixture)
      verify_sim.py                        # Packed Icarus RTL T1-T4 (--jobs 1) + Python model cross-check
      run_yosys_synth.py                   # Consistent Yosys synth + stat (excludes $scopeinfo)
      run_security.py                      # Conventional SAT (gl_sat_attack.sat_attack) & G=8 brute force
      compare_selectors.py                 # Aggregates metrics, generalization gap, plots, and review bundle
      check_baseline_freeze.py             # Verifies 68 frozen baseline hashes from Task J before/after runs
    generated/
      <selector>/                          # random | greedy | gen_aware
        <benchmark>/                       # c432 | c880 | c1908
          g08/ g16/ g32/ g64/              # _open.sv, _top.sv, _activity_fixture.sv, _locked.bench, selection.json
    manifests/
      novelty_designs.json                 # Complete manifest across all selectors x benchmarks x G
  results/
    novelty_v1/                            # Isolated experimental outputs per run ID
      c432_pilot/                          # Phase 1: Initial C432 validation (Random vs Greedy vs Gen-Aware)
      full_matrix/                         # Phase 2: C432 + C880 + C1908 comparative evaluation
      yosys_synth/                         # Consistent Yosys logic-resource synthesis logs & CSVs
      sat/                                 # Comparative SAT attack traces & summaries
      bruteforce/                          # Comparative G=8 brute-force results
      comparison_tables/                   # Final comparative CSVs, plots, and review bundle
```

---

## 2. Frozen Baseline Guardrails

1. **Zero Writes to Frozen Directories:** Every script in `novelty_v1/pipeline/` writes exclusively under `novelty_v1/` and `results/novelty_v1/`.
2. **Read-Only Reuse:** Shared primitives (`scripts/bench.py`, `scripts/generate.py` helper functions, `scripts/model_corruption.py`, `scripts/verify.py`, `scripts/toolchain.py`, `security/sat/gl_sat_attack.py`, `rtl/gates/*.sv`, `rtl/memory/gl_key2.sv`) are imported/referenced read-only without modification.
3. **Automated Freeze Guard:** `check_baseline_freeze.py` verifies all 68 SHA-256 digests in [baseline_reference_manifest.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_j_baseline_closure/baseline_reference_manifest.csv) prior to and after every novelty run.
4. **Phased Rollout:** Execute and validate completely on **C432** (`novelty_v1/c432_pilot`) before scaling to **C880** and **C1908**.
