# Corrected Supported Research Claims vs. Unsupported Extrapolations

This document audits what the verified experimental evidence supports and explicitly forbids claims that exceed observed Task A–P1 evidence.

---

## 1. Strictly Supported Claims

### Claim 1 — Substantial Functional T2 Gain Over Random Gate Selection
- **Statement:** Both deterministic fault-impact selectors (`greedy_ref` and `gen_aware` with `λ=5.0, α=1.0`) consistently achieve higher held-out T2 bit corruption (`BC%`) and primary-output dispersion (`H_norm`, especially on multi-output C880 and C1908) than the frozen `random_frozen_seed1` baseline across all `12/12` `(benchmark, G)` configurations (`C432`, `C880`, `C1908`; `G ∈ {8, 16, 32, 64}`).
- **Quantitative Basis:** Held-out `test` T2 BC% gains of `gen_aware` over `random_frozen_seed1` span `+3.8714` to `+15.8629` pp on C432 (`+10.32%` to `+59.09%` relative), `+21.4169` to `+39.0038` pp on C880 (`+92.32%` to `+437.87%` relative), and `+15.2080` to `+64.7304` pp on C1908 (`+72.77%` to `+209.15%` relative), peaking at `95.6800%` for C1908 `G=32` (`95.5904%` at `G=64`).

### Claim 2 — Benchmark-Dependent Benefit Over Pure Greedy Reference
- **Statement:** Incorporating 5-fold population standard deviation penalty and base-$e$ normalized PO-entropy regularization into greedy selection yields observable T2 BC% and 5-subset dispersion improvements over `greedy_ref` in regimes where single-split greedy choices are noisier (notably C432 `G=8, 16, 32`, gaining `+1.8143`, `+4.7400`, and `+4.4429` pp T2 BC while cutting 5-subset `pstdev` on `G=8, 16, 32, 64`).
- **Quantitative Basis:** Across all `12` held-out `(benchmark, G)` pairs (`c880 G=8` is tied on identical selected gates):
  - **Held-out T2 BC%:** `gen_aware` higher = `6`, Equal = `1`, `greedy_ref` higher = `5`.
  - **Held-out 5-subset `pstdev` (pp, lower better):** `gen_aware` lower = `6`, Equal = `1`, `greedy_ref` lower = `5`.
  - **Absolute `|Train - Test|` T2 BC gap (pp, lower better):** `gen_aware` smaller = `5`, Equal = `1`, `greedy_ref` smaller = `6`.
  - **T3 single-fault mean BC%:** `gen_aware` higher = `2`, Equal = `1`, `greedy_ref` higher = `9`.
  - **T4 single seeded pattern BC%:** `gen_aware` higher = `6`, Equal = `1`, `greedy_ref` higher = `5`.
- On C880 (`G=16, 32`, `|\Delta| <= 0.16` pp) and C1908 (`G=8, 16, 32, 64`, `|\Delta| <= 0.04` pp), held-out T2 BC% differences are `< 0.5` pp and practically comparable.

### Claim 3 — Formal Equivalence & Software-Level Functional Correctness
- **Statement:** Every primary locked configuration passes T1 functional equivalence (`0` mismatches on `N=10,000` train, `N=5,000` val, `N=5,000` test, plus historical baselines), `114/114` Yosys `sat -verify` formal equivalence checks (`activated`, `open_bench`, `single_fault_fixture`), and `432/432` primary Python–RTL metric cross-checks (`620/624` total including secondary random-seed runs).

### Claim 4 — Generic Yosys Logic-Cell Footprint Parity
- **Statement:** At matched `(benchmark, G)`, `gen_aware` exhibits generic Yosys logic-cell counts (`stdcells.genlib`, `$scopeinfo` excluded) comparable to `random_frozen_seed1` and `greedy_ref` across all `111/111` synthesis runs (e.g., `_open` at `G=64`: `295` vs `289`/`291` on C432; `419` vs `405`/`414` on C880; `347` vs `375`/`358` on C1908).

---

## 2. Unsupported or Explicitly Prohibited Claims

1. **Do NOT claim universal superiority over Greedy Reference:** `6/12` T2 BC wins and `5/12` train–test gap wins (plus `2/12` on T3 mean single-fault BC) prove conditional/circuit-dependent value, **not** universal dominance.
2. **Do NOT confuse C1908 `G=32` peak with `G=64`:** Explicitly state `G=32` = `95.6800%` (peak) and `G=64` = `95.5904%`, rather than quoting `95.68%` as the `G=64` endpoint.
3. **Do NOT equate T2/T4 fault corruption with cryptographic SAT/attack resistance:** Wrong-key bit corruption measures fault-impact sensitivity under unkeyed/bad-key/fixed-key inputs only. No new SAT, SMT, removal, or `32/64/128`-bit brute-force attacks were run.
4. **Do NOT claim physical FPGA LUT, timing, or ASIC power PPA from Yosys counts:** Generic Yosys `stdcells` cell count excludes FPGA LUT packing, routing congestion, critical-path delay, and switching power.
5. **Do NOT claim inferential statistical significance:** All 5-seed (`stdev`) and 5-subset (`pstdev`) metrics are descriptive summaries on fixed deterministic datasets; no p-values or confidence intervals apply.
6. **Do NOT equate Task M `greedy_ref` with unavailable historical greedy code:** Historical greedy scripts were absent at Task K; `greedy_ref` is a cleanly documented deterministic training-set T2 BC reference implementation.
