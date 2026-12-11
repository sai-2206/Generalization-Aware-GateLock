# Outstanding Issues and Audit Discrepancies

**Audit Scope:** Read-only baseline audit across Tasks A–I (Stages 1–9)  
**Date:** 2026-11-29  

---

## 1. Critical Documentation & Index Inconsistencies (`INCONSISTENT`)

### 1.1 `TASK_H_REPORT.md` Contradicts Raw Vivado Reports and CSVs (24 / 27 Designs)
- **Location:** [TASK_H_REPORT.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_h_ppa_matrix/TASK_H_REPORT.md) vs [ppa_full_matrix.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_h_ppa_matrix/ppa_full_matrix.csv), [ppa_overhead_matrix.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_h_ppa_matrix/ppa_overhead_matrix.csv), [TASK_H_REVIEW_BUNDLE.txt](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_h_ppa_matrix/TASK_H_REVIEW_BUNDLE.txt), and raw `.rpt` files under `results/vivado/task_h_vivado/`.
- **Finding:** Automated cross-checking confirms **27/27** raw Vivado `route/utilization.rpt` files match `ppa_full_matrix.csv`, `results/vivado/task_h_vivado/metrics.csv`, and `TASK_H_REVIEW_BUNDLE.txt` bit-for-bit. However, the Markdown narrative and tables in `TASK_H_REPORT.md` mismatch **24/27** designs (every design except `c432_orig`, `c432_g8_open`, `c432_g8_top`):
  - `c880_orig`: `TASK_H_REPORT.md` claims `209 LUTs / 68 Slices / 8.196 ns`; actual raw Vivado report is `62 LUTs / 20 Slices / 7.312 ns`.
  - `c1908_orig`: `TASK_H_REPORT.md` claims `150 LUTs / 53 Slices / 8.324 ns`; actual raw Vivado report is `79 LUTs / 23 Slices / 7.395 ns`.
  - `c432_g16..g64`: `TASK_H_REPORT.md` claims `77, 62, 96, 70, 108, 81 LUTs`; actual raw reports are `75, 56, 70, 59, 103, 61 LUTs`.
  - `TASK_H_REPORT.md` Section 5 Mermaid plot and "Circuit Complexity Amortization" bullets cite the wrong scaling figures (`+1.33%..+26.00%` for C1908), whereas the actual raw Vivado data shows negative LUT delta for `c1908_g16_top` (`-2.53%`), `c1908_g32_top` (`-5.06%`), `c1908_g64_top` (`-5.06%`), and `c1908_g8_open` (`-5.06%`) due to LUT packing/constant propagation.
- **Resolution:** Historical `TASK_H_REPORT.md` is preserved untouched and classified `INCONSISTENT`. All Task J consolidation tables use exclusively the `VERIFIED` primary raw `.rpt` / `ppa_full_matrix.csv` / `ppa_overhead_matrix.csv` figures.

### 1.2 Stale Master Index `results/status.csv` and `docs/implementation_report.md`
- **Location:** [status.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/status.csv), [implementation_report.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/docs/implementation_report.md)
- **Finding:** `results/status.csv` was generated prior to Task E.3, Task F, Task G, Task H, `sat-01`, and `bf-01`. It still records Stage 7 SAT as `NOT_RUN`, Stage 8 G=8 brute force as `NOT_RUN`, Stage 6 XSim as `BLOCKED`, and Stage 9 Vivado as `BLOCKED` (`vivado-02`, exit `3221225781`), even though all of those runs subsequently completed and have archived raw evidence on disk.
- **Resolution:** Classified `INCONSISTENT` (stale). Preserved untouched; superseded for baseline closure by [baseline_stage_status.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_j_baseline_closure/baseline_stage_status.csv) and [baseline_results_summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_j_baseline_closure/baseline_results_summary.csv).

### 1.3 `TASK_E_REPORT.md` Benchmark Input-Width Typo
- **Location:** [TASK_E_REPORT.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_e_benchmark_matrix/TASK_E_REPORT.md) (Line 16)
- **Finding:** Section 1 states `C432 (27 inputs, 7 outputs, 160 gates)` instead of `36 inputs`. `c432.bench`, `manifests/benchmarks.json`, and all simulation logs use 36 primary inputs.

---

## 2. Provisional Reporting & Minor Metadata Quirks (`PROVISIONAL`)

