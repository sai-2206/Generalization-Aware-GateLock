# Corrected Publication Paper Tables and Figure Guide

All numeric entries below match [final_comparative_results.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_o_final_closure/final_comparative_results.csv), [final_generalization_results.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_o_final_closure/final_generalization_results.csv), [final_resource_comparison.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_o_final_closure/final_resource_comparison.csv), [random_seed_variability.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_n_full_comparison/random_seed_variability.csv), and [verification_accounting_summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_p1_publication_readiness/verification_accounting_summary.csv) verbatim.

---

## Table I — Held-Out Test Functional Performance Comparison (`N = 5,000`, `12` Configs)

*(All `108/108` primary configs pass `T1` good-key equivalence with `0` bit mismatches. Lower `5-Subset pstdev` and `|Train - Test|` gap are better; higher `T2 BC%`, `T2 VC%`, `H_norm`, `T3`, `T4` indicate stronger corruption/spread. Descriptive results only.)*

| Bench | `G` | Method | T2 BC% | T2 VC% | `H_norm` | 5-Sub `pstdev` (pp) | `|Tr-Te|` Gap (pp) | T3 Mean BC% | T4 BC% |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|
| C432 | 8 | `random_frozen_seed1` | 26.5143 | 57.8000 | 0.9628 | 0.4626 | 1.0243 | 9.8239 | 24.3514 |
| C432 | 8 | `greedy_ref` | 40.3686 | 100.0000 | 0.9580 | 0.6118 | **0.2900** | **12.5082** | **33.2057** |
| C432 | 8 | `gen_aware` | **42.1829** | 100.0000 | 0.9426 | **0.2283** | 0.4271 | 11.0321 | 17.8429 |
| C432 | 16 | `random_frozen_seed1` | 29.6400 | 61.5400 | 0.9591 | 0.3530 | 1.2114 | 8.0084 | 26.9800 |
| C432 | 16 | `greedy_ref` | 40.7629 | 100.0000 | 0.9509 | 0.6456 | 0.4571 | **8.5682** | **41.1171** |
| C432 | 16 | `gen_aware` | **45.5029** | 100.0000 | 0.9506 | **0.3169** | **0.0971** | 7.2970 | 39.3429 |
| C432 | 32 | `random_frozen_seed1` | 36.6743 | 87.9000 | 0.9521 | 0.6936 | 0.7800 | 6.8366 | 31.1057 |
| C432 | 32 | `greedy_ref` | 40.7771 | **100.0000** | 0.9510 | 0.4963 | **0.4143** | **6.6196** | **42.2314** |
| C432 | 32 | `gen_aware` | **45.2200** | 99.9200 | 0.9521 | **0.4713** | 0.4414 | 6.1610 | 36.0743 |
| C432 | 64 | `random_frozen_seed1` | 37.5000 | 98.1000 | 0.9490 | 0.6555 | 0.6986 | 7.5205 | 34.4000 |
| C432 | 64 | `greedy_ref` | **42.0057** | **99.8200** | 0.9548 | 0.5534 | **0.0314** | 6.2164 | **36.4057** |
| C432 | 64 | `gen_aware` | 41.3714 | 99.7600 | 0.9435 | **0.5460** | 0.4157 | **6.4035** | 33.4000 |
| C880 | 8 | `random_frozen_seed1` | 12.0262 | 100.0000 | 0.5671 | **0.0765** | **0.0073** | 1.9268 | 9.0585 |
| C880 | 8 | `greedy_ref` | 33.4431 | 100.0000 | 0.7599 | 0.0889 | 0.0877 | 4.1804 | 12.8338 |
| C880 | 8 | `gen_aware` | 33.4431 | 100.0000 | 0.7599 | 0.0889 | 0.0877 | 4.1804 | 12.8338 |
| C880 | 16 | `random_frozen_seed1` | 8.9077 | 90.3800 | 0.6812 | **0.1181** | **0.0196** | 1.8566 | 8.2400 |
| C880 | 16 | `greedy_ref` | **48.0662** | 100.0000 | 0.8439 | **0.1431** | 0.1119 | **3.9059** | 25.8854 |
| C880 | 16 | `gen_aware` | 47.9115 | 100.0000 | 0.8477 | 0.1520 | **0.1088** | 3.6498 | **26.4300** |
| C880 | 32 | `random_frozen_seed1` | 15.3223 | 98.5600 | 0.7076 | **0.2286** | 0.0727 | 2.0318 | 12.2292 |
| C880 | 32 | `greedy_ref` | **53.7669** | 100.0000 | 0.8715 | **0.2306** | **0.0712** | **2.6329** | **24.5915** |
| C880 | 32 | `gen_aware` | 53.6992 | 100.0000 | 0.8713 | 0.2871 | 0.1192 | 2.6100 | 24.0000 |
| C880 | 64 | `random_frozen_seed1` | 28.5954 | 100.0000 | 0.8069 | 0.3220 | 0.2335 | 2.3166 | 20.0200 |
| C880 | 64 | `greedy_ref` | 54.5492 | 100.0000 | 0.8745 | **0.1571** | 0.2265 | 1.7916 | 27.0654 |
| C880 | 64 | `gen_aware` | **54.9954** | 100.0000 | 0.8744 | 0.1640 | **0.0808** | **1.9218** | **28.3969** |
| C1908 | 8 | `random_frozen_seed1` | 20.8984 | 100.0000 | 0.6158 | 0.2601 | **0.0456** | 3.6954 | 12.8936 |
| C1908 | 8 | `greedy_ref` | **36.1352** | 100.0000 | 0.7253 | **0.1430** | **0.0552** | **4.5477** | 17.6520 |
| C1908 | 8 | `gen_aware` | 36.1064 | 100.0000 | 0.7246 | 0.1494 | 0.0640 | 4.5469 | **18.7480** |
| C1908 | 16 | `random_frozen_seed1` | 23.0920 | 100.0000 | 0.6843 | 0.2517 | 0.0660 | 2.8789 | 16.1504 |
| C1908 | 16 | `greedy_ref` | 68.0248 | 100.0000 | 0.9010 | **0.1392** | 0.0688 | **4.2730** | 32.6128 |
| C1908 | 16 | `gen_aware` | **68.0272** | 100.0000 | 0.9011 | 0.1491 | **0.0548** | 4.2727 | **36.2016** |
| C1908 | 32 | `random_frozen_seed1` | 30.9496 | 100.0000 | 0.7588 | **0.1129** | 0.1676 | 3.0515 | 22.3672 |
| C1908 | 32 | `greedy_ref` | **95.7144** | 100.0000 | 0.9984 | 0.1222 | 0.0828 | **3.0279** | 50.2352 |
| C1908 | 32 | `gen_aware` | 95.6800 | 100.0000 | 0.9984 | **0.1198** | **0.0692** | 3.0252 | **51.5608** |
| C1908 | 64 | `random_frozen_seed1` | 38.2768 | 100.0000 | 0.8538 | 0.2308 | 0.1116 | 2.7332 | 22.5176 |
| C1908 | 64 | `greedy_ref` | 95.5544 | 100.0000 | 0.9984 | 0.1893 | **0.0020** | **1.6309** | 45.1168 |
| C1908 | 64 | `gen_aware` | **95.5904** | 100.0000 | 0.9984 | **0.1004** | 0.0916 | 1.6041 | **52.8216** |

