# Task G Consolidated Corrections and Technical Audit Reconciliation

- **Reference Task**: TASK G — Controlled FPGA Synthesis, Implementation, and PPA Measurement Pilot
- **Auditing Milestone**: TASK H, Phase 1 Consolidated Corrections
- **Date**: 2026-11-29
- **Project**: GateLock Hardware Security Architecture

---

## 1. Architectural Documentation Corrections

### 1.1 Canonical Hardware Inspection (`c432_g8_top.sv` & `gl_key2.sv`)
An independent technical audit of `rtl/memory/gl_key2.sv` and `generated/c432/g08/c432_g8_top.sv` reveals the following exact architectural properties:
- **Locked Gate Count**: 8 locked gates (e.g., `locked_nand`, `locked_nor`).
- **Distributed Memory Instances**: 8 distinct `gl_key2` lookup-table instances (`mem_0` through `mem_7`).
- **Logical Initialization Bits Per Instance**: 4 bits defined by parameter `INIT = 4'b1100`.
- **Total Logical Memory Capacity**: $8 \times 4 = \mathbf{32\text{ bits}}$ across the 8 instances (parameterized at top level via `parameter [31:0] INITS = {8{4'b1100}}`).
- **Internal Key-Signal Bits**: 16 internal interconnect wires (`wire [15:0] key;`), where each gate receives two key bits (`k1`, `k2`).
- **External Key Inputs**: Exactly **0** external key pins in the activated top (primary I/O is identical to the baseline circuit: 36 inputs `data_i[35:0]` and 7 outputs `data_o[6:0]`).

### 1.2 Input-Dependent Dynamic Key Generation
The key memory architecture is fundamentally **input-dependent**, not static:
```systemverilog
// From rtl/memory/gl_key2.sv:
module gl_key2 #(parameter [3:0] INIT = 4'b1100) (
    input  wire a,
    output wire k1,
    output wire k2
);
    wire [1:0] row = a ? INIT[3:2] : INIT[1:0];
    assign k1 = row[1];
    assign k2 = row[0];
endmodule
```
- Each memory instance `mem_i` takes the controlling gate's primary input signal `a` as its address line.
- For canonical programming `INIT = 4'b1100`:
  - When input $a = 0$, the addressed row is `INIT[1:0] = 2'b00`, outputting key bits $k_1 = 0, k_2 = 0$.
  - When input $a = 1$, the addressed row is `INIT[3:2] = 2'b11`, outputting key bits $k_1 = 1, k_2 = 1$.
- **Correction Applied**: Earlier documentation erroneously described the memory as a "fixed 16-bit activation key" or having "16 bits of memory capacity." This is corrected: the memory contains **32 logical initialization bits**, providing **dynamic, input-dependent key generation** over 16 internal interconnect wires.

### 1.3 Physical Nature of FPGA Synthesis Optimization
When synthesized on the AMD Artix-7 FPGA (`xc7a35tcpg236-1`):
- The parameter `INITS` is a compile-time constant. Consequently, Vivado's logic synthesis treats `k1 = a` and `k2 = a` as simple combinational functions and absorbs them directly into the surrounding Look-Up Tables (LUTs).
- **Physical Boundary Disclaimer**: The FPGA netlist does **not** instantiate physically protected non-volatile memristors, RRAM crossbars, or flash memory cells. The synthesis results reflect FPGA LUT logic absorption of initialized truth tables.

---

## 2. Timing-Path Identifier Reconciliation

Direct inspection of raw timing reports in `results/vivado/task_g_pilot/` resolves all previous discrepancies between Markdown summaries and raw report data:

| Design Variant | Checkpoint Stage | Critical Path Source | Critical Path Destination | Data Path Delay ($t_{\text{pd}}$) | Slack ($T_{\text{budget}} - t_{\text{pd}}$) | Logic Levels | Status |
|---|---|---|---|:---:|:---:|:---:|:---:|
| `c432_orig` | Synthesized (`synth`) | `data_i[7]` | `data_o[3]` | 9.100 ns | -1.125 ns | 9 | VIOLATED |
| `c432_orig` | Routed (`route`) | `data_i[7]` | `data_o[3]` | 8.057 ns | -0.082 ns | 9 | VIOLATED |
| `c432_g8_open` | Synthesized (`synth`) | `data_i[31]` | `data_o[3]` | 9.061 ns | -1.086 ns | 9 | VIOLATED |
| `c432_g8_open` | Routed (`route`) | `data_i[31]` | `data_o[3]` | 8.099 ns | -0.124 ns | 9 | VIOLATED |
| `c432_g8_open` (Key) | Synthesized (`synth`) | **`key_i[2]`** | `data_o[5]` | 8.824 ns | -0.849 ns | 9 | VIOLATED |
| `c432_g8_open` (Key) | Routed (`route`) | **`key_i[2]`** | `data_o[3]` | **8.031 ns** | -0.056 ns | 9 | VIOLATED |
| `c432_g8_top` | Synthesized (`synth`) | `data_i[7]` | `data_o[3]` | 9.101 ns | -1.126 ns | 9 | VIOLATED |
| `c432_g8_top` | Routed (`route`) | `data_i[7]` | `data_o[5]` | 7.841 ns | +0.134 ns | 9 | **MET** |

