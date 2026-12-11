# TASK N — Full Benchmark Comparative Evaluation (C432, C880, C1908)

**Date:** 2026-11-29  
**Study Title:** Generalization-Aware Fault-Impact-Based Gate Selection for Input-Dependent Logic Locking  
**Workspace:** `novelty_v1/` (software-only evaluation; canonical 68-artifact baseline and Task L/M evidence preserved untouched)

---

## 1. Executive Summary

Task N extended the frozen Task M C432 comparative methodology (`random_frozen_seed1`, clean `greedy_ref`, and `gen_aware` with frozen $\lambda=5.0, \alpha=1.0, K=5$, plus secondary random seeds `2..5`) across **C880** (`60` PI, `26` PO, `255` eligible) and **C1908** (`33` PI, `25` PO, `378` eligible), consolidating **all `36` primary configurations** (`3` benchmarks $\times$ `3` methods $\times$ $G \in \{8, 16, 32, 64\}$).

### Verification & Integrity Summary

| Verification Suite | Scope | Outcome | Evidence |
|---|---|---|---|
| **Baseline Artifact Integrity** | `68` Task J canonical files | `68/68 MATCH` (pre & post) | [baseline_integrity.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_n_full_comparison/baseline_integrity.csv) |
| **Dataset Generation & Disjointness** | `10k/5k/5k` splits vs `20k` historical $\times 3$ | `33/33 PASS` (`0` overlap) | [dataset_integrity.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_n_full_comparison/dataset_integrity.csv) |
| **Primary Configuration Matrix** | `36` primary configs (`c432, c880, c1908`) | `36/36 VERIFIED_COMPLETE` | [full_comparison_manifest.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_n_full_comparison/full_comparison_manifest.csv) |
| **Sequential Icarus RTL Sim (`--jobs 1`)** | `432` primary + `192` secondary `test` rows | `620/624 PASS & MATCH` (`4` fail on preserved Task M `c432/seed3/g16/test`) | [functional_verification_summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_n_full_comparison/functional_verification_summary.csv) |
| **Yosys Formal Equivalence (`sat -verify`)** | `orig` ref/gen + `36` $\times$ `3` miter checks | `114/114 PASS_EQUIVALENT` | [formal_verification_summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_n_full_comparison/formal_verification_summary.csv) |
| **Generic Yosys Synthesis (`$scopeinfo` excl.)** | `3` `_orig` + `36` $\times$ (`_top`, `_open`, `_fix`) | `111/111 PASS` | [yosys_resource_summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_n_full_comparison/yosys_resource_summary.csv) |

---

## 2. Consolidated Held-Out Test Comparison Across All 36 Primary Configurations ($N = 5,000$)

Full per-split (`train`, `val`, `test`, `historical_baseline`) metrics and 5-subset dispersion reside in [comparative_metrics.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_n_full_comparison/comparative_metrics.csv) and [generalization_summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_n_full_comparison/generalization_summary.csv).

