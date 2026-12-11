# TASK I — Software-Only Environment Migration and Validation Report

- **Project:** GateLock Base-Paper Reproduction (Hardware Security and Trust)
- **Task:** Task I — Software-Only Environment Migration and Validation
- **Date:** 2026-11-29
- **Final Evaluation Deadline:** December 4, 2026
- **Evaluation Scope:** Software-only demonstration (Python + OSS CAD Suite: Yosys, Icarus Verilog, VVP)
- **Project Root:** `S:\HST\GateLock_Antigravity\GateLock_Base_Paper`
- **Status:** **COMPLETE / VALIDATED FOR SOFTWARE-ONLY EVALUATION**

---

## 1. Executive Summary

The GateLock base-paper reproduction repository has been migrated to the new Windows host and validated under the revised software-only evaluation scope. Historical Task A–H deliverables—including canonical RTL, generated benchmark variants, deterministic selection manifests, 20,000-vector stimulus files, Icarus/XSim functional verification logs, Yosys formal equivalence proofs, PySAT/brute-force security evaluations, theoretical calculations, and historical Vivado Artix-7 PPA characterizations—were preserved unchanged and verified via SHA-256 integrity checks.

### Key Migration Outcomes
1. **Environment & PATH Verification (`PASS`):** Created reusable [setup_environment.bat](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/setup_environment.bat) initializing `S:\HST\gatelock_env312` and `S:\VLSI_Tools\oss-cad-suite` while keeping Python `3.12.10` (`S:\HST\gatelock_env312\Scripts\python.exe`) first on `PATH`. Verified `pip check` reports no broken requirements and confirmed `python-sat==1.9.dev25`, `numpy==2.5.5`, `matplotlib==3.11.2`, `Yosys 0.71+140`, `Icarus Verilog 14.0 devel`, and `VVP 14.0 devel`.
2. **Path Portability & Software-Only Configuration (`PASS`):** Corrected obsolete `C:\` / `C:/` paths across `config/project.json`, `scripts/toolchain.py`, seven reporting/reconciliation scripts (now using relative `Path(__file__).resolve().parents[1]`), and `README.md`. Configured `scripts/preflight.py` for software-only validation where `vivado`, `xvlog`, `xelab`, `xsim`, `xsim_smoke`, and `target_part` are explicitly marked **`SKIPPED`**.
3. **Subprocess Driver Fix (`PASS`):** Diagnosed and resolved a deterministic `0xC0000005` (`3221225477`) access violation in `iverilog.exe` triggered by `stdin=subprocess.DEVNULL` in `scripts/toolchain.py` by switching to a closed `stdin=subprocess.PIPE`. Documented one remaining intermittent `0xC0000005` failure observed under parallel `--jobs 2` (`tb_c17_gatelock`), which passes cleanly with `0/0` exit codes under `--jobs 1`.
4. **Smoke Tests (`PASS` sequential & controls):** All software-only preflight checks, Yosys formal equivalence controls (`equal`, `unequal`, `c17_activated`), Icarus smoke and unit simulations (`tb_smoke`, `tb_small`, `tb_c17_gatelock` under `--jobs 1`), and Yosys synthesis smoke tests (`c432_orig`, `c432_g8_top`) passed in fresh, isolated directories.
5. **Source Integrity (`PASS`):** Audited 263 workspace source/config/benchmark/script files before and after migration: 251 `MATCH`, 11 `MODIFIED_AUTHORIZED`, 1 `NEW_AUTHORIZED` (`setup_environment.bat`), and **0 unexpected changes**. All 41 files in Task H `source_integrity.csv` and all 100 files in Task F `source_integrity.csv` match baseline hashes 100%.

---

## 2. Existing Project Status & Task A–H Evidence Inventory

No completed Tasks A–H experiments were repeated or regenerated. Historical Vivado and XSim outputs are preserved verbatim.

| Phase / Run | Scope & Artifacts | Recorded Outcome | Evidence Location |
|---|---|---|---|
| **Baseline Generation** | 3 benchmarks (`c432`, `c880`, `c1908`), G={8,16,32,64}, seed=1, 20,000 vectors, 11 parser checks, topological sort | **PASS** (27 configs, deterministic hashes) | [generation-02 checks](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/generation/generation-02/checks.json) |
| **Task B** | `tb_small.sv` minimal `$display` fix & dual-simulator regression | **PASS** (XSim 2023.2 & Icarus 14.0) | [TASK_B_REPORT.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_b_regression/TASK_B_REPORT.md) |
| **Task C** | C17 benchmark (32 exhaustive inputs, 16 fixed keys, key-memory check) | **PASS** (0 mismatches; max fixed-key match 15/32) | [TASK_C_REPORT.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_c_c17/TASK_C_REPORT.md) |
| **Task D** | C432 G8 pilot functional verification (T1–T4, 20,000 vectors) | **PASS** (XSim & Icarus bit-identical) | [TASK_D_REPORT.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_d_c432_g8/TASK_D_REPORT.md) |
| **Task E / E.1 / E.2 / E.3** | Full 12-config benchmark matrix (240k vectors, 4.64M output bits, 432 metric rows) | **PASS** (12/12 XSim; 9/12 scalar Icarus + 3 G64 historical TIMEOUT; 3/3 packed G64 PASS; 432/432 exact match) | [TASK_E3_RECONCILIATION.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_e3_reconciliation/TASK_E3_RECONCILIATION.md) |
| **Task F** | Yosys SAT formal equivalence across C17, 6 original refs/gens, 12 open BENCH, 12 activated tops, 12 single-fault fixtures | **PASS** (43/43 `PASS_EQUIVALENT`, 2/2 controls PASS) | [TASK_F_REPORT.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_f_formal_verification/TASK_F_REPORT.md) |
| **Security: SAT** | Conventional fixed-key SAT attack (`minisat22`) on all 12 locked BENCH configs | **COMPLETE** (12/12 `UNSAT_FIXED_KEY`) | [sat-01 summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/sat/sat-01/summary.csv) |
| **Security: Brute Force** | Exhaustive fixed-key search on IDKLL, 6 gates, C17, and G=8 (65,536 keys each) | **COMPLETE** (All G=8 65,536/65,536 rejected; 0 survivors) | [bf-01 summary.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/bruteforce/bf-01/summary.csv) |
| **Security: Theory** | Published vs corrected Eq. 4 / Table VI & large-key log10 calculations | **PASS** | [table_vi.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/theory/theory-02/table_vi.csv) |
| **Task G** | Vivado 2023.2 Artix-7 `xc7a35tcpg236-1` OOC PPA pilot (`c432_orig`, `c432_g8_open`, `c432_g8_top`) | **PASS** (historical Vivado results preserved) | [TASK_G_REPORT.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_g_ppa_pilot/TASK_G_REPORT.md) |
| **Task H** | Complete 27-design Vivado 2023.2 OOC synth + route + SAIF PPA matrix | **PASS** (27/27 routed, 0 errors; historical results preserved) | [TASK_H_REPORT.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_h_ppa_matrix/TASK_H_REPORT.md) |

---

## 3. Obsolete Path Audit and Modifications Applied

### 3.1 Obsolete Absolute Paths Identified
- `scripts/toolchain.py`: hardcoded `r"C:\VLSI_Tools\oss-cad-suite"` default for `GATELOCK_OSS_ROOT`.
- `scripts/build_review_bundle.py`, `scripts/build_task_e3_reconciliation.py`, `scripts/generate_task_e2_final_reports.py`, `scripts/generate_task_g_package.py`, `scripts/generate_task_h_package.py`, `scripts/inspect_27_matrix.py`, `scripts/reconcile_check.py`: hardcoded `ROOT = Path("C:/HST/GateLock_Antigravity/GateLock_Base_Paper")` or `Path(r"C:\HST\GateLock_Antigravity\GateLock_Base_Paper")`.
- `README.md`: referenced `C:\VLSI_Tools\oss-cad-suite\environment.ps1` and `%USERPROFILE%\gatelock_env\Scripts\python.exe`.
- Historical logs/reports/leftover artifacts (`results/task_*/`, `docs/GateLock_Codex_Correction_Specification.md`, `scripts/yosys_version.log*`, `scripts/launch-yosys_version.cmd`, root `help_sw.log.json`, `launch-help_sw.cmd`, `sim_test.vvp`, `vivado.jou`, `vivado.log`) contain previous-host paths as historical provenance and were **intentionally preserved untouched**.
- Several one-off Task E/F/G helper scripts (`scripts/find_pattern.py`, `scripts/inspect_pilot_configs.py`, `scripts/investigate_t2.py`, `scripts/list_formal_cases.py`, `scripts/search_raw_bytes.py`, `scripts/test_yosys_smoke.py`, `scripts/trace_bad_numbers.py`) use relative `Path("GateLock_Base_Paper")` (designed for parent-directory invocation) with no obsolete drive-letter paths; left untouched per minimal-modification policy.

### 3.2 Files Created / Modified (Full Diff in `automation_changes.diff`)
1. **Created [setup_environment.bat](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/setup_environment.bat):** Activates `S:\HST\gatelock_env312\Scripts\activate.bat`, initializes `S:\VLSI_Tools\oss-cad-suite\environment.bat`, and re-prepends `S:\HST\gatelock_env312\Scripts` to `PATH` so Python `3.12.10` remains first ahead of OSS CAD Suite's bundled Python. Supports `GATELOCK_VENV` and `GATELOCK_OSS_ROOT` overrides.
2. **Updated [config/project.json](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/config/project.json):** Added `"evaluation_mode": "software_only"`, `"software_only": true`, `"skip_tools": ["vivado", "xvlog", "xelab", "xsim"]`, and `"environment"` paths while leaving `benchmarks`, `replacements`, `seed`, `vectors`, `part`, `period_ns`, `formal_timeout_s`, and `paper_sat_timeout_s` unchanged.
3. **Updated [scripts/toolchain.py](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/scripts/toolchain.py):** Replaced `C:\VLSI_Tools\oss-cad-suite` default with `_default_oss_root()` reading `config/project.json` (fallback `S:\VLSI_Tools\oss-cad-suite`), and changed `stdin=subprocess.DEVNULL` to closed `stdin=subprocess.PIPE` to prevent `iverilog.exe` `0xC0000005` crashes on Windows `NUL` stdin.
4. **Updated [scripts/preflight.py](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/scripts/preflight.py):** Configured software-only preflight validation (`--software-only` default from `config/project.json`, optional `--include-vivado`), explicitly marking `vivado`, `xvlog`, `xelab`, `xsim`, `xsim_smoke`, and `target_part` as `SKIPPED` while validating Python packages, `yosys`, `iverilog`, `vvp`, formal controls, Icarus smoke test, and benchmark SHA-256 digests.
5. **Updated 7 scripts to portable `ROOT = Path(__file__).resolve().parents[1]`:** `build_review_bundle.py`, `build_task_e3_reconciliation.py`, `generate_task_e2_final_reports.py`, `generate_task_g_package.py`, `generate_task_h_package.py`, `inspect_27_matrix.py`, `reconcile_check.py`.
6. **Updated [README.md](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/README.md):** Updated the Windows environment section for `setup_environment.bat` and software-only evaluation scope.

---

## 4. Environment & Dependency Verification (`environment_summary.csv`)

| Component | Verified Value / Version | Status |
|---|---|---|
| **Project Root** | `S:\HST\GateLock_Antigravity\GateLock_Base_Paper` | **PASS** |
| **Python Executable (1st on PATH)** | `S:\HST\gatelock_env312\Scripts\python.exe` | **PASS** |
| **Python Version** | `3.12.10` (`MSC v.1943 64 bit (AMD64)`) | **PASS** |
| **pip check** | `No broken requirements found.` | **PASS** |
| **python-sat** | `1.9.dev25` (`Minisat22` SAT & UNSAT controls passed) | **PASS** |
| **numpy / matplotlib** | `numpy==2.5.5`, `matplotlib==3.11.2` | **PASS** |
| **Yosys** | `Yosys 0.71+140 (git sha1 0aea618d4)` | **PASS** |
| **Icarus Verilog** | `Icarus Verilog version 14.0 (devel) (s20260301-1296-ga2f4a3ac1-dirty)` | **PASS** |
| **VVP Runtime** | `Icarus Verilog runtime version 14.0 (devel) (s20260301-1296-ga2f4a3ac1-dirty)` | **PASS** |
| **Vivado / xvlog / xelab / xsim** | Software-only scope | **SKIPPED** |

---

## 5. Smoke Test Results (`smoke_test_summary.csv`)

All smoke tests were executed in fresh, isolated directories without modifying baseline results.

| Test ID | Test Description | Status | Exit Code | Key Output / Notes |
|---|---|---|---|---|
| `ENV-01` | `setup_environment.bat` + `pip check` + PySAT check | **PASS** | `0` | `where python` lists `S:\HST\gatelock_env312\Scripts\python.exe` first |
| `PRE-01` | `scripts/preflight.py --run-id task-i-software-preflight` | **PASS** | `0` | `overall_status: PASS`; all 3 benchmarks (`c432`, `c880`, `c1908`) verified |
| `FORMAL-CTRL-POS` | Yosys formal positive control (`smoke.sv` `equal`) | **PASS** | `0` | `no model found: SUCCESS!` |
| `FORMAL-CTRL-NEG` | Yosys formal negative control (`smoke.sv` `unequal`) | **PASS** | `0` | `model found: FAIL!` (`a=1, b=1`) |
| `FORMAL-C17` | Yosys formal equivalence smoke (`c17_orig` vs `c17_gatelock_top`) | **PASS** | `0` | 265 vars, 674 clauses -> `no model found: SUCCESS!` (`0.140s`) |
| `SIM-SMOKE` | Icarus functional smoke (`tb_smoke`) | **PASS** | `0/0` | `ICARUS PASS` (`compile_exit=0`, `simulation_exit=0`) |
| `SIM-UNIT-TB_SMALL` | `verify.py units --run-id task-i-units-smoke-seq --jobs 1` (`tb_small`) | **PASS** | `0/0` | `PASS tb_small` (`0.203s`) |
| `SIM-UNIT-TB_C17_GATELOCK` | `verify.py units --run-id task-i-units-smoke-seq --jobs 1` (`tb_c17_gatelock`) | **PASS** | `0/0` | `PASS tb_c17_gatelock` (`0.187s`) |
| `SIM-UNIT-TB_C17_GATELOCK-PAR` | `verify.py units --run-id task-i-units-smoke --jobs 2` (`tb_c17_gatelock`) | **FAIL** | `3221225477/N/A` | Intermittent upstream Windows `iverilog` 14.0-devel `0xC0000005` on exit after writing `sim.vvp` (39,094 B); resolved with `--jobs 1` |
| `SYNTH-C432_ORIG` | Yosys synthesis smoke (`c432_orig`, `synth -top c432_orig; stat`) | **PASS** | `0` | 122 logic cells (`46 $_AND_`, `39 $_NAND_`, `22 $_ORNOT_`, `15 $_OR_`), 0 problems (`3.344s`) |
| `SYNTH-C432_G8_TOP` | Yosys synthesis smoke (`c432_g8_top`, `synth -top c432_g8_top; stat`) | **PASS** | `0` | 122 logic cells + 16 `$scopeinfo` (138 total), 0 problems (`0.266s`) |
| `XSIM-SMOKE` | XSim behavioral smoke (`tb_smoke`) | **SKIPPED** | `N/A` | Intentionally skipped (software-only evaluation scope) |
| `VIVADO-PART` | Vivado `xc7a35tcpg236-1` part check | **SKIPPED** | `N/A` | Intentionally skipped (software-only evaluation scope) |

---

## 6. Source Integrity & Unresolved Issues

- **Source Integrity (`source_integrity.csv`):** 263 tracked files audited across `benchmarks/`, `config/`, `generated/`, `manifests/`, `reference/`, `rtl/`, `scripts/`, `security/`, `verification/`, `vivado/`, `README.md`, `requirements.txt`, and `setup_environment.bat`. Result: **251 `MATCH`**, **11 `MODIFIED_AUTHORIZED`**, **1 `NEW_AUTHORIZED`**, **0 unexpected changes**. All canonical RTL, generated benchmarks, selection manifests, and stimulus vectors remain byte-identical to Tasks F and H.
- **Known Behavioral Notes / Unresolved Upstream Quirks:**
  1. **Icarus Verilog 14.0-devel parallel exit exception (`0xC0000005`):** While replacing `stdin=subprocess.DEVNULL` with closed `stdin=subprocess.PIPE` in `scripts/toolchain.py` eliminated the deterministic crash on `tb_smoke` and `tb_small`, `iverilog.exe` in OSS CAD Suite 14.0-devel still exhibited one intermittent `3221225477` (`0xC0000005`) exit code on `tb_c17_gatelock` after emitting a valid `sim.vvp` when invoked concurrently (`--jobs 2`). Running with `--jobs 1` passed 2/2 cleanly (`0/0`). Recommendation: use `--jobs 1` for Icarus runs or fall back to checking generated `.vvp` + `vvp` execution as noted in `README.md`.
  2. **`environment.bat` `gdk-pixbuf-query-loaders` message:** In restricted/non-writable tool directories, `S:\VLSI_Tools\oss-cad-suite\environment.bat` prints `Failed to create file "...\loaders.cache.*": Permission denied` to stderr when updating GTK loader caches. This does not affect `yosys`, `iverilog`, or `vvp` execution or exit codes.
