# Corrected Software Demonstration Guide (Software-Only Evaluation)

**Evaluation Mode:** Strictly software-only (`Python 3.12.10`, `Yosys 0.71+140`, `Icarus Verilog / VVP 14.0 development`).  
**Non-Destructive Guarantee:** All commands below leave the `68` frozen Task J baseline artifacts, `novelty_v1/` datasets/selectors, `results/task_o_final_closure/`, and `results/task_p1_publication_readiness/` unmodified.

---

## 0. Environment Initialization (Run Once in CMD)

Open Windows `cmd.exe` in the repository root and initialize the pinned toolchain:

```bat
cd /d S:\HST\GateLock_Antigravity\GateLock_Base_Paper
call setup_environment.bat
```

*(Note: In restricted environments, GTK/gdk-pixbuf or Matplotlib font-cache warnings on `stderr` are non-fatal and do not alter tool exit codes or outputs.)*

---

## Stage A — Read-Only Evidence Review (No Files Created or Overwritten)

### A1. Verify All `68/68` Frozen Base-Paper Artifacts
Checks SHA-256 hashes and byte sizes against [baseline_reference_manifest.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_j_baseline_closure/baseline_reference_manifest.csv) without writing any file:

```bat
python novelty_v1/pipeline/check_baseline_freeze.py --phase live_demo
```
**Observed output:** `[live_demo] verified=68 matched=68 mismatched=0` (exit `0`).

### A2. Verify Disjoint Dataset Integrity (`33/33` Checks) Across C432, C880, and C1908
Verifies vector uniqueness, mutual split disjointness (`10,000` train / `5,000` val / `5,000` test), input bit-widths, and zero overlap with historical baseline `vectors.mem`:

```bat
python novelty_v1/pipeline/dataset_gen.py --benchmark c432 --verify-only
python novelty_v1/pipeline/dataset_gen.py --benchmark c880 --verify-only
python novelty_v1/pipeline/dataset_gen.py --benchmark c1908 --verify-only
```
**Observed outputs:**
- `[c432] checks_passed=True (11/11)`
- `[c880] checks_passed=True (11/11)`
- `[c1908] checks_passed=True (11/11)`

### A3. Verify Consolidated Comparative, Formal, Synthesis, and Retry Accounting
Runs the Task P1 read-only audit mode (**never** run `audit_task_o.py` during a demo, as `audit_task_o.py` rewrites `results/task_o_final_closure/`):

```bat
python novelty_v1/pipeline/audit_task_p1.py --verify-only
```
**Observed summary:**
- `PRE_FREEZE: 68/68`
- `TASK_O_ROWS`: `comparative_rows: 144`, `generalization_rows: 248`, `resource_rows: 111`, `task_o_audit_checks_passed: "7/9"` (the remaining 2 are `AUD-FUNC-01: PASS_WITH_DOCUMENTED_FAILURE` and `AUD-DOC-01: PASS_DOCUMENTED`)
- `INVOCATION_TOTALS`: `planned_rtl_invocations: 156`, `successful_rtl_invocations: 155`, `failed_rtl_invocations: 1`, `primary_rtl_invocations_passed: "108/108"`, `secondary_rtl_invocations_passed: "47/48"`, `first_attempt_pass: 133`, `unique_configs_requiring_retries: 23`, `retried_configs_passed: 22` (`17` attempt 2, `5` attempt 3), `retried_configs_failed: 1` (`c432/random_seed3/g16/test`), `total_compiler_attempts: 185`, `individual_retry_events: 29`, `planned_metric_cross_checks: 624`, `successful_metric_cross_checks: 620` (`432/432` primary, `188/192` secondary), `formal_checks_passed: "114/114"`, `yosys_synth_passed: "111/111"`.

---

## Stage B — Replay Existing Pre-Compiled Simulation Artifact (`vvp`)

Demonstrate deterministic replay of the saved packed Icarus binary `sim.vvp` for `c432`, `gen_aware` (`lambda=5.0, alpha=1.0`), `G=8`, held-out `test` split (`N=5,000`, `7` POs $\implies$ `35,000` PO bits):

