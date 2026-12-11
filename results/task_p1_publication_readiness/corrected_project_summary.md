# Corrected End-to-End Project Summary (Tasks A–P1)

**Project Title:** Generalization-Aware Fault-Impact-Based Gate Selection for Input-Dependent Logic Locking  
**Scope:** Strictly software-only academic evaluation (`Python 3.12.10`, `Yosys 0.71+140`, `Icarus Verilog / VVP 14.0 development`). No Vivado/FPGA synthesis, placement, routing, or hardware timing runs were executed beyond the frozen pre-migration Task G/H historical archives.

---

## 1. Frozen GateLock Base-Paper Reproduction (Tasks A–J)

- **Baseline Integrity:** All `68/68` canonical Task J reference artifacts remain bit-for-bit intact (`[pre_task_p1] verified=68 matched=68 mismatched=0`).
- **Historical Functional & Formal Baseline:** C432, C880, and C1908 baseline designs (`G=8, 16, 32, 64` using `random_frozen_seed1`) pass formal equivalence under activated keys and historical Icarus functional simulation. *(Note: historical Task E `sim_t4_bit_corruption_mean_pct` reported in Task J averages 4 fixed SystemVerilog key patterns, whereas novelty evaluation below uses one seeded fixed random key pattern.)*
- **Historical Vivado vs. Documented Limits:** Archived pre-migration XC7A35T Vivado LUT baselines are `56` (C432), `62` (C880), and `79` (C1908) LUTs. Historical `sat-01` SAT results (`dips = dip_trace + 1`) hold only under tested fixed-key model assumptions; `bf-01` brute-force runs cover small/medium keys (32/64/128-bit runs and 9 literature attacks remain `MISSING_EVIDENCE`); historical `TASK_H_REPORT.md` has a documented 24/27 table mismatch caveat and `TASK_E_REPORT.md` had a C432 PI typographical error (`27` vs `36` real PIs).

---

## 2. Disjoint Experimental Evaluation Infrastructure (Tasks K–N)

- **Benchmarks & Candidate Pools:**
  - **C432:** `36` PIs, `7` POs (`G=8, 16, 32, 64`)
  - **C880:** `60` PIs, `26` POs (`G=8, 16, 32, 64`)
  - **C1908:** `33` PIs, `25` POs (`G=8, 16, 32, 64`)
- **Dataset Hygiene (`33/33` Verified Checks):** `20,000` unique vectors per benchmark split disjointly into `10,000` train, `5,000` validation (`val`), and `5,000` held-out `test` vectors (`0` intra-split overlap, `0` cross-split overlap, `0` overlap with historical `vectors.mem`).
- **Compared Selectors (`144` unique comparative CSV rows):**
  1. `random_frozen_seed1`: Frozen seed-1 random baseline (`+ random_seed2..5` secondary sensitivity suite).
  2. `greedy_ref`: Newly implemented deterministic training-split greedy T2 BC% maximizer (`!=` unavailable historical greedy code).
  3. `gen_aware`: Proposed deterministic 5-fold population-std-penalized and base-$e$ normalized-PO-entropy-regularized selector with hyperparameters $(\lambda=5.0, \alpha=1.0)$ tuned once on C432 `val` (`G=8..64` sum) in Task M and transferred unchanged to C880 and C1908.

---

## 3. Reconciled Verification & Accounting Summary

| Verification Domain | Planned | Passed | Failed / Caveat | Exact Accounting Details |
|---|---:|---:|---:|---|
| Frozen Baseline Manifest | 68 | 68 | 0 | `68/68 MATCH` against Task J SHA-256 manifest |
| Disjoint Dataset Integrity | 33 | 33 | 0 | `11/11` per benchmark (`c432`, `c880`, `c1908`) |
| RTL Sim Invocations (`iverilog` + `vvp`) | 156 | 155 | 1 | `108/108` primary + `47/48` secondary (`c432/random_seed3/g16/test` Windows `0xC0000005` / `3221225477` after 3 attempts) |
| Compiler Retry Breakdown | 23 retried | 22 pass retry | 1 fail retry | `133` first-attempt pass + `23` unique retried (`17` attempt 2 + `5` attempt 3 passed; `1` failed); `29` retry events; `185` total attempts |
| Python–RTL Metric Cross-Checks (`T1–T4`) | 624 | 620 | 4 | `432/432` primary exact `MATCH`; `188/192` secondary exact `MATCH` (`4` skipped due to the single C432 `seed3/g16/test` RTL crash; Python metrics retained for descriptive stats) |
| Formal Equivalence (`Yosys sat -verify`) | 114 | 114 | 0 | `38/38` per benchmark (`activated`, `open_bench`, `single_fault_fixture`) |
| Generic Yosys Synthesis (`synth`) | 111 | 111 | 0 | `37/37` per benchmark (`_orig`, `_open`, `_top`, `_activity_fixture`; `$scopeinfo` excluded from logic cell counts) |

