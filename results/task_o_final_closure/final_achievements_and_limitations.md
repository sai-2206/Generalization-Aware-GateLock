# Final Verified Achievements and Methodological Limitations

**Date:** 2026-11-29  
**Audit Coverage:** Base-Paper Reproduction (Tasks A–J), Environment Migration (Task I), Novelty Study (Tasks K–O)

---

## 1. Consolidated Verified Achievements

1. **Software-Only Environment & Toolchain Integrity (Tasks I & O):**
   - Verified `Python 3.12.10` (`python-sat`, `matplotlib`, `numpy`), `Yosys 0.71+140`, and `Icarus Verilog / VVP 14.0 devel` initialized deterministically via [setup_environment.bat](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/setup_environment.bat).
   - Preserved all `68/68` canonical baseline SHA-256 digests unchanged across Tasks J, K, L, M, N, and O ([final_evidence_validation.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_o_final_closure/final_evidence_validation.csv)).
2. **Base-Paper Reproduction Reconciled Across All Benchmarks (Task J):**
   - Confirmed exact `12/12` agreement (`T2 VC%`, `T2 BC%`, `T3 mean BC%`) between Task J's historical `baseline_results_summary.csv` and Task N's fresh `historical_baseline` (`20,000` vectors) re-evaluation (`AUD-BASE-01`).
   - Verified baseline Stage 1–8.2a functional, formal (`43/43`), `sat-01` fixed-key (`12/12 UNSAT_FIXED_KEY`), `bf-01` $G=8$ (`65,536/65,536` keys rejected), and `theory-02` calculations with full provenance.
3. **Clean Train / Validation / Held-Out Test Infrastructure (`33/33 PASS`):**
   - Generated disjoint `10,000` train / `5,000` val / `5,000` test datasets for `c432`, `c880`, and `c1908` with `0` collisions, `0` inter-split overlap, and `0` overlap against frozen `generated/<bench>/vectors.mem`.
   - Enforced zero held-out test leakage during `gen_aware` parameter tuning (`task_m_frozen.json`, `test_set_accessed = false`).
4. **Full 36-Configuration Comparative Matrix Verified Complete (`36/36`):**
   - **`432/432`** primary sequential Icarus RTL functional checks (`T1`–`T4` across `train, val, test`) passed and matched Python `model_corruption.py` bit-for-bit (`0` activation mismatches in `T1`).
   - **`114/114`** Yosys SAT formal equivalence checks (`original_reference`, `original_generated`, `open_bench`, `activated`, `single_fault_fixture`) passed `PASS_EQUIVALENT`.
   - **`111/111`** generic Yosys synthesis runs passed with `$scopeinfo` metadata separated (`raw_total_cells - scopeinfo_cells == logic_cells` verified across all `111` rows) and architectural views (`_orig`, `_top`, `_open`, `_activity_fixture`) kept strictly distinct.
   - **`188/192`** secondary random seed (`2..5`) held-out `test` RTL-to-Python cross-checks passed (`64/64` on `c880`, `64/64` on `c1908`, `60/64` on `c432`).
5. **Substantive Empirical Findings:**
   - Demonstrated consistent, multi-benchmark superiority of deterministic fault-impact selection over `random_frozen_seed1` and the 5-seed random envelope (`T2 BC%` reaching `45.50%` on `c432`, `55.00%` on `c880`, and `95.71%` on `c1908`).
   - Revealed clear, honest cross-benchmark behavior differences: `gen_aware` escapes greedy's plateau on `c432` ($+4.74$ pp at `G=16`, $+4.44$ pp at `G=32$) and lowers held-out subset variance, whereas on wider `c880` (`26` POs) and `c1908` (`25` POs) both methods converge closely in `T2 BC%` while inverting their `T4` fixed-pattern ranking (`greedy_ref` higher on `c432`, `gen_aware` higher by $+7.70$ pp on `c1908` at `G=64`).

---

## 2. Consolidated Limitations and Unresolved Issues

1. **Unresolved Secondary Simulation Driver Failure (`c432 / random_seed3 / g16 / test`):**
   - `iverilog -g2012` crashed on Windows driver exit (`exit = 3221225477` / `0xC0000005`, `0` syntax diagnostics) across `3/3` retries (`4` CSV rows `T1`–`T4` marked `FAIL_COMPILE` / `CHECK_PARSE`). Across Tasks L–N, `23` of `156` sequential Icarus invocations needed bounded retries (`21` passed after retry on `c432/c880/c1908`; `1` remained unresolved). All `620` completed RTL runs (`100%` of `vvp` runs) matched Python exactly.
2. **Sample Sizes and Descriptive Statistics Only:**
   - Results reflect fixed `10k/5k/5k` Monte Carlo samples (`N = 5,000` test yields $\sim \pm 1.39\%$ worst-case binomial 95% CI) and `5` random seeds (`1..5`); descriptive `mean ± std` and `pp` differences are reported without formal hypothesis-testing p-values.
3. **Zero-Shot Parameter Transfer ($\lambda = 5.0, \alpha = 1.0$):**
   - Hyperparameters tuned on 7-output `c432` were frozen unchanged for `c880` (`26` POs) and `c1908` (`25` POs). Because larger output counts lower 5-fold $\sigma_{\text{BC}}$ naturally, $\lambda = 5.0$ had much weaker differentiation on `c880`/`c1908` than on `c432`.
4. **Absence of Comparative Novelty Security Experiments & Unarchived Legacy Greedy Script:**
   - No SAT, App-SAT, Double-DIP, removal, or brute-force security experiments were executed on `greedy_ref` or `gen_aware`; fault-response metrics alone do not prove attack resistance.
   - `greedy_ref` is a clean reference implementation distinct from the unavailable archived `c880_greedy_select.py`.
5. **Software-Only Generic Yosys Synthesis vs. Physical FPGA:**
   - Generic `synth -top` cell counts (`$scopeinfo` excluded) capture technology-independent Boolean complexity, not Artix-7 LUT packing, critical-path routing delay, or dynamic power (`TASK_H_REPORT.md` historical prose mismatch remains flagged `INCONSISTENT` vs verified Task H raw `.rpt` files).
6. **Baseline Historical Audit Caveats Preserved From Task J:**
   - `sat-01` proves fixed-key UNSAT only (plus `dips = dip_trace + 1`); `bf-01` leaves small-cell CSV accounting columns blank and covers `c17` via unit tests; 9 literature attacks in `docs/attack_analysis.md` and `32/64/128`-bit brute-force remain untested.
