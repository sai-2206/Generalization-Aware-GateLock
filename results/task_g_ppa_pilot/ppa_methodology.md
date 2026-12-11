# GateLock PPA Measurement Methodology and Validation Guide

## 1. Overview and Architectural Scope

This document specifies the Power, Performance, and Area (PPA) evaluation methodology established during **Task G (C432 G8 PPA Pilot)** and validated on the AMD Vivado 2023.2 toolchain. It serves as the canonical methodological baseline for extending PPA characterization to the complete 27-benchmark matrix in Task H.

The pilot evaluates three hardware configurations of the ISCAS'85 C432 interrupt controller benchmark on the AMD Artix-7 FPGA (`xc7a35tcpg236-1`):
1. **Original Baseline (`c432_orig`)**: Pure combinational circuit (36 primary inputs, 7 primary outputs, ~160 primitive gates).
2. **Open Locked Hardware (`c432_g8_open`)**: 8 replaced locked gates exposing a 16-bit external key input (`data_i[35:0]`, `key_i[15:0]`, `data_o[6:0]`).
3. **Activated GateLock Top (`c432_g8_top`)**: Complete integrated system with an internal 16-bit distributed non-volatile key memory (`gl_key2`), internal key wiring, and primary I/O identical to baseline (`data_i[35:0]`, `data_o[6:0]`).

---

## 2. FPGA Toolchain and Synthesis Strategy

### 2.1 Hardware Platform & Toolchain
- **FPGA Part**: `xc7a35tcpg236-1` (Artix-7 family, CSG236 package, speed grade -1).
- **Tool Version**: AMD Vivado Design Suite v2023.2 (64-bit).
- **Environment**: Initialized via `C:\Users\thali\Vivado\2023.2\settings64.bat` in an isolated child process using `toolchain.py`.
- **Operating Conditions**: Commercial grade, typical silicon process, default thermal settings ($T_j = 25.3^\circ\text{C}$, effective $\theta_{JA} = 5.0^\circ\text{C/W}$).

### 2.2 Out-of-Context Synthesis Mode
All benchmark cores are evaluated using **Out-of-Context (OOC)** mode:
```tcl
synth_design -mode out_of_context -top $top -part $part
```
OOC synthesis ensures that:
- Primary I/O ports are not bounded by physical FPGA package pins, preventing artificial pin-placement congestion or I/O buffer insertion overheads.
- Logic is not optimized away due to disconnected package pins.
- Slices, LUTs, and interconnects reflect the exact intrinsic silicon resources required by the core netlist.

---

## 3. Timing Characterization Methodology

### 3.1 Pure Combinational Logic and the $F_{\max}$ Fallacy
The ISCAS'85 C432 benchmark is a **pure combinational circuit** containing zero internal sequential elements (flip-flops or latches). Consequently:
- **Maximum Clock Frequency ($F_{\max}$) is undefined** for the core netlist because there are no register-to-register feedback or launch/capture timing paths.
- It is technically incorrect to report an operating clock frequency for pure combinational logic.
- Instead, performance is rigorously characterized by the **worst-case combinational datapath delay** ($t_{\text{pd}}$) from primary inputs to primary outputs:
  $$t_{\text{pd}} = t_{\text{logic}} + t_{\text{route}}$$

### 3.2 Virtual Clock Timing Constraint
Timing paths are constrained using a standardized virtual clock budget defined in `vivado/constraints/core.xdc`:
```tcl
set gatelock_period_ns 10.0
create_clock -name IO_VIRTUAL -period $gatelock_period_ns
set_input_delay -clock IO_VIRTUAL -max [expr {$gatelock_period_ns * 0.1}] [all_inputs]
set_input_delay -clock IO_VIRTUAL -min 0.0 [all_inputs]
set_output_delay -clock IO_VIRTUAL -max [expr {$gatelock_period_ns * 0.1}] [all_outputs]
set_output_delay -clock IO_VIRTUAL -min 0.0 [all_outputs]
```
- **Virtual Clock Period**: $T_{\text{virtual}} = 10.0\text{ ns}$ (100 MHz reference).
- **Input Delay Budget**: $1.0\text{ ns}$ (10% of period).
- **Output Delay Budget**: $1.0\text{ ns}$ (10% of period).
- **Internal Datapath Target**: $T_{\text{budget}} = 10.0 - (1.0 + 1.0) = 8.0\text{ ns}$.
- **Slack Formulation**: $\text{Slack} = T_{\text{budget}} - t_{\text{pd}} - t_{\text{uncertainty}}$.