| Bench | $G$ | Method | T2 VC% | T2 BC% | T2 $H_{\text{norm}}$ | T3 Mean BC% | T4 BC% | `|Train - Test|` T2 BC (pp) | Test 5-Sub Std (pp) |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| `c432` | `8` | `random_frozen_seed1` | `57.80` | `26.5143` | `0.9628` | `9.8239` | `24.3514` | `1.0243` | `0.4626` |
| `c432` | `8` | `greedy_ref` | `100.00` | `40.3686` | `0.9580` | `12.5082` | `33.2057` | `0.2900` | `0.6118` |
| `c432` | `8` | `gen_aware` | `100.00` | **`42.1829`** | `0.9426` | `11.0321` | `17.8429` | `0.4271` | **`0.2283`** |
| `c432` | `16` | `random_frozen_seed1` | `61.54` | `29.6400` | `0.9591` | `8.0084` | `26.9800` | `1.2114` | `0.3530` |
| `c432` | `16` | `greedy_ref` | `100.00` | `40.7629` | `0.9509` | `8.5682` | `41.1171` | `0.4571` | `0.6456` |
| `c432` | `16` | `gen_aware` | `100.00` | **`45.5029`** | `0.9506` | `7.2970` | `39.3429` | **`0.0971`** | **`0.3169`** |
| `c432` | `32` | `random_frozen_seed1` | `87.90` | `36.6743` | `0.9521` | `6.8366` | `31.1057` | `0.7800` | `0.6936` |
| `c432` | `32` | `greedy_ref` | `100.00` | `40.7771` | `0.9510` | `6.6196` | `42.2314` | `0.4143` | `0.4963` |
| `c432` | `32` | `gen_aware` | `99.92` | **`45.2200`** | `0.9521` | `6.1610` | `36.0743` | `0.4414` | **`0.4713`** |
| `c432` | `64` | `random_frozen_seed1` | `98.10` | `37.5000` | `0.9490` | `7.5205` | `34.4000` | `0.6986` | `0.6555` |
| `c432` | `64` | `greedy_ref` | `99.82` | **`42.0057`** | `0.9548` | `6.2164` | `36.4057` | **`0.0314`** | `0.5534` |
| `c432` | `64` | `gen_aware` | `99.76` | `41.3714` | `0.9435` | `6.4035` | `33.4000` | `0.4157` | **`0.5460`** |
| `c880` | `8` | `random_frozen_seed1` | `100.00` | `12.0262` | `0.5671` | `1.9268` | `9.0585` | `0.0073` | `0.0765` |
| `c880` | `8` | `greedy_ref` | `100.00` | `33.4431` | `0.7599` | `4.1804` | `12.8338` | `0.0877` | `0.0889` |
| `c880` | `8` | `gen_aware` | `100.00` | `33.4431` | `0.7599` | `4.1804` | `12.8338` | `0.0877` | `0.0889` |
| `c880` | `16` | `random_frozen_seed1` | `90.38` | `8.9077` | `0.6812` | `1.8566` | `8.2400` | `0.0196` | `0.1181` |
| `c880` | `16` | `greedy_ref` | `100.00` | **`48.0662`** | `0.8439` | `3.9059` | `25.8854` | `0.1119` | `0.1431` |
| `c880` | `16` | `gen_aware` | `100.00` | `47.9115` | `0.8477` | `3.6498` | **`26.4300`** | `0.1088` | `0.1520` |
| `c880` | `32` | `random_frozen_seed1` | `98.56` | `15.3223` | `0.7076` | `2.0318` | `12.2292` | `0.0727` | `0.2286` |
| `c880` | `32` | `greedy_ref` | `100.00` | **`53.7669`** | `0.8715` | `2.6329` | `24.5915` | **`0.0712`** | **`0.2306`** |
| `c880` | `32` | `gen_aware` | `100.00` | `53.6992` | `0.8713` | `2.6100` | `24.0000` | `0.1192` | `0.2871` |
| `c880` | `64` | `random_frozen_seed1` | `100.00` | `28.5954` | `0.8069` | `2.3166` | `20.0200` | `0.2335` | `0.3220` |
| `c880` | `64` | `greedy_ref` | `100.00` | `54.5492` | `0.8745` | `1.7916` | `27.0654` | `0.2265` | `0.1571` |
| `c880` | `64` | `gen_aware` | `100.00` | **`54.9954`** | `0.8744` | `1.9218` | **`28.3969`** | **`0.0808`** | `0.1640` |
| `c1908` | `8` | `random_frozen_seed1` | `100.00` | `20.8984` | `0.6158` | `3.6954` | `12.8936` | `0.0456` | `0.2601` |
| `c1908` | `8` | `greedy_ref` | `100.00` | **`36.1352`** | `0.7253` | `4.5477` | `17.6520` | **`0.0552`** | **`0.1430`** |
| `c1908` | `8` | `gen_aware` | `100.00` | `36.1064` | `0.7246` | `4.5469` | **`18.7480`** | `0.0640` | `0.1494` |
| `c1908` | `16` | `random_frozen_seed1` | `100.00` | `23.0920` | `0.6843` | `2.8789` | `16.1504` | `0.0660` | `0.2517` |
| `c1908` | `16` | `greedy_ref` | `100.00` | `68.0248` | `0.9010` | `4.2730` | `32.6128` | `0.0688` | **`0.1392`** |
| `c1908` | `16` | `gen_aware` | `100.00` | **`68.0272`** | `0.9011` | `4.2727` | **`36.2016`** | **`0.0548`** | `0.1491` |
| `c1908` | `32` | `random_frozen_seed1` | `100.00` | `30.9496` | `0.7588` | `3.0515` | `22.3672` | `0.1676` | `0.1129` |
| `c1908` | `32` | `greedy_ref` | `100.00` | **`95.7144`** | `0.9984` | `3.0279` | `50.2352` | `0.0828` | `0.1222` |
| `c1908` | `32` | `gen_aware` | `100.00` | `95.6800` | `0.9984` | `3.0252` | **`51.5608`** | **`0.0692`** | **`0.1198`** |
| `c1908` | `64` | `random_frozen_seed1` | `100.00` | `38.2768` | `0.8538` | `2.7332` | `22.5176` | `0.1116` | `0.2308` |
| `c1908` | `64` | `greedy_ref` | `100.00` | `95.5544` | `0.9984` | `1.6309` | `45.1168` | **`0.0020`** | `0.1893` |
| `c1908` | `64` | `gen_aware` | `100.00` | **`95.5904`** | `0.9984` | `1.6041` | **`52.8216`** | `0.0916` | **`0.1004`** |

