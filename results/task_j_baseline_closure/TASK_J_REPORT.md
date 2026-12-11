# TASK J — Existing Baseline Evidence Audit and Closure Report

- **Project:** GateLock Base-Paper Reproduction (Hardware Security and Trust)
- **Task:** Task J — Read-Only Existing Baseline Evidence Audit and Closure
- **Date:** 2026-11-29
- **Academic Evaluation Deadline:** December 4, 2026
- **Evaluation Scope:** Software-Only Demonstration (Python + OSS CAD Suite: Yosys, Icarus Verilog, VVP)
- **Readiness Verdict:** **READY TO PROCEED TO NOVELTY** *(with documented baseline caveats and corrected primary data references)*

---

## 1. Executive Summary and Readiness Conclusion

A read-only forensic audit was conducted across all nine GateLock base-paper reproduction stages (`Tasks A–I`), covering `sat-01`, `bf-01`, `theory-02`, `task_e3_reconciliation`, `task_f_formal_verification`, `task_g_ppa_pilot`, `task_h_ppa_matrix`, `task_i_migration`, `units-02`, `generation-02`, and `results/status.csv`.

**Conclusion:** **The existing baseline is sufficiently documented, cryptographically traceable, and verified to proceed with the proposed novelty**, provided that:
1. Subsequent comparisons cite the **verified primary CSVs and raw tool logs** compiled in [baseline_results_summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_j_baseline_closure/baseline_results_summary.csv) rather than the inconsistent Markdown tables in `TASK_H_REPORT.md` (24/27 rows mismatched) or the stale `results/status.csv` index.
2. Security claims strictly respect the fixed-key vs. known-address LUT trust-boundary distinction.
3. Subsequent software-only work follows the Task I/J methodology rules (`--jobs 1` for Windows Icarus simulations; consistent Yosys synthesis excluding `$scopeinfo` cells).

---

## 2. Stage-by-Stage Audit Scorecard

| Stage | Scope | Classification | Primary Verified Evidence | Key Audit Findings |
|---|---|---|---|---|
| **1–3** | IDKLL Example, 6 Locked Gates, Combined/Distributed LUTs | **VERIFIED** | `units-02`, `task_b_regression`, `task-i-units-smoke-seq` | 16 IDKLL + 96 gate checks + 32 `gl_key2` + 4 `key_mem` rows pass; clean `0/0` exits under `--jobs 1`. (`units-02` had `0xC0000005` compile exit.) |
| **4–5** | Parser, Nested Selection, C17 & 27-Config Matrix | **VERIFIED** | `generation-02`, `task_c_c17`, `benchmarks.json` | 11 negative parser checks, topological sort, deterministic `seed=1` nested `G={8,16,32,64}` (`20,000` vectors), C17 exhaustive 32 inputs. |
| **6** | Dual-Simulator Functional Sim & Yosys Formal Equivalence | **VERIFIED** | `task_e3_reconciliation`, `task_f_formal_verification` | **432/432** XSim vs Icarus metric rows match bit-for-bit across `31` verified raw logs (`0` T1 mismatches over `240k` vectors / `4.64M` bits); **43/43** Yosys formal proofs `PASS_EQUIVALENT`. *(Doc typo: `TASK_E_REPORT.md` says `27` inputs for C432 instead of `36`.)* |
| **7** | Conventional Fixed-Key SAT (`sat-01`) | **VERIFIED** | `results/sat/sat-01/` (`results.json`, `summary.csv`, traces) | **12/12** hashes match disk; **12/12** `UNSAT_FIXED_KEY` (`minisat22`, `0.015–0.062s`). *Caveats:* fixed-key open-netlist model only; `dips` records solver iterations (`dip_trace_len + 1`); `solver_seconds` quantized at `~15.6 ms`. |
| **8.2** | Bounded Fixed-Key Brute Force (`bf-01`) | **VERIFIED** *(G=8)* / **PROVISIONAL** *(small CSV)* / **MISSING_EVIDENCE** *(32–128b)* | `results/bruteforce/bf-01/`, `units-02` | `c432_g8`, `c880_g8`, `c1908_g8`: **65,536/65,536** fixed keys rejected (`accounting_check=true`, hashes match). Small-circuit `summary.csv` has blank fields and delegates `c17` to `units-02`; 32/64/128-bit spaces intentionally `NOT_RUN`. |
| **8.3** | Theoretical Combinatorial Analysis (`theory-02`) | **VERIFIED** | `results/theory/theory-02/` | 8/8 `Table VI` totals match at 3 sig figs; Eq. 4 missing `r=0` term (`b!`) quantified; `k=16..128` Stirling bounds and $2^{4G}$ known-address LUT space recorded. |
| **8.5** | Literature Attack Matrix (9 Attacks) | **MISSING_EVIDENCE** | `docs/attack_analysis.md` | All 9 comparative attacks explicitly documented as `NOT EXPERIMENTALLY TESTED` under reduced scope. |
| **9** | Historical Vivado 2023.2 Artix-7 PPA (`Tasks G & H`) | **VERIFIED** *(raw & CSVs)* / **INCONSISTENT** *(report MD)* | `results/vivado/task_h_vivado/`, `ppa_full_matrix.csv`, `ppa_overhead_matrix.csv` | **27/27** raw `.rpt` files, `metrics.csv`, `ppa_full_matrix.csv`, `TASK_H_REVIEW_BUNDLE.txt`, and Task G pilot agree 100%. However, `TASK_H_REPORT.md` prose/tables mismatch **24/27** designs. Non-mandatory in software-only scope. |
| **Index** | Master Status Index (`results/status.csv`) | **INCONSISTENT** | `results/status.csv` | Stale pre-Task-E.3/F/G/H index (lists Stage 7/8 as `NOT_RUN` and XSim/Vivado as `BLOCKED`). |
| **Task I** | Software-Only Migration & Smoke Validation | **VERIFIED** | `results/task_i_migration/` | Python `3.12.10` first on `PATH`, Yosys `0.71+140`, Icarus/VVP `14.0`, preflight `PASS`, Yosys synth & formal `PASS`, sequential Icarus `--jobs 1` `PASS` (`0/0`), `263/263` file integrity audited (`0` unexpected). |