### 3.3 Timing Reporting and Categories
Two orthogonal timing categories are tracked:
1. **Data Path Delay**: Paths originating from data inputs (`data_i[*]`) and terminating at primary outputs (`data_o[*]`).
2. **Key Path Delay**: In open locked circuits (`c432_g8_open`), paths originating from key inputs (`key_i[*]`) and terminating at primary outputs (`data_o[*]`).

---

## 4. Power Estimation Methodology

### 4.1 Switching Activity Annotation (SAIF)
To achieve high-accuracy dynamic power estimates, switching activity is extracted from cycle-accurate gate-level simulation:
1. **Simulation Stimulus**: 20,000 pseudo-random functional vectors executed over $200\text{ }\mu\text{s}$ at $10.0\text{ ns}$ step intervals.
2. **Key Activity**:
   - For `c432_orig`: Vector stimulus applied to `data_i`.
   - For `c432_g8_open`: Matched random key stream applied to `key_i` concurrently with data vectors.
   - For `c432_g8_top`: Internal key memory drives fixed activation key (`16'b1100110011001100`).
3. **Activity Capture**: SAIF dumped via Vivado XSim `log_saif` encompassing all internal nets under `power_tb/dut`.
4. **Annotation**: Imported into Vivado post-synthesis and post-routing:
   ```tcl
   read_saif -strip_path power_tb/dut <top>.saif
   report_power -file power.rpt
   ```

### 4.2 Annotation Quality and Confidence Levels
- **SAIF Match Coverage**: $69\%$ to $75\%$ of internal design nets match simulation hierarchy, achieving a **"High"** Vivado confidence rating.
- **Vectorless Mode**: Default statistical estimation (assuming 12.5% default toggle rate on inputs) yields a **"Medium"** confidence rating.
- **Artix-7 Power Distribution**:
  - Baseline static power of the `xc7a35t` fabric is $\sim 68\text{ mW}$ at $25.3^\circ\text{C}$.
  - Dynamic power for small combinational circuits ($\sim 50\text{--}70$ LUTs) operating at 100 MHz is $\sim 1\text{ mW}$.
  - Total on-chip power is $\sim 69\text{ mW}$.
- **Methodological Disclaimer**: Vivado power reports represent CAD tool model estimations based on silicon characterization. They do not replace physical bench measurements using shunt resistors or current probes on physical evaluation hardware.

---

## 5. Area and Resource Utilization Methodology

### 5.1 Resource Metrics
Area is characterized at both stage checkpoints: post-synthesis (`synth`) and post-implementation (`route`):
1. **Slice LUTs**: Total Look-Up Tables utilized.
2. **LUT as Logic**: Pure combinational LUTs.
3. **LUT as Memory / Shift Register**: Distributed RAM or SRL primitives (0 in combinational benchmarks).
4. **Slice Registers (FFs)**: Storage elements (0 in combinational cores).
5. **Slices**: Physical clustered units of 4 LUTs and 8 FFs (available only post-route).
6. **Block RAM (BRAM)** and **DSP**: Dedicated macro primitives (0 in C432).
7. **Primitive Histogram**: Exact counts of `LUT2`, `LUT3`, `LUT4`, `LUT5`, and `LUT6`.

---

## 6. Overhead Calculation Formulated

All relative overhead percentages are computed against the original baseline (`c432_orig`) or between configurations:
$$\text{Overhead (\%)} = 100 \times \frac{\text{Metric}_{\text{test}} - \text{Metric}_{\text{baseline}}}{\text{Metric}_{\text{baseline}}}$$