*(Bold indicates better value between deterministic `greedy_ref` and `gen_aware`; differences `< 0.5` pp on C880 `G=16,32` and C1908 `G=8..64` are practically comparable.)*

---

## Table II — Pairwise Win/Tie/Loss (`gen_aware` vs. `greedy_ref`, `12` Test Pairs) & Random-Seed Variability (`S = 5`)

| Metric (Held-Out `test`, `N=5,000`) | `gen_aware` Better | Equal (`c880 G=8`) | `greedy_ref` Better |
|---|---:|---:|---:|
| T2 Bit Corruption (`BC%`, higher better) | **6** | 1 | 5 |
| Held-Out 5-Subset `pstdev` (pp, lower better) | **6** | 1 | 5 |
| `|Train - Test|` T2 BC Gap (pp, lower better) | **5** | 1 | 6 |
| T3 Single-Fault Mean BC% (higher better) | **2** | 1 | 9 |
| T4 Single Seeded Pattern BC% (higher better) | **6** | 1 | 5 |

*(5-seed random descriptive statistics [`mean +/- sample stdev`, `min..max`]: C432 `29.4389+/-2.7928` (`G=8`), `32.9194+/-3.2226` (`G=16`, seed 3 RTL failed -> Python metric used), `36.7914+/-1.2126` (`G=32`), `37.7623+/-1.6292` (`G=64`); C880 `13.6079+/-1.2686` (`G=8`), `13.0282+/-2.5153` (`G=16`), `17.3866+/-2.1979` (`G=32`), `25.7694+/-5.7523` (`G=64`); C1908 `16.6874+/-4.9098` (`G=8`), `18.8734+/-3.8553` (`G=16`), `24.9966+/-5.3025` (`G=32`), `31.9154+/-4.1438` (`G=64`).)*

---

## Table III — Generic Yosys Logic-Cell Count & Overhead (`$scopeinfo` Excluded, `111/111`)

*(Generic Yosys `stdcells` cell counts only; **not** equivalent to physical FPGA LUT, delay, or power PPA. Baseline `_orig` logic cells: C432=`122`, C880=`257`, C1908=`205`.)*