---

## 3. Reconciled Baseline Quantitative Summary (Primary Verified Sources)

*(Extracted directly from `task_e3_reconciliation`, `task_f_formal_verification`, `sat-01`, `bf-01`, and primary `vivado/task_h_vivado` / `ppa_full_matrix.csv`; see [baseline_results_summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_j_baseline_closure/baseline_results_summary.csv) for all 30 columns.)*

| Bench | $G$ | Formal (Open / Act / Fault) | T1 Match | T2 Bit Corrupt | T3 Mean Bit Corrupt | SAT Status (`actual DIPs` / `iters`) | 16b Brute Force | Vivado Orig $\to$ Open $\to$ Act LUTs (Actual Raw) |
|---|---:|:---:|---:|---:|---:|---|---|---:|
| `c432` | 8 | PASS / PASS / PASS | 100% | 25.97% | 9.60% | `UNSAT_FIXED_KEY` (`1` / `2`, 0.015s) | 65,536/65,536 rej. | 56 $\to$ 68 (+21.43%) $\to$ 59 (+5.36%) |
| `c432` | 16 | PASS / PASS / PASS | 100% | 29.18% | 7.89% | `UNSAT_FIXED_KEY` (`1` / `2`, 0.016s) | Out of scope | 56 $\to$ 75 (+33.93%) $\to$ 56 (0.00%) |
| `c432` | 32 | PASS / PASS / PASS | 100% | 36.23% | 6.77% | `UNSAT_FIXED_KEY` (`1` / `2`, 0.016s) | Out of scope | 56 $\to$ 70 (+25.00%) $\to$ 59 (+5.36%) |
| `c432` | 64 | PASS / PASS / PASS | 100% | 37.17% | 7.42% | `UNSAT_FIXED_KEY` (`2` / `3`, 0.031s) | Out of scope | 56 $\to$ 103 (+83.93%) $\to$ 61 (+8.93%) |
| `c880` | 8 | PASS / PASS / PASS | 100% | 12.01% | 1.92% | `UNSAT_FIXED_KEY` (`1` / `2`, 0.016s) | 65,536/65,536 rej. | 62 $\to$ 75 (+20.97%) $\to$ 66 (+6.45%) |
| `c880` | 16 | PASS / PASS / PASS | 100% | 8.96% | 1.86% | `UNSAT_FIXED_KEY` (`1` / `2`, 0.031s) | Out of scope | 62 $\to$ 83 (+33.87%) $\to$ 67 (+8.06%) |
| `c880` | 32 | PASS / PASS / PASS | 100% | 15.40% | 2.04% | `UNSAT_FIXED_KEY` (`1` / `2`, 0.032s) | Out of scope | 62 $\to$ 90 (+45.16%) $\to$ 67 (+8.06%) |
| `c880` | 64 | PASS / PASS / PASS | 100% | 28.70% | 2.32% | `UNSAT_FIXED_KEY` (`1` / `2`, 0.031s) | Out of scope | 62 $\to$ 116 (+87.10%) $\to$ 66 (+6.45%) |
| `c1908` | 8 | PASS / PASS / PASS | 100% | 20.92% | 3.69% | `UNSAT_FIXED_KEY` (`1` / `2`, 0.047s) | 65,536/65,536 rej. | 79 $\to$ 75 (-5.06%) $\to$ 90 (+13.92%) |
| `c1908` | 16 | PASS / PASS / PASS | 100% | 23.03% | 2.88% | `UNSAT_FIXED_KEY` (`1` / `2`, 0.047s) | Out of scope | 79 $\to$ 91 (+15.19%) $\to$ 77 (-2.53%) |
| `c1908` | 32 | PASS / PASS / PASS | 100% | 30.72% | 3.06% | `UNSAT_FIXED_KEY` (`2` / `3`, 0.062s) | Out of scope | 79 $\to$ 105 (+32.91%) $\to$ 75 (-5.06%) |
| `c1908` | 64 | PASS / PASS / PASS | 100% | 38.14% | 2.74% | `UNSAT_FIXED_KEY` (`2` / `3`, 0.062s) | Out of scope | 79 $\to$ 124 (+56.96%) $\to$ 75 (-5.06%) |