- **Reconciliation Note**: In `c432_g8_open`, the routed critical key path originates at **`key_i[2]`** (delay = 8.031 ns). An earlier draft mistakenly cited `key_i[10]`. All raw CSV tables and reports now accurately reflect `key_i[2]`.

---

## 3. OOC Timing Limitations and Boundary-Dependence Investigation

### 3.1 Root Cause of `Route 35-198` Warnings
In out-of-context synthesis (`synth_design -mode out_of_context`), benchmark circuits are synthesized without pin-package assignments or I/O pads. Consequently, Vivado emits warnings:
```
WARNING: [Route 35-198] Port "data_i[7]" does not have an associated HD.PARTPIN_LOCS,
which will prevent the partial routing of the signal "data_i[7]". Without this partial route,
timing analysis to/from this port will not be accurate...
```
Because the router does not place physical boundary pin coordinates, the routing delay from the logical port to the first internal logic element is approximated rather than physically routed to an I/O pad.

### 3.2 Feasibility Study: Registered Wrapper (`registered_pilot`)
To assess the feasibility of boundary-independent timing, the three C432 pilot designs were tested using registered wrappers (`launch_q_reg` on inputs, `data_o_reg` on outputs, clocked at 10.0 ns by `SYS`):

| Design Variant | Registered Top | Internal Path | Register Delay ($t_{\text{reg}}$) | Setup Slack | Timing Closure |
|---|---|---|:---:|:---:|:---:|
| `c432_orig` | `c432_orig_registered` | `launch_q_reg[1]/C` $\to$ `data_o_reg[5]/D` | 8.522 ns | +1.425 ns | **MET** |
| `c432_g8_open` | `c432_g8_open_registered` | `launch_q_reg[1]/C` $\to$ `data_o_reg[5]/D` | 8.994 ns | +0.667 ns | **MET** |
| `c432_g8_open` (Key) | `c432_g8_open_registered` | `key_q_reg[2]/C` $\to$ `data_o_reg[5]/D` | 8.113 ns | +1.548 ns | **MET** |
| `c432_g8_top` | `c432_g8_top_registered` | `launch_q_reg[11]/C` $\to$ `data_o_reg[5]/D` | 9.165 ns | +0.782 ns | **MET** |

### 3.3 Methodological Decision for Task H
1. **Registered Trade-Off**: While registered wrappers eliminate boundary routing ambiguity, they introduce 43 to 59 external flip-flops that alter slice utilization and packing density.
2. **Canonical Decision**: Core-only out-of-context characterization is maintained as the primary evaluation methodology across all 27 benchmarks to measure intrinsic combinational area without wrapper overheads.
3. **Explicit Disclosure**: All combinational timing results in Task H are explicitly labeled as **preliminary boundary-dependent estimates** rather than physical timing signoff.
4. **$F_{\max}$ Policy**: As purely combinational circuits possess no clock, $F_{\max}$ is omitted in all reporting.

---

## 4. Switching-Activity Diagnostic Correction

In `vivado/tcl/run_core.tcl`, line 52 previously executed:
```tcl
report_switching_activity -file [file join $dir switching_activity.rpt]
```
This triggered `Vivado 12-1004: Please provide a list of objects`.
- **Correction Applied**: Updated invocation to specify hierarchical nets:
  ```tcl
  report_switching_activity -file [file join $dir switching_activity.rpt] [get_nets -hier]
  ```
- **Validation**: Switching activity reports now generate successfully without errors.
- **SAIF Integrity**: The primary power estimation flow relies on `read_saif -strip_path power_tb/dut <top>.saif`, which continues to achieve **High** confidence ratings ($69\%\text{--}75\%$ net hierarchy match) across all designs.

---

## 5. Source-Integrity Audit Correction

In Task G, the file `generated/c432/g08/gates.json` was listed as `MISSING`.
- **Audit Finding**: Inspection of `generated/c432/g08/` revealed that the canonical gate selection manifest is named **`selection.json`**, not `gates.json`.
- **Integrity Check**:
  - File: `generated/c432/g08/selection.json`
  - SHA-256: `a93b48f760da6e22f28189679f041ff91e0a294fc6b63ca52f1b4a8e63fb2cbb`
  - Verification: Confirms 8 replaced gates, 16 external key bits, and 32 logical memory bits.
- **Rule Adherence**: The file was not regenerated or recreated; the manifest reference was corrected to point to the canonical existing artifact.

---

## 6. Standardized Engineering Terminology

To adhere strictly to professional VLSI reporting standards:
1. **"Post-route FPGA implementation"** is used instead of "routed silicon".
2. **"Estimated power"** is used instead of "physically measured power".
3. **"No observable power difference at available precision"** is used instead of "zero power overhead".
4. **"N/A"** is used for percentage overheads whenever the baseline value is zero (e.g., flip-flops or BRAMs).
5. Successful placement and routing is strictly distinguished from timing closure against the 8.0 ns budget.
