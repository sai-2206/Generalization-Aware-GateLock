# Task N — Outstanding Issues, Failure Log, and Evidence Limitations

**Date:** 2026-11-29  
**Scope:** Full benchmark comparative study (`c432`, `c880`, `c1908` across `random_frozen_seed1`, `greedy_ref`, `gen_aware`, and secondary random seeds `2..5`)

---

## 1. Preserved Failures and Bounded Retry Log

### 1.1 Unresolved Icarus Compilation Driver Failure (1 of 156 Simulations)
- **Case:** `c432 / random_seed3 / g16 / test` (`4` metric rows: `T1`, `T2`, `T3`, `T4` in [functional_verification_summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_n_full_comparison/functional_verification_summary.csv), reused from Task M).
- **Failure Mode:** `iverilog -g2012` exited `3221225477` (`0xC0000005` Windows driver access violation on teardown) on all `3/3` bounded retry attempts, emitting `0` Verilog syntax errors in [compile.log](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/novelty_v1/c432_task_m/sim/random_seed3/g16/test/compile.log).
- **Handling:** Classified explicitly as `FAIL_COMPILE` / `CHECK_PARSE`; **not** marked `PASS`. Python `model_corruption.py` evaluation for `c432 random_seed3 g16` succeeded cleanly, and those rows are flagged as Python-only (lacking RTL cross-check) rather than RTL-verified.

### 1.2 Transient Windows `iverilog` Exit Crashes Resolved via Bounded Retry (`3` Max Attempts)
Out of `156` total sequential (`--jobs 1`) Icarus simulations across Tasks L, M, and N (`52` per benchmark), `22` simulations encountered `exit = 3221225477` on attempt 1 or 2 before succeeding on retry (`21` passed cleanly after retry, `1` failed as logged above):
- **`c432` (`7` total retried runs):** `random_frozen_seed1` (`g8 val` att=2, `g8 test` att=3, `g32 train` att=3), `greedy_ref` (`g16 test` att=2), `random_seed2` (`g8 test` att=2), `random_seed3` (`g64 test` att=2), `random_seed5` (`g8 test` att=2), plus `random_seed3 g16 test` (`FAIL_COMPILE` att=3).
- **`c880` (`9` total retried runs, all passed):** `random_frozen_seed1` (`g16 train` att=2, `g32 val` att=2), `greedy_ref` (`g8 val` att=2, `g16 test` att=3), `gen_aware` (`g16 val` att=2, `g64 test` att=2), `random_seed3` (`g8 test` att=2, `g32 test` att=2), `random_seed4` (`g16 test` att=2).
- **`c1908` (`6` total retried runs, all passed):** `random_frozen_seed1` (`g32 test` att=2, `g64 val` att=2), `greedy_ref` (`g8 val` att=3, `g64 train` att=2), `gen_aware` (`g64 train` att=2), `random_seed4` (`g32 test` att=3).
- Zero `vvp` runtime failures occurred in any simulation (`620/624` RTL rows `PASS` and `MATCH`).

---

## 2. Verification Coverage Distinction

| Configuration Tier | Total Cases | RTL Sim & Python Match | Formal Equiv | Yosys Synth | Notes |
|---|---:|---|---|---|---|
| **36 Primary Configurations** (`3` bench $\times$ `3` methods $\times$ `4` $G$) | `36` (`432` RTL rows) | `432/432` (`100%`) | `108/108` (`100%`) | `108/108` (`100%`) | Fully verified across all splits (`train, val, test`) |
| **Baseline Original Circuits** (`c432, c880, c1908`) | `3` | Verified via `T1` | `6/6` | `3/3` | Reference & generated equivalence verified |
| **Secondary Seeds `2..5` (`test` RTL cross-check)** | `48` configs (`192` RTL rows) | `188/192` (`97.9%`) | N/A | N/A | `train`/`val` and `c432 seed3 g16 test` metrics are Python-only (`model_corruption.py`) |

---

## 3. Methodological & Infrastructure Limitations

1. **No Security Proof:** Functional corruption, output entropy, and subset stability do **not** measure SAT, SMT, structural ML, or removal-attack resilience. Key-recovery / security attacks on greedy vs generalization-aware selections have not yet been executed.
2. **Unavailable Legacy Greedy Script:** `greedy_ref` is a clean incremental `T2` bit-corruption baseline implemented in `novelty_v1`; it cannot be equated with the missing archived `c880_greedy_select.py`.
3. **Zero-Shot Parameter Transfer ($\lambda = 5.0, \alpha = 1.0$):** Parameters tuned solely on `c432` (`7` POs) produced near-identical selections to `greedy_ref` on `c880` (`26` POs) and `c1908` (`25` POs) because natural multi-output averaging lowered 5-fold standard deviation $\sigma_{\text{BC}}$ by $3\text{–}5\times$. Per-benchmark validation scaling or normalized penalty formulation was intentionally deferred without retuning under Task N constraints.
4. **Generic Synthesis vs FPGA Hardware:** Yosys logic-cell counts (`$scopeinfo` excluded) measure technology-independent Boolean primitives rather than Vivado Artix-7 LUT packing, timing closure, or power.