---

## 4. Key Audit Findings & Methodological Guardrails for Novelty

1. **Software-Only Scope & Yosys Resource Comparison Rule:** Vivado, XSim, and physical FPGA flows are preserved historically and are non-mandatory going forward. Future synthesis comparisons will use consistent Yosys settings and **must exclude `$scopeinfo` metadata cells** (observed as 16 extra non-logic cells in `c432_g8_top` vs `c432_orig`, both having 122 actual logic cells).
2. **Sequential Icarus Execution Rule:** Use `--jobs 1` for Icarus Verilog on Windows to avoid the intermittent parallel `0xC0000005` driver exit issue observed in `task-i-units-smoke`.
3. **Security Claim Guardrails:** `sat-01` (`UNSAT_FIXED_KEY`) and `bf-01` (`65,536/65,536` rejected at `G=8`) establish resistance **only** against an input-independent fixed external key on the open locked BENCH netlist. They do **not** establish universal security against known-address $2^{4G}$ LUT inference, synthesis constant-folding/removal, or the 9 untested literature attacks.
4. **Baseline Reference Freeze:** All 68 canonical config, benchmark, stimulus, RTL, and frozen selection artifacts are SHA-256 indexed in [baseline_reference_manifest.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_j_baseline_closure/baseline_reference_manifest.csv) for identical-condition comparison against upcoming novelty work.

---

## 5. Task J Deliverable Index

- [TASK_J_REPORT.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_j_baseline_closure/TASK_J_REPORT.md)
- [baseline_stage_status.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_j_baseline_closure/baseline_stage_status.csv)
- [baseline_results_summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_j_baseline_closure/baseline_results_summary.csv)
- [evidence_validation.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_j_baseline_closure/evidence_validation.csv)
- [outstanding_issues.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_j_baseline_closure/outstanding_issues.md)
- [baseline_methodology_and_limitations.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_j_baseline_closure/baseline_methodology_and_limitations.md)
- [baseline_reference_manifest.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_j_baseline_closure/baseline_reference_manifest.csv)
- [TASK_J_REVIEW_BUNDLE.txt](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_j_baseline_closure/TASK_J_REVIEW_BUNDLE.txt)
