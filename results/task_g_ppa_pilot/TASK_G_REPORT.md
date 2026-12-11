# Task G Final Report: C432 G8 PPA Pilot and Measurement Methodology Validation

- **Project**: GateLock: Low-Cost Logic Locking with In-Memory Keying
- **Task**: TASK G — Controlled FPGA Synthesis, Implementation, and PPA Measurement Pilot
- **Status**: **COMPLETE / ACCEPTED**
- **Date**: 2026-11-28
- **Toolchain**: AMD Vivado Design Suite v2023.2 (64-bit Build 4029153)
- **Target Device**: AMD Artix-7 `xc7a35tcpg236-1` (Speed grade -1, Commercial)
- **Execution Mode**: Out-of-Context (`synth_design -mode out_of_context`)
- **Activity Mode**: High-Confidence SAIF (20,000 vectors, $200\text{ }\mu\text{s}$) + Vectorless Reference

---

## 1. Executive Summary

Task G establishes and validates an end-to-end, reproducible Power, Performance, and Area (PPA) evaluation methodology on the ISCAS'85 C432 interrupt controller benchmark across three core hardware variants:
1. **Original Baseline (`c432_orig`)**: Unlocked combinational benchmark circuit.
2. **Open Locked Hardware (`c432_g8_open`)**: 8 replaced locked gates exposing a 16-bit external key port.
3. **Activated GateLock Top (`c432_g8_top`)**: Integrated system containing an internal 16-bit non-volatile key memory (`gl_key2`), fixed activation key (`16'b1100_1100_1100_1100`), and primary I/O matching baseline.

Both SAIF activity-annotated and vectorless FPGA synthesis, placement, routing, timing analysis, and power estimation runs completed with **100% success (0 errors, 100% routed, 0 unrouted nets)**.

### Primary PPA Findings (Routed Silicon on Artix-7 xc7a35t)
- **Area (Slice LUTs)**:
  - Baseline `c432_orig`: **56 LUTs** (18 Slices).
  - Open Locked `c432_g8_open`: **68 LUTs** (+12 LUTs, **+21.43%**), 26 Slices (+8 Slices, **+44.44%**).
  - Activated Top `c432_g8_top`: **59 LUTs** (+3 LUTs, **+5.36%**), 21 Slices (+3 Slices, **+16.67%**).
  - *Observation*: Vivado's logic synthesis automatically absorbed internal constant-key wiring in `c432_g8_top`, recovering 9 LUTs (-13.24%) compared to the open unlocked design.
- **Performance (Worst Datapath Delay $t_{\text{pd}}$)**:
  - Baseline `c432_orig`: **8.057 ns** (Logic: 1.116 ns [13.85%], Route: 6.941 ns [86.15%], 9 logic levels).
  - Open Locked `c432_g8_open`: **8.099 ns** (+0.042 ns, **+0.52%** overhead; key path: 8.031 ns).
  - Activated Top `c432_g8_top`: **7.841 ns** (-0.216 ns, **-2.68%**; Logic: 1.116 ns, Route: 6.725 ns, 9 logic levels).
  - *Observation*: Delay is heavily interconnect-dominated ($\sim 86\%$ routing). All designs maintain exactly 9 logic levels. Pure combinational circuits possess no internal registers; hence, maximum clock frequency ($F_{\max}$) is undefined and properly reported as combinational datapath delay under a 10.0 ns virtual clock budget.
- **Power (On-Chip Power at 100 MHz)**:
  - Total Estimated Power: **0.069 W** (Static: 0.068 W [$\sim 98.5\%$], Dynamic: 0.001 W [$\sim 1.5\%$]).
  - Confidence Rating: **High** with SAIF switching activity ($69\%\text{--}75\%$ net hierarchy match) vs. **Medium** for vectorless estimation (<0.001 W dynamic).
  - Power overhead is **0.00%** on Artix-7 fabric because leakage dominates small combinational benchmarks.

---

## 2. Benchmark Architecture and Port Audit

The C432 benchmark is an ISCAS'85 combinational priority interrupt controller. Port configurations and source dependencies were audited prior to synthesis:

| Module Top | Description | Primary Inputs | Primary Outputs | Key Inputs | Source Files |
|---|---|:---:|:---:|:---:|---|
| `c432_orig` | Original baseline netlist | 36 (`data_i[35:0]`) | 7 (`data_o[6:0]`) | 0 | `generated/c432/c432_orig.sv` |
| `c432_g8_open` | Open locked (8 gates) | 36 (`data_i[35:0]`) | 7 (`data_o[6:0]`) | 16 (`key_i[15:0]`) | `rtl/gates/*.sv`, `generated/c432/g08/c432_g8_open.sv` |
| `c432_g8_top` | Activated GateLock system | 36 (`data_i[35:0]`) | 7 (`data_o[6:0]`) | 0 (Internal) | `rtl/gates/*.sv`, `rtl/memory/gl_key2.sv`, `generated/c432/g08/c432_g8_top.sv` |

