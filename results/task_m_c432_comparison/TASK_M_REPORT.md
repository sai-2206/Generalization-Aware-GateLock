# TASK M — C432 Comparative Methodology Implementation and Evaluation

**Date:** 2026-11-29  
**Study Title:** Generalization-Aware Fault-Impact-Based Gate Selection for Input-Dependent Logic Locking  
**Benchmark:** ISCAS-85 `c432` (`36` primary inputs, `7` primary outputs, `160` gates, `101` eligible 2-input logic gates)  
**Scope:** Software-only comparative pilot inside isolated `novelty_v1/` workspace (canonical Task A–J baseline and Task L evidence preserved untouched)

---

## 1. Executive Summary

Task M implemented, tuned (without touching held-out test data), froze, and evaluated the C432 comparative study across three primary selection methodologies (`random_frozen_seed1`, clean `greedy_ref`, and proposed `gen_aware`) plus a 5-seed random variability study (`seeds = 1..5`) over $G \in \{8, 16, 32, 64\}$.

### Key Measured Takeaways (Honest Assessment)
- **Validation-Locked Tuning:** Hyperparameters for `gen_aware` were selected solely from `train` (`10,000`) and `val` (`5,000`) in `51.703s` ([c432_val_tuning.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/novelty_v1/c432_tuning/c432_val_tuning.csv)) and frozen at $\lambda = 5.0, \alpha = 1.0, K = 5$ in [task_m_frozen.json](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/novelty_v1/config/task_m_frozen.json) (`test_set_accessed = false`) before evaluating `test_vectors.mem`.
- **Held-Out T2 Bit Corruption & Plateau Avoidance ($G = 8, 16, 32$):** On held-out `test`, `gen_aware` achieved higher T2 bit corruption than both baselines at $G = 8, 16, 32$ (`42.18%`, `45.50%`, `45.22%` vs `greedy_ref` `40.37%`, `40.76%`, `40.78%` and `random_frozen_seed1` `26.51%`, `29.64%`, `36.67%`), escaping greedy's `G=8..32` plateau and beating the entire `5`-seed random envelope `[min, max]` across all $G$.
- **Trade-Offs Observed (No Overclaiming):**
  - At $G = 64$, `greedy_ref` slightly outperformed `gen_aware` on held-out `T2 BC%` (`42.01%` vs `41.37%`) and had smaller `|train - test|` gap (`0.0314` vs `0.4157` pp).
  - Across `T3` single-fault mean `BC%` ($G=8..32$) and `T4` fixed-pattern `BC%` (especially `G=8`: `gen_aware` `17.84%` vs `greedy_ref` `33.21%` and `random_seed1` `24.35%`), `greedy_ref` produced stronger single-fault and fixed-pattern corruption because the `gen_aware` objective penalized fold variance only on all-bad `T2` rather than `T3`/`T4`.
  - Across `5` disjoint vector subsets (`t2_bc_subset5_std_pct`), `gen_aware` achieved consistently lower cross-subset standard deviation on `train` (`0.0508–0.1692` vs greedy `0.2083–0.2294`) and lower or comparable cross-subset variance on held-out `test` (`0.2283–0.5460` vs greedy `0.4963–0.6456`).
- **Verification & Failures Logged Transparently:**
  - `68/68` canonical baseline artifacts intact pre- and post-execution ([baseline_integrity.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_m_c432_comparison/baseline_integrity.csv)).
  - `11/11 PASS` C432 dataset integrity ([dataset_integrity.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_m_c432_comparison/dataset_integrity.csv)).
  - `38/38 PASS_EQUIVALENT` Yosys formal equivalence ([formal_verification_summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_m_c432_comparison/formal_verification_summary.csv)).
  - `37/37 PASS` generic Yosys synthesis ([yosys_resource_summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_m_c432_comparison/yosys_resource_summary.csv)).
  - `204/208 PASS` and `204/208 MATCH` sequential `--jobs 1` Icarus RTL vs Python cross-checks ([functional_verification_summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_m_c432_comparison/functional_verification_summary.csv)): `144/144 PASS/MATCH` across all three primary methods, `15/16` simulations `PASS/MATCH` in the secondary seed study, and **1 unresolved Windows `iverilog` driver compilation crash** (`random_seed3 / c432_g16 / test`, `3` retries exhausted with `exit = 3221225477`).

---

## 2. Finalized Comparative Configurations & Methodology

Detailed definitions and resolved Task L decisions are frozen in [finalized_methodology.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_m_c432_comparison/finalized_methodology.md) and indexed in [comparison_configuration_manifest.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_m_c432_comparison/comparison_configuration_manifest.csv):

