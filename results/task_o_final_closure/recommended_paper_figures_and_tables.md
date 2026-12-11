# Recommended Tables and Figures for the IEEE Research Paper

All artifacts below reside under [results/task_o_final_closure/](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_o_final_closure/) and are backed directly by audited CSVs. Every figure is available in `300 dpi` PNG, vector PDF, and vector SVG.

---

## 1. Recommended Paper Tables

| Paper Table | Title / Content | Source File(s) | Target Paper Section |
|---|---|---|---|
| **Table I** | Benchmark Specifications (`c432`, `c880`, `c1908` PIs, POs, total gates, eligible gate counts, `10k/5k/5k` split provenance & disjointness verification) | [dataset_integrity.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_n_full_comparison/dataset_integrity.csv), [manifests/benchmarks.json](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/manifests/benchmarks.json) | Experimental Setup |
| **Table II** | Methodological Comparison: Base Random (`seed=1`) vs. Greedy Reference (`T2 BC`) vs. Generalization-Aware ($\lambda=5.0, \alpha=1.0, K=5$) | [baseline_vs_novelty_summary.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_o_final_closure/baseline_vs_novelty_summary.md) | Proposed Methodology |
| **Table III** | Held-Out Test Fault-Response Results Across All 36 Primary Configurations (`T1`, `T2 VC/BC`, `H_norm`, `T3 Mean/Min BC`, `T4 BC`, plus explicit `pp` and relative `%` deltas) | [final_comparative_results.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_o_final_closure/final_comparative_results.csv) | Comparative Results |
| **Table IV** | Generalization Gaps (`train-test`, `val-test`) and Held-Out 5-Subset Standard Deviations Across `G = 8..64` | [final_generalization_results.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_o_final_closure/final_generalization_results.csv) | Generalization Analysis |
| **Table V** | Secondary Random-Seed Variability (`seeds 1..5` mean $\pm$ std and `[min, max]`) vs. Deterministic Selectors | [random_seed_variability.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_n_full_comparison/random_seed_variability.csv) | Robustness Analysis |
| **Table VI** | Generic Yosys Synthesis Logic-Cell Counts and Overheads (`_orig`, `_top`, `_open`, `_activity_fixture` separated; `$scopeinfo` excluded) | [final_resource_comparison.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_o_final_closure/final_resource_comparison.csv) | Hardware Resource Overhead |
| **Table VII** | End-to-End Verification Summary (`33/33` dataset, `620/624` RTL-Py match preserving `c432/seed3/g16`, `114/114` formal, `111/111` synth, `68/68` freeze) | [final_verification_summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_o_final_closure/final_verification_summary.csv) | Verification & Reproducibility |

---

## 2. Recommended Publication Figures (All Generated in PNG, PDF, SVG)

| Paper Fig | Caption / Role | File Stem (under `results/task_o_final_closure/figures/`) |
|---|---|---|
| **Fig. 1** | Held-out test `T2` bit corruption (`BC%`) comparison across `c432`, `c880`, and `c1908` with 5-seed random envelope | `fig01_t2_bit_corruption.{png,pdf,svg}` |
| **Fig. 2** | Held-out test `T2` vector corruption (`VC%`) comparison across `c432`, `c880`, and `c1908` | `fig02_t2_vector_corruption.{png,pdf,svg}` |
| **Fig. 3** | Held-out 5-subset variability (`std dev` across `5 × 1,000`-vector disjoint test subsets) | `fig03_held_out_subset_variability.{png,pdf,svg}` |
| **Fig. 4** | Train-to-held-out-test absolute generalization gap (`|Train - Test|` in percentage points) | `fig04_generalization_gap.{png,pdf,svg}` |
| **Fig. 5** | Single-fault (`T3 mean BC%`) and fixed random wrong-key (`T4 BC%`) comparative trade-offs | `fig05_t3_t4_comparison.{png,pdf,svg}` |
| **Fig. 6** | Random-seed (`1..5`) mean $\pm$ std & scatter vs. deterministic `greedy_ref` and `gen_aware` selectors | `fig06_random_seed_variability.{png,pdf,svg}` |
| **Fig. 7** | Generic Yosys net logic-cell counts (`_orig` baseline, `_open`, and `_activity_fixture`, excluding `$scopeinfo`) | `fig07_yosys_logic_cells.{png,pdf,svg}` |
| **Fig. 8** | Generic Yosys relative logic-cell overhead (`%` vs. `_orig`) across all three benchmarks | `fig08_yosys_resource_overhead.{png,pdf,svg}` |