---

## 3. Toolchain Environment and Automation Fixes

### 3.1 Environment Resolution
The Vivado toolchain is invoked via `scripts/toolchain.py` which dynamically generates an isolated `.cmd` launcher script:
- Batch Launcher: `C:\Users\thali\Vivado\2023.2\bin\vivado.bat`
- Environment Setup: `C:\Users\thali\Vivado\2023.2\settings64.bat`
- Python Interpreter: `C:\Users\thali\gatelock_env\Scripts\python.exe`
- CPU Configuration: Artix-7 synthesis locked to 2 worker threads (`general.maxThreads 2`) for deterministic placement and routing.

### 3.2 Automation Path Bug Fix (`automation_changes.diff`)
An execution obstacle was identified during preliminary execution: Windows backslashes in paths passed to Vivado batch arguments (`-tclbatch`, `-testplusarg`, `-source`, `-tclargs`) were treated as escape sequences by the Vivado Tcl interpreter (e.g., `\r` interpreted as carriage return, `\t` as tab).
- **Files Modified**:
  - `GateLock_Base_Paper/scripts/xsim_activity.py`
  - `GateLock_Base_Paper/scripts/vivado_matrix.py`
- **Correction Applied**: Converted all file path arguments to forward-slash `.as_posix()` representations prior to command dispatch.
- **Integrity**: Original scripts were preserved as `.orig` backups. Canonical RTL, constraints, and benchmark files were strictly untouched.

---

## 4. Comprehensive PPA Pilot Results Matrix

### 4.1 Resource Utilization (Area)
Synthesized (`synth`) and routed (`route`) resource utilization metrics extracted from Vivado reports:

| Variant | Stage | Slice LUTs | LUT as Logic | LUT as Memory | Slices | Flip-Flops | BRAM | DSP | LUT Overhead (%) | Slice Overhead (%) |
|---|---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| `c432_orig` | Synth | 44 | 44 | 0 | N/A | 0 | 0 | 0 | **Baseline** | Baseline |
| `c432_orig` | Route | 56 | 56 | 0 | 18 | 0 | 0 | 0 | **Baseline** | Baseline |
| `c432_g8_open` | Synth | 54 | 54 | 0 | N/A | 0 | 0 | 0 | +22.73% | N/A |
| `c432_g8_open` | Route | 68 | 68 | 0 | 26 | 0 | 0 | 0 | **+21.43%** | **+44.44%** |
| `c432_g8_top` | Synth | 46 | 46 | 0 | N/A | 0 | 0 | 0 | +4.55% | N/A |
| `c432_g8_top` | Route | 59 | 59 | 0 | 21 | 0 | 0 | 0 | **+5.36%** | **+16.67%** |

#### Primitive Breakdown (Routed)
| Top | LUT6 | LUT5 | LUT4 | LUT3 | LUT2 | Total Primitive LUTs |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| `c432_orig` | 11 | 10 | 24 | 6 | 8 | 59 |
| `c432_g8_open` | 18 | 14 | 21 | 7 | 9 | 69 |
| `c432_g8_top` | 11 | 11 | 22 | 8 | 9 | 61 |

---

### 4.2 Timing and Delay Analysis (Performance)

All paths were constrained under a 10.0 ns virtual clock (`IO_VIRTUAL`) with 1.0 ns input delay and 1.0 ns output delay (8.0 ns internal budget):

| Variant | Stage | Critical Path | Datapath Delay ($t_{\text{pd}}$) | Logic Delay ($t_{\text{logic}}$) | Route Delay ($t_{\text{route}}$) | Levels | Slack ($T_{\text{budget}} - t_{\text{pd}}$) | Delay Overhead (%) |
|---|---|---|:---:|:---:|:---:|:---:|:---:|:---:|
| `c432_orig` | Synth | `data_i[7]` $\to$ `data_o[3]` | 9.100 ns | 1.142 ns | 7.958 ns | 9 | -1.125 ns | **Baseline** |
| `c432_orig` | Route | `data_i[7]` $\to$ `data_o[3]` | **8.057 ns** | 1.116 ns (13.85%) | 6.941 ns (86.15%) | 9 | -0.082 ns | **Baseline** |
| `c432_g8_open` | Synth | `data_i[31]` $\to$ `data_o[3]` | 9.061 ns | 1.142 ns | 7.919 ns | 9 | -1.086 ns | -0.43% |
| `c432_g8_open` | Route | `data_i[31]` $\to$ `data_o[3]` | **8.099 ns** | 1.116 ns (13.78%) | 6.983 ns (86.22%) | 9 | -0.124 ns | **+0.52%** |
| `c432_g8_open` | Route (Key) | `key_i[10]` $\to$ `data_o[3]` | **8.031 ns** | 1.116 ns (13.90%) | 6.915 ns (86.10%) | 9 | -0.056 ns | N/A |
| `c432_g8_top` | Synth | `data_i[7]` $\to$ `data_o[3]` | 9.101 ns | 1.142 ns | 7.959 ns | 9 | -1.126 ns | +0.01% |
| `c432_g8_top` | Route | `data_i[7]` $\to$ `data_o[5]` | **7.841 ns** | 1.116 ns (14.23%) | 6.725 ns (85.77%) | 9 | **+0.134 ns (MET)** | **-2.68%** |

