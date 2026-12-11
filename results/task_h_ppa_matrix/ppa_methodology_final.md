# Canonical GateLock PPA Measurement Methodology (Task H Final)

- **Target Architecture**: AMD Artix-7 FPGA (`xc7a35tcpg236-1`, CSG236, speed grade -1)
- **Toolchain**: AMD Vivado Design Suite v2023.2 (64-bit Build 4029153)
- **Scope**: Complete 27-Design Benchmark Matrix (C432, C880, C1908 across G0, G8, G16, G32, G64)
- **Status**: Canonical Methodological Baseline for Project Closure

---

## 1. Overview and Evaluation Objectives

This document establishes the finalized Power, Performance, and Area (PPA) evaluation methodology applied across all 27 hardware configurations of the GateLock architecture. The objective is to evaluate the physical hardware implementation overhead of replacing original logic gates with in-memory locked gates across varying security tiers ($G \in \{8, 16, 32, 64\}$) on modern FPGA fabric.

The matrix comprises 9 hardware designs per benchmark:
1. **Original Baseline Netlist** ($G=0$): Pure combinational core.
2. **Open Locked Hardware** ($G \in \{8, 16, 32, 64\}$): $G$ locked gates with external key pins (`key_i[2G-1:0]`).
3. **Activated GateLock Top** ($G \in \{8, 16, 32, 64\}$): Integrated hardware with $G$ distributed `gl_key2` lookup memory instances, $4G$ initialization bits, $2G$ internal key wires, and identical primary I/O to baseline.

---

## 2. FPGA Toolchain and Implementation Strategy

### 2.1 Toolchain & Environment
- **Vivado Version**: AMD Vivado 2023.2 (64-bit).
- **Initialization**: Initialized in an isolated process via `C:\Users\thali\Vivado\2023.2\settings64.bat`.
- **Parallelism**: Locked to 2 worker threads per process (`general.maxThreads 2`) with 2 concurrent process jobs (`--jobs 2`) to ensure deterministic placement and avoid memory exhaustion.
- **Operating Conditions**: Commercial grade, typical silicon process, default thermal settings ($T_{\text{ambient}} = 25.0^\circ\text{C}$, $T_j = 25.3^\circ\text{C}$, $\theta_{JA} = 5.0^\circ\text{C/W}$).

### 2.2 Out-of-Context (OOC) Synthesis
All designs are evaluated using Out-of-Context synthesis:
```tcl
synth_design -mode out_of_context -top $top -part $part
```
- **Rationale**: Prevents artificial pin-placement congestion and I/O buffer insertion overheads, isolating the intrinsic logic resources required by the core circuit.
- **Boundary Routing Disclaimer**: In OOC mode, ports lack physical package pin assignments, resulting in `Route 35-198` warnings. All combinational datapath delays are strictly characterized as **preliminary boundary-dependent estimates** rather than physical timing signoff.

---

## 3. Timing Performance Characterization

### 3.1 Combinational Circuit Timing Principles
The ISCAS'85 benchmarks (C432, C880, C1908) are pure combinational circuits with zero internal sequential elements. Consequently:
- **$F_{\max}$ is Undefined**: Combinational circuits do not have register-to-register paths, clock-to-q delays, or flip-flop setup times. Reporting an operating clock frequency for an unclocked core is physically invalid.
- **Datapath Delay Metric**: Performance is characterized by the **worst combinational datapath delay** ($t_{\text{pd}}$) from primary inputs to primary outputs:
  $$t_{\text{pd}} = t_{\text{logic}} + t_{\text{route}}$$
- Logic delay ($t_{\text{logic}}$) and routing delay ($t_{\text{route}}$) are extracted directly from Vivado static timing analysis reports (`timing_data.rpt`).