```bat
pushd results\novelty_v1\c432_task_m\sim\gen_aware\g08\test
vvp sim.vvp
popd
```
**Observed output:**
- `METRIC,T1,good,0,0,5000,35000` (`0/35,000` bit mismatches under valid key activation)
- `METRIC,T2,all_bad,5000,14764,5000,35000` (`5,000/5,000` vector corruption = `100.00%`; `14,764/35,000` bit corruption = `42.1829%`)
- `METRIC,T3,0..7,...` (all 8 single-gate fault checks) and `METRIC,T4,...` (`4` fixed-pattern checks in packed TB)
- `PASS c432_g8_top`

---

## Stage C — Fresh Live Verification in Clean/Isolated Scope (No Historical Files Mutated)

### C1. Live Yosys Formal Equivalence Check (`prove.ys` via `pushd`)
Always change into the script's directory via `pushd` because `prove.ys` loads local `miter.sv` relative to the working directory:

```bat
pushd results\novelty_v1\c432_task_m\formal\gen_aware\c432_g8_activated
yosys -s prove.ys | findstr /C:SUCCESS
popd
```
**Observed output:** `SAT proof finished - no model found: SUCCESS!` (exit `0`).

### C2. Live Yosys Generic Synthesis Cell-Count Check (`_orig` vs `_open` via `pushd`)
Runs `yosys -s synth.ys` in read-only stdout mode (`stat`) without writing any files:

```bat
pushd results\novelty_v1\c432_pilot\yosys_synth\c432_orig
yosys -s synth.ys | findstr /C:122
popd
pushd results\novelty_v1\c432_task_m\yosys_synth\gen_aware\c432_g8_open
yosys -s synth.ys | findstr /C:cells
popd
```
**Observed output:**
- `c432_orig`: `122 cells` (`0` `$scopeinfo`)
- `c432_g8_open`: `164 cells` total (`8` `$scopeinfo` cells excluded $\implies$ `156` net logic cells, `+27.87%` vs `_orig`).

### C3. Fresh Isolated `iverilog -g2012` Compile & `vvp` Run in `%TEMP%\gatelock_demo_sim`
To prove live compilation and simulation from `.sv` RTL + `.mem` test vectors without touching any repository directory:

```bat
mkdir %TEMP%\gatelock_demo_sim
copy /Y results\novelty_v1\c432_task_m\sim\gen_aware\g08\test\*.sv %TEMP%\gatelock_demo_sim > nul
copy /Y results\novelty_v1\c432_task_m\sim\gen_aware\g08\test\vectors.mem %TEMP%\gatelock_demo_sim > nul
pushd %TEMP%\gatelock_demo_sim
iverilog -g2012 -s c432_g8_top -o sim_live.vvp c432_orig_lifted.sv c432_g8_lifted.sv tb_packed.sv
vvp sim_live.vvp
popd
rmdir /S /Q %TEMP%\gatelock_demo_sim
```
**Observed output:** Identical `METRIC,T1,good,0,0,5000,35000`, `METRIC,T2,all_bad,5000,14764,5000,35000`, and `PASS c432_g8_top` (exit `0`), with zero workspace mutations.

*(Optional environment smoke test if requested by examiners: `python scripts/preflight.py --run-id demo_live` writes an isolated preflight log into `results/preflight/demo_live/` verifying Yosys, Icarus, VVP, PySAT, and intentionally `SKIPPED` Vivado/XSim.)*

---

## Stage D — Final Publication Figures & Consolidated Evidence Walkthrough

1. [TASK_P1_REPORT.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_p1_publication_readiness/TASK_P1_REPORT.md) — Complete publication-readiness correction closure report.
2. [corrected_project_summary.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_p1_publication_readiness/corrected_project_summary.md) — Reconciled end-to-end project summary (Tasks A–P1).
3. [corrected_paper_figures_and_tables.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_p1_publication_readiness/corrected_paper_figures_and_tables.md) — IEEE paper tables and figure captions matching `fig01`–`fig08`.
4. Figures under [results/task_p1_publication_readiness/figures](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_p1_publication_readiness/figures) (`fig01`–`fig08` in `300 dpi` PNG, PDF, and SVG).