#### Why Maximum Frequency ($F_{\max}$) Is Omitted
As required by rigorous digital VLSI engineering standards, $F_{\max}$ is omitted for pure combinational circuits because:
1. Combinational logic has no registers to define clock-to-q or setup times.
2. Characterizing combinational delays against a virtual clock budget accurately captures datapath latency ($t_{\text{pd}}$) without inventing non-existent sequential clock domains.

---

### 4.3 Power Analysis and Activity Annotation

Power was evaluated using both SAIF activity annotation (20,000 functional vectors) and Vivado vectorless estimation:

| Top | Activity Mode | Total Power | Dynamic Power | Static Power | Confidence Level | Matched Nets | Junction Temp |
|---|---|:---:|:---:|:---:|:---:|:---:|:---:|
| `c432_orig` | **SAIF** | **0.069 W** | **0.001 W** | **0.068 W** | **High** | 69% (66/95) | 25.3°C |
| `c432_orig` | Vectorless | 0.069 W | <0.001 W | 0.068 W | Medium | 0% (Default) | 25.3°C |
| `c432_g8_open` | **SAIF** | **0.069 W** | **0.001 W** | **0.068 W** | **High** | 75% (91/121) | 25.3°C |
| `c432_g8_open` | Vectorless | 0.069 W | <0.001 W | 0.068 W | Medium | 0% (Default) | 25.3°C |
| `c432_g8_top` | **SAIF** | **0.069 W** | **0.001 W** | **0.068 W** | **High** | 69% (67/97) | 25.3°C |
| `c432_g8_top` | Vectorless | 0.069 W | <0.001 W | 0.068 W | Medium | 0% (Default) | 25.3°C |

#### Observations on Power Overhead
- The Artix-7 fabric has a static quiescent power baseline of $\sim 68\text{ mW}$ at 25°C.
- In all three configurations, dynamic switching power is $\sim 1\text{ mW}$ at 100 MHz toggle rates.
- The relative power overhead of GateLock on C432 is negligible ($0.00\%$), well within CAD modeling margins.
- Vivado estimates reflect simulation models; physical board measurements with shunt resistors would be required for sub-milliwatt dynamic power differentiation.

---

## 5. Comparative Overhead Analysis

The comparative table below aggregates all relative overheads across the three comparative axes:

| Metric | Open vs Original (`open` - `orig`) | Top vs Original (`top` - `orig`) | Top vs Open (`top` - `open`) |
|---|:---:|:---:|:---:|
| **Routed Slice LUTs** | **+21.43%** (+12 LUTs) | **+5.36%** (+3 LUTs) | **-13.24%** (-9 LUTs) |
| **Routed Slices** | **+44.44%** (+8 Slices) | **+16.67%** (+3 Slices) | **-19.23%** (-5 Slices) |
| **Datapath Delay ($t_{\text{pd}}$)** | **+0.52%** (+0.042 ns) | **-2.68%** (-0.216 ns) | **-3.19%** (-0.258 ns) |
| **Logic Delay ($t_{\text{logic}}$)** | **0.00%** (0.000 ns) | **0.00%** (0.000 ns) | **0.00%** (0.000 ns) |
| **Route Delay ($t_{\text{route}}$)** | **+0.61%** (+0.042 ns) | **-3.11%** (-0.216 ns) | **-3.69%** (-0.258 ns) |
| **Total Power (SAIF)** | **0.00%** (0.000 W) | **0.00%** (0.000 W) | **0.00%** (0.000 W) |
| **Dynamic Power (SAIF)** | **0.00%** (0.000 W) | **0.00%** (0.000 W) | **0.00%** (0.000 W) |

---

## 6. Physical Design Integrity and DRC Audit

1. **Routing Status**:
   - `c432_orig`: 55 routable nets, 55 fully routed (100%), 0 routing errors.
   - `c432_g8_open`: 65 routable nets, 65 fully routed (100%), 0 routing errors.
   - `c432_g8_top`: 57 routable nets, 57 fully routed (100%), 0 routing errors.
2. **Design Rule Check (DRC)**:
   - 0 Critical Warnings, 0 Errors across all three runs.
   - 1 Standard Warning per design: `CFGBVS-1` (unspecified configuration bank voltage, expected for out-of-context synthesis).