### 2.1 Stage 7 (`sat-01`) `dips` Iteration Count & Timer Resolution
- **Location:** [gl_sat_attack.py](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/security/sat/gl_sat_attack.py) (Lines 373–405), [results.json](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/sat/sat-01/results.json), [summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/sat/sat-01/summary.csv)
- **Finding:** `gl_sat_attack.py` increments `iterations += 1` before calling `solver.solve()`. On the final UNSAT call, the loop breaks without appending to `dip_trace`, and writes `"dips": iterations`. Consequently, `dips = 2` corresponds to **1 actual distinguishing input** (`len(dip_trace) == 1`) plus 1 UNSAT termination call, and `dips = 3` corresponds to **2 actual distinguishing inputs** (`len(dip_trace) == 2`). Additionally, `solver_seconds` is `0.0` in 11/12 cases (`0.016s` in `c1908_g64`) due to Windows `time.monotonic()` ~15.6 ms tick granularity.

### 2.2 Stage 8 (`bf-01`) Incomplete `summary.csv` Fields & C17 Delegation
- **Location:** [summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/bruteforce/bf-01/summary.csv), [results.json](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/bruteforce/bf-01/results.json)
- **Finding:**
  - For `IDKLL_example` and the six `locked_*` cells, `bf-01/summary.csv` leaves `total_enumerated`, `sampled_survivors`, `formally_rejected`, and `timed_out` blank (`results.json` contains all per-key truth counts).
  - For `c17`, `bf-01` did not re-run evaluation inside `gl_bruteforce.py`; `results.json` records `"note": "C17 brute-force covered by unit test tb_c17_gatelock (16 keys × 32 inputs)"` and `summary.csv` leaves accounting columns blank (`units-02/tb_c17_gatelock/c17_fixed.csv` contains the verified 16-key × 32-input evidence).
  - For `c432_g8`, `c880_g8`, `c1908_g8`, `witnesses.csv` stores the first 100 rejection witnesses (capped in `gl_bruteforce.py`), while `total_enumerated = rejected = 65536` (`accounting_check = true`).

### 2.3 Task F (`FORMAL-01`) Metadata Field Quirk
- **Location:** [formal_check_inventory.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_f_formal_verification/formal_check_inventory.csv) (Row 2)
- **Finding:** `FORMAL-01` (`c17`, `activated`) records `locked_gates_g = 0` in the inventory table, whereas `c17_locked.sv` locks 2 designated NAND2 gates (`G10` and `G16`). The underlying Yosys formal proof (`results/task_f_formal_verification/runs/c17_activated/yosys.log`) proves the actual `c17_gatelock_top` circuit (`PASS_EQUIVALENT`).

### 2.4 Windows Icarus Verilog 14.0-devel Parallel Execution Quirk (`0xC0000005`)
- **Location:** [units-02/summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/simulation/units-02/summary.csv), [smoke_test_summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_i_migration/smoke_test_summary.csv)
- **Finding:** `units-02` logged `compile_exit=3221225477` (`0xC0000005`) on `iverilog.exe` exit after writing valid `.vvp` images. In Task I, switching `scripts/toolchain.py` to closed `stdin=subprocess.PIPE` fixed `tb_smoke` and `tb_small`, but parallel `--jobs 2` (`task-i-units-smoke`) still hit one intermittent `0xC0000005` on `tb_c17_gatelock` after writing `sim.vvp` (39,094 B). Sequential `--jobs 1` (`task-i-units-smoke-seq`) passed 2/2 with clean `0/0` exit codes.

---

## 3. Intentionally Excluded / Missing Evidence (`MISSING_EVIDENCE`)

1. **32/64/128-bit Exhaustive Brute Force (Stage 8.2b):** Computationally infeasible ($2^{32}$ to $2^{128}$ candidates); intentionally excluded (`NOT_RUN`).
2. **Nine Literature-Comparison Attacks (Stage 8.5):** Key sensitization, removal, App-SAT, Double-DIP, bypass, signature-based SAT, bit-flipping, FALL, and IFS/KBM are documented in `docs/attack_analysis.md` as `NOT EXPERIMENTALLY TESTED`.
3. **Memory-Aware / Known-Address Attacks:** Outside the baseline Stage 7/8 mandatory scope (legacy studies archived separately).
4. **Physical FPGA Bitstream / Board Deployment:** Explicitly out of scope (`vivado/constraints/` uses OOC virtual clock only).