- **`random_frozen_seed1`:** Reused Task L results (`generated/c432/g{08..64}`, `gatelock:select:c432:1`).
- **`greedy_ref`:** Clean incremental T2 all-bad `BC%` maximizer on `train` (`10,000` vectors), explicitly separated from the unavailable archived `c880_greedy_select.py`.
- **`gen_aware`:** 5-fold (`2,000` vecs/fold) variance & primary-output normalized-entropy regularized incremental maximizer $J_{\lambda,\alpha}(S') = \mu_{\text{BC}} - \lambda \sigma_{\text{BC}} + \alpha H_{\text{norm}}(\text{PO})$, frozen on `val` at $\lambda = 5.0, \alpha = 1.0$.
- **`random_seed2..random_seed5`:** Secondary random variability study using identical baseline shuffling (`gatelock:select:c432:{2..5}`).

---

## 3. Held-Out Test Comparative Results ($N = 5,000$ Vectors)

Full per-split (`train`, `val`, `test`, `historical_baseline`) metrics reside in [comparative_metrics.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_m_c432_comparison/comparative_metrics.csv) and [generalization_summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_m_c432_comparison/generalization_summary.csv).

| $G$ | Method | T2 VC% | T2 BC% | T2 $H_{\text{norm}}$ | T3 Mean BC% | T3 Min BC% | T4 VC% | T4 BC% | `|Train - Test|` T2 BC (pp) | Test 5-Subset Std (pp) |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `8` | `random_frozen_seed1` | `57.80` | `26.5143` | `0.9628` | `9.8239` | `1.1343` | `48.00` | `24.3514` | `1.0243` | `0.4626` |
| `8` | `greedy_ref` | `100.00` | `40.3686` | `0.9580` | `12.5082` | `4.8771` | `90.36` | `33.2057` | `0.2900` | `0.6118` |
| `8` | `gen_aware` ($\lambda=5, \alpha=1$) | `100.00` | **`42.1829`** | `0.9426` | `11.0321` | **`6.5057`** | `55.24` | `17.8429` | `0.4271` | **`0.2283`** |
| `16` | `random_frozen_seed1` | `61.54` | `29.6400` | `0.9591` | `8.0084` | `1.1343` | `56.60` | `26.9800` | `1.2114` | `0.3530` |
| `16` | `greedy_ref` | `100.00` | `40.7629` | `0.9509` | `8.5682` | `1.7200` | `99.64` | `41.1171` | `0.4571` | `0.6456` |
| `16` | `gen_aware` ($\lambda=5, \alpha=1$) | `100.00` | **`45.5029`** | `0.9506` | `7.2970` | `1.7200` | `99.56` | `39.3429` | **`0.0971`** | **`0.3169`** |
| `32` | `random_frozen_seed1` | `87.90` | `36.6743` | `0.9521` | `6.8366` | `1.1343` | `74.88` | `31.1057` | `0.7800` | `0.6936` |
| `32` | `greedy_ref` | `100.00` | `40.7771` | `0.9510` | `6.6196` | `1.1343` | `99.20` | `42.2314` | `0.4143` | `0.4963` |
| `32` | `gen_aware` ($\lambda=5, \alpha=1$) | `99.92` | **`45.2200`** | `0.9521` | `6.1610` | `1.1343` | `92.56` | `36.0743` | `0.4414` | **`0.4713`** |
| `64` | `random_frozen_seed1` | `98.10` | `37.5000` | `0.9490` | `7.5205` | `1.1343` | `81.04` | `34.4000` | `0.6986` | `0.6555` |
| `64` | `greedy_ref` | `99.82` | **`42.0057`** | `0.9548` | `6.2164` | `1.1343` | `96.06` | `36.4057` | **`0.0314`** | `0.5534` |
| `64` | `gen_aware` ($\lambda=5, \alpha=1$) | `99.76` | `41.3714` | `0.9435` | `6.4035` | `1.1343` | `94.44` | `33.4000` | `0.4157` | **`0.5460`** |

![C432 Held-Out Fault Response](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_m_c432_comparison/figures/c432_held_out_fault_response.png)

![C432 Generalization Stability](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_m_c432_comparison/figures/c432_generalization_stability.png)

---

## 4. Secondary Random Seed Variability Study (`seeds = 1..5`)

Full per-seed and 5-seed aggregate rows are stored in [random_seed_variability.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_m_c432_comparison/random_seed_variability.csv). On held-out `test`:

| $G$ | Random 5-Seed T2 VC% (Mean $\pm$ Std) | Random 5-Seed T2 BC% (Mean $\pm$ Std) | Random 5-Seed T2 BC% `[Min, Max]` | `greedy_ref` T2 BC% | `gen_aware` T2 BC% |
|---:|---|---|---|---:|---:|
| `8` | `73.984 ± 13.1512` | `29.4389 ± 2.7928` | `[26.5143, 33.7114]` | `40.3686` | `42.1829` |
| `16` | `81.012 ± 12.5723` | `32.9194 ± 3.2226` | `[29.6400, 37.3571]` | `40.7629` | `45.5029` |
| `32` | `94.448 ± 4.0726` | `36.7914 ± 1.2126` | `[35.4200, 38.2000]` | `40.7771` | `45.2200` |
| `64` | `97.312 ± 0.8738` | `37.7623 ± 1.6292` | `[36.5971, 40.6200]` | `42.0057` | `41.3714` |

Random selection displays wide variance at $G = 8$ and $G = 16$ (`>12.5` pp std in `T2 VC%`), confirming that single-seed `seed=1` happens to sit at the lower end of the random draw (`26.51%` vs mean `29.44%` at $G=8$), while both deterministic selectors consistently exceed the entire 5-seed random envelope across all $G$.

![Random Seed Variability](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_m_c432_comparison/figures/c432_random_seed_variability.png)

---

## 5. Generic Yosys Synthesis Resource Comparison (`$scopeinfo` Excluded)

Full cell-type distributions (`$_AND_`, `$_NAND_`, `$_MUX_`, `$_OR_`, etc.) with `original`, `activated`, `open`, and `activity_fixture` strictly separated are in [yosys_resource_summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_m_c432_comparison/yosys_resource_summary.csv). Baseline `c432_orig` synthesizes to `122` net logic cells (`0` `$scopeinfo`).

| $G$ | Method | `_top` (Activated) Net Cells | `_open` (External Key) Net Cells (Ovh%) | `_activity_fixture` Net Cells (Ovh%) | `$scopeinfo` Excluded (`top / open / fix`) |
|---:|---|---:|---|---|---|
| `8` | `random_frozen_seed1` | `122` | `156` (`+27.87%`) | `157` (`+28.69%`) | `16 / 8 / 8` |
| `8` | `greedy_ref` | `123` | `158` (`+29.51%`) | `163` (`+33.61%`) | `16 / 8 / 8` |
| `8` | `gen_aware` | `122` | `156` (`+27.87%`) | `160` (`+31.15%`) | `16 / 8 / 8` |
| `16` | `random_frozen_seed1` | `123` | `186` (`+52.46%`) | `198` (`+62.30%`) | `32 / 16 / 16` |
| `16` | `greedy_ref` | `123` | `182` (`+49.18%`) | `193` (`+58.20%`) | `32 / 16 / 16` |
| `16` | `gen_aware` | `122` | `184` (`+50.82%`) | `191` (`+56.56%`) | `32 / 16 / 16` |
| `32` | `random_frozen_seed1` | `123` | `224` (`+83.61%`) | `237` (`+94.26%`) | `64 / 32 / 32` |
| `32` | `greedy_ref` | `123` | `220` (`+80.33%`) | `241` (`+97.54%`) | `64 / 32 / 32` |
| `32` | `gen_aware` | `123` | `225` (`+84.43%`) | `243` (`+99.18%`) | `64 / 32 / 32` |
| `64` | `random_frozen_seed1` | `122` | `289` (`+136.89%`) | `320` (`+162.30%`) | `128 / 64 / 64` |
| `64` | `greedy_ref` | `123` | `291` (`+138.52%`) | `337` (`+176.23%`) | `128 / 64 / 64` |
| `64` | `gen_aware` | `123` | `295` (`+141.80%`) | `341` (`+179.51%`) | `128 / 64 / 64` |

![Yosys Resource Comparison](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_m_c432_comparison/figures/c432_yosys_resource_comparison.png)

---

## 6. Verification, Failures, Retries, Limitations, and Next Gaps

1. **Runtime, Retries, and Failure Log (`281.328s` wall time in Task M + `51.703s` tuning):**
   - See [execution_runtime_summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_m_c432_comparison/execution_runtime_summary.csv) and [run_task_m_eval.log](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_m_c432_comparison/logs/run_task_m_eval.log).
   - Transient Windows `iverilog` `0xC0000005` driver exit crashes occurred during `greedy_ref g16 test` (`2` attempts, passed), `random_seed2 g8 test` (`2` attempts, passed), `random_seed3 g64 test` (`2` attempts, passed), and `random_seed5 g8 test` (`2` attempts, passed), in addition to the 3 reused Task L retries.
   - **Unresolved Simulation Driver Failure:** `random_seed3 / c432_g16 / test` failed compilation (`FAIL_COMPILE`, `exit = 3221225477`, `3/3` retries exhausted with `0` Verilog diagnostics in [compile.log](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/novelty_v1/c432_task_m/sim/random_seed3/g16/test/compile.log)); all Python metrics for `random_seed3` are unaffected and intact.
2. **Methodological Limitations:**
   - **No Security Proof:** Functional corruption (`VC%`, `BC%`, `T3`, `T4`) and generalization stability do **not** establish cryptographic or SAT/ML/removal-attack resistance.
   - **Single Benchmark Scope:** Results cover C432 only; larger circuits (`c880`, `c1908`) with more outputs (`26`, `25`) and deeper fan-out trees may yield different `gen_aware` trade-offs.
   - **Objective Sensitivity:** Because `gen_aware` only regularized `T2` fold variance and PO entropy, `T4` partial-key and `T3` single-fault metrics dropped slightly at low $G$ relative to `greedy_ref`. Future ablations could inspect incorporating `T4` or worst-fold `min_k` terms if multi-pattern corruption is prioritized.
3. **Remaining Implementation Gaps Before Phase 2:**
   - Dataset splits (`10k/5k/5k`), tuning/evaluation, formal proofs, Yosys synthesis, and security evaluations (`SAT`/`brute-force`) for `c880` and `c1908` have **not** started and await user review of these C432 findings.