| Bench | `G` | `_open` Rand1 Cells (Ovh%) | `_open` Greedy Cells (Ovh%) | `_open` Gen-Aware Cells (Ovh%) | `_activity_fixture` Rand1 (Ovh%) | `_activity_fixture` Greedy (Ovh%) | `_activity_fixture` Gen-Aware (Ovh%) |
|---|---:|---:|---:|---:|---:|---:|---:|
| C432 | 8 | 156 (+27.87%) | 158 (+29.51%) | 156 (+27.87%) | 157 (+28.69%) | 163 (+33.61%) | 160 (+31.15%) |
| C432 | 16 | 186 (+52.46%) | 182 (+49.18%) | 184 (+50.82%) | 198 (+62.30%) | 193 (+58.20%) | 191 (+56.56%) |
| C432 | 32 | 224 (+83.61%) | 220 (+80.33%) | 225 (+84.43%) | 237 (+94.26%) | 241 (+97.54%) | 243 (+99.18%) |
| C432 | 64 | 289 (+136.89%) | 291 (+138.52%) | 295 (+141.80%) | 320 (+162.30%) | 337 (+176.23%) | 341 (+179.51%) |
| C880 | 8 | 272 (+5.84%) | 270 (+5.06%) | 270 (+5.06%) | 289 (+12.45%) | 279 (+8.56%) | 279 (+8.56%) |
| C880 | 16 | 296 (+15.18%) | 287 (+11.67%) | 287 (+11.67%) | 320 (+24.51%) | 311 (+21.01%) | 309 (+20.23%) |
| C880 | 32 | 333 (+29.57%) | 327 (+27.24%) | 332 (+29.18%) | 379 (+47.47%) | 370 (+43.97%) | 368 (+43.19%) |
| C880 | 64 | 405 (+57.59%) | 414 (+61.09%) | 419 (+63.04%) | 493 (+91.83%) | 477 (+85.60%) | 469 (+82.49%) |
| C1908 | 8 | 220 (+7.32%) | 222 (+8.29%) | 224 (+9.27%) | 248 (+20.98%) | 248 (+20.98%) | 248 (+20.98%) |
| C1908 | 16 | 250 (+21.95%) | 237 (+15.61%) | 242 (+18.05%) | 297 (+44.88%) | 281 (+37.07%) | 276 (+34.63%) |
| C1908 | 32 | 300 (+46.34%) | 271 (+32.20%) | 271 (+32.20%) | 388 (+89.27%) | 374 (+82.44%) | 356 (+73.66%) |
| C1908 | 64 | 375 (+82.93%) | 358 (+74.63%) | 347 (+69.27%) | 533 (+160.00%) | 516 (+151.71%) | 527 (+157.07%) |

---

## Corrected Publication Figures (`300 dpi` PNG, Vector PDF, Vector SVG in `results/task_p1_publication_readiness/figures/`)

1. **[fig01_t2_bit_corruption.png](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_p1_publication_readiness/figures/fig01_t2_bit_corruption.png)** — *Held-out test (`N=5,000`) T2 bit corruption (`BC%`) comparison across C432, C880, and C1908 on a common `0–105%` scale. Shaded band shows observed `5`-seed random `[min, max]` range (descriptive only, not a confidence interval).*
2. **[fig02_t2_vector_corruption.png](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_p1_publication_readiness/figures/fig02_t2_vector_corruption.png)** — *Held-out test (`N=5,000`) T2 vector corruption (`VC%`) on a uniform zero-origin `0–108%` scale with external legend.*
3. **[fig03_held_out_subset_variability.png](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_p1_publication_readiness/figures/fig03_held_out_subset_variability.png)** — *Descriptive held-out variability (`5`-subset population standard deviation `pstdev`, pp; lower is better) on a common `0–0.8 pp` scale.*
4. **[fig04_generalization_gap.png](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_p1_publication_readiness/figures/fig04_generalization_gap.png)** — *Absolute train-to-test generalization gap (`|Train - Test|` on T2 `BC%`, pp; lower is better) on a shared `0–1.4 pp` scale.*
5. **[fig05_t3_t4_comparison.png](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_p1_publication_readiness/figures/fig05_t3_t4_comparison.png)** — *Held-out T3 single-fault mean `BC%` (top row, `0–14.5%`) vs. T4 single seeded fixed wrong-key pattern `BC%` (bottom row, `0–60%`; distinct from Task E 4-pattern average).*
6. **[fig06_random_seed_variability.png](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_p1_publication_readiness/figures/fig06_random_seed_variability.png)** — *Descriptive random-seed variability across seeds `1–5` (`mean +/- sample stdev`, not a confidence interval) vs. deterministic selectors; annotates the failed `c432/random_seed3/g16/test` RTL simulation using verified Python fallback.*
7. **[fig07_yosys_logic_cells.png](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_p1_publication_readiness/figures/fig07_yosys_logic_cells.png)** — *Generic Yosys net logic-cell counts (`$scopeinfo` excluded, `0–590` shared y-scale) separating `_open` (top) and `_activity_fixture` (bottom), with clean whitespace callouts for `_orig` (`122`, `257`, `205`) and `_top` ranges.*
8. **[fig08_yosys_resource_overhead.png](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_p1_publication_readiness/figures/fig08_yosys_resource_overhead.png)** — *Generic Yosys logic-cell overhead (%) relative to unlocked `_orig` across `_open` and `_activity_fixture` (`0–200%` shared y-scale).*