Three comparative axes are reported:
1. **Open vs. Original (`c432_g8_open` vs `c432_orig`)**: Overhead introduced by locked gate structures alone without key storage.
2. **Top vs. Original (`c432_g8_top` vs `c432_orig`)**: Total end-to-end overhead of the integrated security solution.
3. **Top vs. Open (`c432_g8_top` vs `c432_g8_open`)**: Net impact of internalizing the key memory and constant-key optimization.

---

## 7. Pilot Validation Results Summary (C432 G8)

| Metric | Baseline (`c432_orig`) | Open Locked (`c432_g8_open`) | Activated Top (`c432_g8_top`) | Top vs Orig Overhead (%) | Top vs Open Delta |
|---|---|---|---|---|---|
| **Routed Slice LUTs** | 56 | 68 | 59 | **+5.36%** (+3 LUTs) | -9 LUTs (-13.24%) |
| **Routed Slices** | 18 | 26 | 21 | **+16.67%** (+3 Slices) | -5 Slices (-19.23%) |
| **Flip-Flops (FFs)** | 0 | 0 | 0 | **0.00%** (0 FFs) | 0 FFs |
| **Datapath Delay ($t_{\text{pd}}$)** | 8.057 ns | 8.099 ns | 7.841 ns | **-2.68%** (-0.216 ns) | -0.258 ns (-3.19%) |
| **Logic Delay ($t_{\text{logic}}$)** | 1.116 ns | 1.116 ns | 1.116 ns | **0.00%** (0.000 ns) | 0.000 ns |
| **Route Delay ($t_{\text{route}}$)** | 6.941 ns | 6.983 ns | 6.725 ns | **-3.11%** (-0.216 ns) | -0.258 ns (-3.69%) |
| **Logic Levels** | 9 | 9 | 9 | **0.00%** (9 levels) | 0 levels |
| **Total Power (SAIF)** | 0.069 W | 0.069 W | 0.069 W | **0.00%** (0.000 W) | 0.000 W |
| **Dynamic Power (SAIF)** | 0.001 W | 0.001 W | 0.001 W | **0.00%** (0.000 W) | 0.000 W |
| **Static Power** | 0.068 W | 0.068 W | 0.068 W | **0.00%** (0.000 W) | 0.000 W |
| **Power Confidence** | High (69% match) | High (75% match) | High (69% match) | High | High |
| **Routing Status** | 100% Routed (0 errors) | 100% Routed (0 errors) | 100% Routed (0 errors) | Valid | Valid |

### Key Methodological Insights
1. **Constant Key Optimization**: In `c432_g8_top`, the key memory `gl_key2` drives static constants (`16'b1100_1100_1100_1100`). Vivado's logic synthesis automatically optimizes the gate functions against these constant inputs, reducing the required LUT count from 68 (open) down to 59 (top), resulting in an area overhead of only **+5.36%** over the original baseline.
2. **Interconnect Dominance**: Logic delay across all variants is exactly $1.116\text{ ns}$ (14% of total delay), while routing delay accounts for $\sim 86\%$ of datapath delay. Slight variations in placement and routing yield a net delay reduction (-2.68%) in `c432_g8_top` without changing the logic level count (9 levels).
3. **Power Stability**: On the Artix-7 fabric, leakage/static power dominates ($\sim 98.5\%$). The dynamic power contribution of 8 locked gates toggling at 100 MHz is below the milliwatt measurement granularity of Vivado's power model.

---

## 8. Extension to Task H (Full Benchmark Matrix)

The methodology demonstrated in Task G is directly applicable to the full 27-design matrix in Task H:
- Run IDs: `task_h_activity` and `task_h_vivado`.
- Script invocation: `python scripts/vivado_matrix.py --run-id <id> --jobs 1 --saif-dir results/vivado_activity/<act_id>`.
- Metric collection: `python scripts/collect_vivado.py --run-id <id>`.
- Automated checks: Route completion, zero DRC errors, and High confidence SAIF power annotation.