### 3.2 Virtual Clock Timing Budget
Timing constraints are defined in `vivado/constraints/core.xdc` using a virtual clock:
```tcl
set gatelock_period_ns 10.0
create_clock -name IO_VIRTUAL -period $gatelock_period_ns
set_input_delay -clock IO_VIRTUAL -max [expr {$gatelock_period_ns * 0.1}] [all_inputs]
set_input_delay -clock IO_VIRTUAL -min 0.0 [all_inputs]
set_output_delay -clock IO_VIRTUAL -max [expr {$gatelock_period_ns * 0.1}] [all_outputs]
set_output_delay -clock IO_VIRTUAL -min 0.0 [all_outputs]
```
- **Virtual Clock Period**: $T_{\text{virtual}} = 10.0\text{ ns}$ (100 MHz reference).
- **Input / Output Delay Budget**: $1.0\text{ ns} + 1.0\text{ ns} = 2.0\text{ ns}$ (20% of period).
- **Internal Datapath Target**: $T_{\text{budget}} = 10.0 - 2.0 = \mathbf{8.0\text{ ns}}$.
- **Timing Closure Status**: A path meets timing if $t_{\text{pd}} \le 8.0\text{ ns}$ (positive slack); it is violated if $t_{\text{pd}} > 8.0\text{ ns}$ (negative slack).

---

## 4. Power Estimation Methodology

### 4.1 Switching Activity Annotation (SAIF)
1. **Workload Stimulus**: 20,000 pseudo-random functional vectors per benchmark executed over $200.0\text{ }\mu\text{s}$ at $10.0\text{ ns}$ step intervals in Vivado XSim.
2. **Activity Annotation**: SAIF files are imported post-synthesis and post-routing:
   ```tcl
   read_saif -strip_path power_tb/dut <top>.saif
   report_power -file power.rpt
   ```
3. **Coverage & Confidence**: All 27 designs achieve a **High** confidence rating, with $68\%\text{--}75\%$ net hierarchy matching.
4. **Artix-7 Power Floor**: The quiescent static power of the `xc7a35t` fabric is $\sim 68\text{--}69\text{ mW}$. Dynamic power for small combinational circuits ($\le 250$ LUTs) at 100 MHz is $1\text{--}3\text{ mW}$.
5. **CAD Precision Limitation**: When differences fall below the 1 mW reporting precision, reports state **"no observable power difference at available CAD precision"** rather than claiming physically zero overhead.

---

## 5. Area and Resource Utilization Metrics

Area is characterized at both synthesized (`synth`) and routed (`route`) checkpoints:
- **Slice LUTs**: Total Look-Up Tables utilized in the implemented netlist.
- **LUT as Logic**: Pure combinational functions.
- **Occupied Slices**: Physical slices containing active LUTs.
- **Slice Registers (FFs)**: Storage elements (0 in core combinational benchmarks).
- **Primitive Histograms**: Breakdown of `LUT2`, `LUT3`, `LUT4`, `LUT5`, `LUT6`.
- **FPGA vs. ASIC Area**: Modern FPGAs pack logic into 6-input LUTs. GateLock replaces 2-input gates with 4-input locked structures. On an FPGA, multiple 2-input gates often share a single 6-LUT, meaning FPGA LUT overheads do not scale identically to ASIC standard-cell transistor counts.

---

## 6. Overhead Calculation Formulations

Relative overhead percentages are computed against the original baseline ($G=0$) or between configurations:
$$\text{Overhead (\%)} = 100 \times \frac{\text{Metric}_{\text{test}} - \text{Metric}_{\text{baseline}}}{\text{Metric}_{\text{baseline}}}$$

Three comparative axes are reported:
1. **Open vs. Original**: Overhead introduced by locked gate structures alone without key storage.
2. **Activated vs. Original**: End-to-end overhead of the integrated security solution.
3. **Activated vs. Open**: Impact of internalizing the distributed key memory.

When the baseline metric is zero (e.g., flip-flops or BRAMs), percentage overhead is marked **N/A** and the absolute delta is reported.