---

## 4. Reconciled Held-Out `test` Comparative Results (`N = 5,000`)

### Held-Out T2 Bit Corruption (`BC%`, Higher Indicates Stronger Wrong-Key Corruption)

| Benchmark | Method | `G=8` | `G=16` | `G=32` | `G=64` |
|---|---|---:|---:|---:|---:|
| **C432** (`36` PI, `7` PO) | `random_frozen_seed1` | `26.5143%` | `29.6400%` | `36.6743%` | `37.5000%` |
| **C432** | `greedy_ref` | `40.3686%` | `40.7629%` | `40.7771%` | **`42.0057%`** |
| **C432** | `gen_aware` | **`42.1829%`** | **`45.5029%`** | **`45.2200%`** | `41.3714%` |
| **C880** (`60` PI, `26` PO) | `random_frozen_seed1` | `12.0262%` | `8.9077%` | `15.3223%` | `28.5954%` |
| **C880** | `greedy_ref` | `33.4431%` | **`48.0662%`** | **`53.7669%`** | `54.5492%` |
| **C880** | `gen_aware` | `33.4431%` | `47.9115%` | `53.6992%` | **`54.9954%`** |
| **C1908** (`33` PI, `25` PO) | `random_frozen_seed1` | `20.8984%` | `23.0920%` | `30.9496%` | `38.2768%` |
| **C1908** | `greedy_ref` | **`36.1352%`** | `68.0248%` | **`95.7144%`** | `95.5544%` |
| **C1908** | `gen_aware` | `36.1064%` | **`68.0272%`** | `95.6800%` *(peak)* | **`95.5904%`** |

### Key Cross-Benchmark Conclusions (`12` `(benchmark, G)` Pairs, `gen_aware` vs. `greedy_ref`)
1. **Substantial Gains Over Frozen Seed-1 Random:** Both deterministic fault-impact selectors strongly outperform `random_frozen_seed1` on held-out T2 bit corruption across all `12/12` configurations (`+3.8714` to `+15.8629` pp on C432, `+21.4169` to `+39.0038` pp on C880, `+15.2080` to `+64.7304` pp on C1908 for `gen_aware`). All `108/108` primary simulations pass T1 functional correctness (`0` mismatches under activated keys).
2. **Mixed Descriptive Outcomes Against Greedy Reference:** Across `12` pairs on `test`:
   - **Held-out T2 BC%:** `gen_aware` leads on `6` pairs (notably C432 `G=8,16,32` by `+1.8143`, `+4.7400`, `+4.4429` pp), ties on `1` (`c880 G=8` identical selection), and trails on `5`. On C880 (`G=16,32` within `0.16` pp) and C1908 (`all G` within `0.04` pp), the two methods are practically comparable.
   - **Held-out 5-subset `pstdev` (`pp`, lower is better):** `6` Proposed lower, `1` Equal (`c880 G=8`), `5` Greedy lower.
   - **Absolute `|Train - Test|` T2 BC generalization gap (`pp`, lower is better):** `5` Proposed smaller, `1` Equal (`c880 G=8`), `6` Greedy smaller (all deterministic C880/C1908 gaps remain `<= 0.23` pp due to large `N=10,000/5,000` independent draws).
   - **T3 single-fault mean BC%:** `2` Proposed higher, `1` Equal, `9` Greedy higher.
   - **T4 single seeded fixed pattern BC%:** `6` Proposed higher, `1` Equal, `5` Greedy higher.
3. **Generic Synthesis Footprint (`111/111`, `$scopeinfo` excluded):** Relative to `_orig` net logic cells (`C432=122`, `C880=257`, `C1908=205`), `gen_aware` open circuits require `156–295` cells (`C432`), `270–419` (`C880`), and `224–347` (`C1908`), comparable to `random_frozen_seed1` (`156–289`, `272–405`, `220–375`) and `greedy_ref` (`158–291`, `270–414`, `222–358`).