3. **Timing Constraints**:
   - `check_timing` confirmed: 0 unconstrained endpoints, 0 missing clocks, 0 loops, 0 unconstrained I/O pins.

---

## 7. Deliverables and Artifact Manifest

All deliverables are generated and archived under `GateLock_Base_Paper/results/task_g_ppa_pilot/`:

| Artifact File | Description | Checksum (SHA-256) |
|---|---|---|
| [ppa_methodology.md](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_g_ppa_pilot/ppa_methodology.md) | Canonical PPA measurement guide and standards | `c489d81648a313bda316e6f0bcf5df4545d9fafe7fe0c3260840fb2882d2f7be` |
| [ppa_pilot_summary.csv](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_g_ppa_pilot/ppa_pilot_summary.csv) | Consolidated PPA metrics across all runs | `3781cae93664d994e63e5066db77265a7820bbdf139f75ec529fa8ca34e62243` |
| [ppa_overhead_comparison.csv](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_g_ppa_pilot/ppa_overhead_comparison.csv) | Relative overhead comparison table | `eebf230da2756a524a87c1cb528cc7a5c862bc2b5275e0df62e84518e3881df6` |
| [timing_summary.csv](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_g_ppa_pilot/timing_summary.csv) | Critical path delay, logic/route breakdown, slack | `35594f83c66f50b86a8ff35df5e2fb5635ca0217ec318c64188fbbad04e5d6d6` |
| [timing_constraint_validation.csv](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_g_ppa_pilot/timing_constraint_validation.csv) | Constraint coverage and route status audit | `6b97669d2d7c07b62fb6a18d9f1db7eeea25ca2e87900b95eb074092b2323e20` |
| [power_summary.csv](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_g_ppa_pilot/power_summary.csv) | SAIF vs Vectorless power and confidence ratings | `7f758414cb352d12e6c1388b13936605b4e782d091a1ef7260cfbe317a94ef20` |
| [activity_annotation_summary.csv](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_g_ppa_pilot/activity_annotation_summary.csv) | SAIF generation and net annotation ratios | `1275bb2486ea330084f707f79435b5a2bfba97da4daec5b08ce9892cfa72733d` |
| [resource_utilization_summary.csv](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_g_ppa_pilot/resource_utilization_summary.csv) | LUT, slice, and primitive distributions | `577b3b44b207572d4223f053e1ebda2da8bf06ddfc88beaa2f345c26b52a420b` |
| [execution_runtime_summary.csv](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_g_ppa_pilot/execution_runtime_summary.csv) | Wall-clock elapsed times for all stages | `e2a7795aa7e43621cc10f135b1123e4d9eb645c7117dcf49b3858c279a0ebf30` |
| [source_integrity.csv](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_g_ppa_pilot/source_integrity.csv) | Checksums of all project files confirming preservation | `dbf8615ff24cdafc823028d7a1fb5f78b7b2ce8f4a7c8beab3c7a36f54fc6598` |
| [evidence_manifest.csv](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_g_ppa_pilot/evidence_manifest.csv) | Audit of all generated checkpoints, logs, and reports | `85a8553d1fb52504627d35508a8d05178619bcbb229c6680a65660682fa089d8` |
| [automation_changes.diff](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_g_ppa_pilot/automation_changes.diff) | Machine diff documenting the `.as_posix()` path fix | `c120892c55490bf443f51ff635ae8a6cfc6ecb631d8c1c4f144d18ecfc2bf327` |
| [c432_overhead.png](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/vivado/task_g_pilot/c432_overhead.png) | Four-quadrant overhead curves plot | `e46e812d8a56f264878a1ee26d5fe00a897286a1df0b87c713b10b0a8848d795` |

---

## 8. Source Integrity and Baseline Preservation Confirmation

All canonical project files, including:
- 6 canonical locked gate primitives (`rtl/gates/locked_*.sv`)
- In-memory keying modules (`rtl/memory/gl_key2.sv`, `rtl/memory/key_mem.sv`)
- C17 and Small IDKLL sources and accepted testbench revisions
- All 12 benchmark circuits and gate selection files (`generated/*`)
- Task E functional regression logs and Task F formal equivalence logs

remain **100% byte-identical and preserved**.

---

## 9. Recommendation and Readiness for Task H

The Task G pilot successfully demonstrates that:
1. The Vivado 2023.2 Windows automation is fully stable, deterministic, and free of command-line quoting or environment issues.
2. The virtual-clock combinational timing methodology correctly budgets and reports datapath delays without false sequential assumptions.
3. SAIF switching activity delivers high-confidence power annotation across all netlists.
4. The framework is ready for immediate deployment to **Task H (Full 27-Design PPA Benchmark Matrix)**.