![All Benchmarks T2 Fault Response](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_n_full_comparison/figures/all_benchmarks_t2_fault_response.png)

![All Benchmarks T3 and T4 Trade-Offs](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_n_full_comparison/figures/all_benchmarks_t3_t4_tradeoffs.png)

![All Benchmarks Generalization Stability](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_n_full_comparison/figures/all_benchmarks_generalization_stability.png)

---

## 3. Secondary Random Seed Variability (`seeds = 1..5`) Summary

Full 5-seed per-split data is in [random_seed_variability.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_n_full_comparison/random_seed_variability.csv). On held-out `test`:
- **`c432` T2 BC%:** `29.4389 ± 2.7928%` (`G=8`), `32.9194 ± 3.2226%` (`G=16`), `36.7914 ± 1.2126%` (`G=32`), `37.7623 ± 1.6292%` (`G=64`).
- **`c880` T2 BC%:** `13.6079 ± 1.2686%` (`G=8`, `[12.03, 15.45]`), `13.0282 ± 2.5153%` (`G=16`, `[8.91, 15.47]`), `17.3866 ± 2.1979%` (`G=32`, `[15.32, 20.59]`), `25.7694 ± 5.7523%` (`G=64`, `[19.57, 32.53]`). Note `c880` `seed=1` dropped from `12.03%` (`G=8`) to `8.91%` (`G=16`) due to redundant gate interference — an effect avoided by all fault-impact selectors (`33.44% -> 48.07%`).
- **`c1908` T2 BC%:** `16.6874 ± 4.9098%` (`G=8`), `18.8734 ± 3.8553%` (`G=16`), `24.9966 ± 5.3025%` (`G=32`), `31.9154 ± 4.1438%` (`G=64`).
- **Python vs RTL Verification Status for Secondary Seeds:** `c880` (`64/64 PASS/MATCH`), `c1908` (`64/64 PASS/MATCH`), `c432` (`60/64 PASS/MATCH`; `4` rows of `c432 random_seed3 g16 test` remain Python-only due to Task M `FAIL_COMPILE`).

---

## 4. Generic Yosys Synthesis Summary (`$scopeinfo` Excluded)

Full cell-type distributions (`111/111 PASS`) reside in [yosys_resource_summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_n_full_comparison/yosys_resource_summary.csv). Baseline `_orig` net cell counts: `c432 = 122`, `c880 = 257`, `c1908 = 205`.

| Bench | `orig` Net Cells | `_top` Activated Range (Delta) | `_open` Range ($G=8 \to 64$) | `_activity_fixture` Range ($G=8 \to 64$) |
|---|---:|---|---|---|
| `c432` | `122` | `122–123` (`0` to `+0.82%`) | `156–295` (`+27.87%` to `+141.80%`) | `157–341` (`+28.69%` to `+179.51%`) |
| `c880` | `257` | `254–257` (`-1.17%` to `0.00%`) | `270–419` (`+5.06%` to `+63.04%`) | `279–493` (`+8.56%` to `+91.83%`) |
| `c1908` | `205` | `202–207` (`-1.46%` to `+0.98%`) | `220–375` (`+7.32%` to `+82.93%`) | `248–533` (`+20.98%` to `+160.00%`) |

![All Benchmarks Yosys Overhead](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_n_full_comparison/figures/all_benchmarks_yosys_overhead.png)

