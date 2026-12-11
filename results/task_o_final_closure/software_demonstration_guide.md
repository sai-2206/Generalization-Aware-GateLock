# Live Software Demonstration Guide (December 4, 2026 Evaluation)

**Evaluation Mode:** Strictly software-only (`Python 3.12.10`, `Yosys 0.71+140`, `Icarus Verilog / VVP 14.0 devel`).  
**Estimated Live Demo Duration:** ~3–5 minutes (reusing pre-generated frozen artifacts and running read-only / non-destructive verification checks).

---

## 1. Environment Initialization (Run Once in CMD)

Open `cmd.exe` in the repository root and initialize the toolchain (Python `3.12.10` stays first on `PATH`):

```bat
cd /d S:\HST\GateLock_Antigravity\GateLock_Base_Paper
call setup_environment.bat
```

*(Note: A non-fatal `Permission denied` stderr message on `gdk-pixbuf` `loaders.cache` inside sandboxed runs does not affect Python, Yosys, Icarus, or VVP exit codes.)*

---

## 2. Step-by-Step Live Demonstration Sequence

### Step 1 — Verify Toolchain & Frozen Baseline Integrity (`~2 seconds`)
Show that all `68` canonical base-paper artifacts remain bit-for-bit intact and preflight software checks pass (Vivado/XSim intentionally `SKIPPED`):

```bat
python novelty_v1/pipeline/check_baseline_freeze.py --phase live_demo
python scripts/preflight.py --run-id demo-preflight-check
```
Expected result: `[live_demo] verified=68 matched=68 mismatched=0` and `preflight` exits `0` (`Yosys`, `Icarus`, `VVP`, `PySAT`, formal controls `PASS`; `vivado`/`xsim` `SKIPPED`).

### Step 2 — Verify Disjoint Dataset Integrity Across C432, C880, and C1908 (`~3 seconds`)
Demonstrate strict data separation (`10,000` train / `5,000` val / `5,000` test, `0` inter-split overlap, `0` overlap with historical `vectors.mem`):

```bat
python novelty_v1/pipeline/dataset_gen.py --benchmark c432 --verify-only
python novelty_v1/pipeline/dataset_gen.py --benchmark c880 --verify-only
python novelty_v1/pipeline/dataset_gen.py --benchmark c1908 --verify-only
```
Expected result: `[c432] checks_passed=True (11/11)`, `[c880] checks_passed=True (11/11)`, `[c1908] checks_passed=True (11/11)`.

### Step 3 — Verify Cross-Task Evidence Consistency Read-Only (`~1 second`)
Run the automated Task O audit script to verify `AUD-FREEZE-01`..`AUD-DOC-01` across Tasks J, L, M, and N:

```bat
python novelty_v1/pipeline/audit_task_o.py
```
Expected result: JSON summary showing `"baseline_freeze": "68/68"`, `"primary_configs_complete": "36/36"`, `"total_rtl_py_match": "620/624"`, `"formal_equiv": "114/114"`, `"yosys_synth": "111/111"`.

### Step 4 — Live Hardware Equivalence, RTL Simulation & Yosys Synthesis Check (`~4 seconds`)
Demonstrate live RTL simulation and Yosys synthesis on an isolated configuration (`c432_g8` `gen_aware` held-out `test` split and `c432_orig` vs `c432_g8_open` Yosys synth into a temporary folder without touching `results/task_o_final_closure/`):

```bat
yosys -s results\novelty_v1\c432_task_m\formal\gen_aware\c432_g8_activated\prove.ys
cmd /d /c "pushd results\novelty_v1\c432_task_m\sim\gen_aware\g08\test && vvp sim.vvp && popd"
yosys -s results\novelty_v1\c432_task_m\yosys_synth\gen_aware\c432_g8_open\synth.ys
```
*Wait:* run `yosys -s` inside its working directory via `pushd`:
```bat
cmd /d /c "pushd results\novelty_v1\c432_task_m\formal\gen_aware\c432_g8_activated && yosys -s prove.ys && popd"
```
Expected outputs:
- Formal: `SAT proof finished - no model found: SUCCESS!`
- Packed Icarus (`vvp`): `METRIC,T1,good,0,0,5000,35000`, `METRIC,T2,all_bad,5000,14764,5000,35000`, `PASS c432_g8_top`
- Yosys Synth: `c432_g8_open` prints `164 cells` (`8` `$scopeinfo` excluded $\implies$ `156` net logic cells vs `122` in `c432_orig`).

### Step 5 — Walk Through Comparative Tables & Publication Figures
Present:
- [TASK_O_REPORT.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_o_final_closure/TASK_O_REPORT.md)
- [final_comparative_results.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_o_final_closure/final_comparative_results.csv)
- Figures `fig01`–`fig08` under [results/task_o_final_closure/figures](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_o_final_closure/figures)