---

## 5. Cross-Benchmark Synthesis: Consistent vs Benchmark-Dependent Observations

### Consistent Across All Three Benchmarks (`c432`, `c880`, `c1908`)
1. **Substantial Outperformance of Fault-Impact Selection Over Random Selection:** Across all `36` configurations, both `greedy_ref` and `gen_aware` decisively exceed `random_frozen_seed1` and the entire 5-seed random `[min, max]` range on held-out `T2 BC%`, reaching `45.50%` on `c432`, `55.00%` on `c880` (`vs 28.60%` seed-1), and `95.71%` on `c1908` (`vs 38.28%` seed-1 at `G=64`).
2. **Improved Output-Cone Dispersion:** Both deterministic selectors improve `T2 H_norm` across `c880` (`0.760–0.875` vs `0.567–0.807`) and `c1908` (`0.725–0.998` vs `0.616–0.854`), reaching near-perfect uniform output corruption (`0.9984` across `25` POs) on `c1908` at $G \ge 32$.
3. **Formal Soundness & Constant-Key Folding:** `114/114` formal equivalence proofs pass, and `_top` activated netlists fold to `-1.46%` to `+0.98%` of `_orig`, confirming `_open` and `_activity_fixture` separation is essential for hardware cost comparison.
4. **Windows Sequential Icarus Stability Profile:** Sequential `--jobs 1` + bounded 3-attempt retry handles transient `0xC0000005` driver exit crashes with `100%` reliability across `c880` (`208/208`) and `c1908` (`208/208`), leaving only `c432/seed3/g16/test` failed in Task M (`620/624` overall).

### Benchmark-Dependent Observations (Do Not Over-Generalize)
1. **`gen_aware` ($\lambda = 5.0, \alpha = 1.0$) vs `greedy_ref` Divergence Shrinks on Wider Circuits:**
   - On small 7-output `c432`, `gen_aware` escaped a greedy local plateau to gain `+1.81` to `+4.74` pp `T2 BC%` at $G=8..32$ and reduced test subset std across all `G`.
   - On 26-output `c880` and 25-output `c1908`, natural multi-output averaging keeps 5-fold $\sigma_{\text{BC}}$ and `|train - test|` gaps much smaller (`<= 0.23` pp), so fixed $\lambda = 5.0$ causes `gen_aware` and `greedy_ref` to achieve nearly identical `T2 BC%` (`within ±0.45` pp on `c880` and `±0.04` pp on `c1908`).
2. **`T4` Fixed-Pattern Corruption Trade-Off Reverses Between `c432` and `c1908`:**
   - On `c432`, `greedy_ref` beat `gen_aware` on `T4 BC%` across all $G$ (`33.21% vs 17.84%` at `G=8`).
   - On `c1908`, `gen_aware` consistently beat `greedy_ref` on `T4 BC%` across all $G$ (`52.82% vs 45.12%` at `G=64`, `+7.70` pp).
3. **Relative Area Overhead Scales Inversely With Circuit Size:** At `G=64`, `_open` logic overhead is `+136.89%–141.80%` on `c432` (`122` base cells), drops to `+57.59%–63.04%` on `c880` (`257` base cells), and `+69.27%–82.93%` on `c1908` (`205` base cells), where deterministic selectors (`+69.27%`, `+74.63%`) cost less `_open` area than `random_frozen_seed1` (`+82.93%`).

---

## 6. Runtime Summary & Next Steps

- Prep + dataset generation + `c880`/`c1908` selection: `137.735s` ([run_task_n_prep.log](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_n_full_comparison/logs/run_task_n_prep.log)).
- `c880` evaluation + formal + RTL + Yosys: `543.86s` ([run_c880.log](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_n_full_comparison/logs/run_c880.log)).
- `c1908` evaluation + formal + RTL + Yosys: `716.907s` ([run_c1908.log](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_n_full_comparison/logs/run_c1908.log)).
- Full audit details and unresolved driver failure log: [outstanding_issues.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_n_full_comparison/outstanding_issues.md), [methodology_consistency_check.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_n_full_comparison/methodology_consistency_check.md), and [TASK_N_REVIEW_BUNDLE.txt](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_n_full_comparison/TASK_N_REVIEW_BUNDLE.txt).

*Stopping here as requested prior to security analysis or final manuscript preparation.*
