# Task C Technical Report — C17 Benchmark Functional Verification & Cross-Simulator Regression

**Project:** GateLock: Input-Dependent Key-Based Locked Gates for SAT-Resistant Logic Locking  
**Task:** Task C — C17 Benchmark Functional Verification and Cross-Simulator Regression  
**Date:** 27 November 2026  
**Status:** FULLY VERIFIED (100% PASS on both Vivado XSim 2023.2 and Icarus Verilog 14.0)

---

## 1. Executive Summary

Task C performed functional verification and cross-simulator regression of the ISCAS-85 C17 benchmark implementation under the GateLock architecture. 

All six canonical source files (original benchmark, open locked core, activated integrated top, locked NAND gate, combined key memory, and testbench) were inspected and verified against the functional specification of the reference research paper.

Simulations were executed from fresh, isolated build directories using:
1. **AMD Vivado XSim 2023.2**
2. **OSS CAD Suite Icarus Verilog 14.0**

Both simulators completed compilation, elaboration, and simulation with exit code 0. Across all 32 primary input combinations, the activated GateLock circuit (`c17_gatelock_top`) matched the original golden circuit (`c17_orig`) with **zero vector or bit mismatches**. In addition, exhaustive fixed-key evaluation confirmed that no single fixed key unlocks the circuit globally (maximum matching vector count is 15/32, well below 32/32), and intentional key-memory corruption caused 26/32 vector corruptions (81.25%). Both simulators reached the final `PASS tb_c17_gatelock` marker at 512 ns without any assertion failures.

---

## 2. Hardware Architecture & Reference Paper Compliance

### 2.1 C17 Baseline Architecture
- **Inputs:** 5 primary inputs ($n_1, n_2, n_3, n_6, n_7$).
- **Outputs:** 2 primary outputs ($n_{22}, n_{23}$).
- **Gates:** 6 two-input NAND gates ($G_{10}, G_{11}, G_{16}, G_{19}, G_{22}, G_{23}$).
  - $G_{10} = \overline{n_1 \land n_3}$
  - $G_{11} = \overline{n_3 \land n_6}$
  - $G_{16} = \overline{n_2 \land G_{11}}$
  - $G_{19} = \overline{G_{11} \land n_7}$
  - $n_{22} = \overline{G_{10} \land G_{16}}$
  - $n_{23} = \overline{G_{16} \land G_{19}}$

### 2.2 GateLock Locking Implementation
- **Selected Gates:** $G_{10}$ and $G_{16}$ are replaced with GateLock `locked_nand` gates.
  - $G_{10}$: Input $A = n_1$, Input $B = n_3$, Key bits = $\{k10_1, k10_2\}$.
  - $G_{16}$: Input $A = n_2$, Input $B = G_{11}$, Key bits = $\{k16_1, k16_2\}$.
- **Locked NAND Boolean Equation:**
  $$Y_2 = (\overline{K_1} \land \overline{A}) \lor (\overline{K_1} \land B) \lor (K_2 \land A \land \overline{B})$$
  - When $A = 0$: Key $K_1 K_2 = 00$ activates valid NAND operation.
  - When $A = 1$: Key $K_1 K_2 = 11$ activates valid NAND operation.
- **Combined Key Memory (`key_mem`):**
  - Addressed by $\{n_1, n_2\}$ (primary inputs driving $A$ for $G_{10}$ and $G_{16}$).
  - Decodes 4 key bits $\{k10_1, k10_2, k16_1, k16_2\}$.
  - Programming matrix:
    - $\{n_1, n_2\} = 00 \implies \{00, 00\} = 4'b0000$ (Row 0)
    - $\{n_1, n_2\} = 01 \implies \{00, 11\} = 4'b0011$ (Row 1)
    - $\{n_1, n_2\} = 10 \implies \{11, 00\} = 4'b1100$ (Row 2)
    - $\{n_1, n_2\} = 11 \implies \{11, 11\} = 4'b1111$ (Row 3)
  - `INIT` vector: `16'hFC30` ($\text{Row}_3=F, \text{Row}_2=C, \text{Row}_1=3, \text{Row}_0=0$).

The implemented hardware perfectly complies with Section II and Figure 2 of the base research paper.

---

## 3. Vivado XSim 2023.2 Execution

- **Build Directory:** `GateLock_Base_Paper/results/task_c_c17/build_xsim`
- **Environment:** `C:\Users\thali\Vivado\2023.2\settings64.bat`
- **Commands Executed:**
  ```cmd
  call xvlog -sv -prj tb_c17.prj -log xvlog.log
  call xelab -debug typical -relax -L xil_defaultlib xil_defaultlib.tb_c17_gatelock -snapshot tb_c17_snap -timescale 1ns/1ps -log xelab.log
  call xsim tb_c17_snap -runall -log xsim.log
  ```
- **Exit Codes:**
  - `xvlog`: `0`
  - `xelab`: `0`
  - `xsim`: `0`
  - Overall Process: `0`
- **Simulation Runtime:** 512 ns ($finish called at 512 ns)
- **Warnings / Errors:** 0 Errors, 0 Warnings
- **Generated Waveform Files:**
  - `c17.vcd`: 48,200 bytes
  - `tb_c17_snap.wdb`: 16,566 bytes

### Complete XSim Execution Log (`xsim.log` extract):
```text
source xsim.dir/tb_c17_snap/xsim_script.tcl
# xsim {tb_c17_snap} -autoloadwcfg -runall
Time resolution is 1 ps
run -all
C17_INPUT,00000,00,00,11
C17_INPUT,00001,01,01,11
C17_INPUT,00010,00,00,11
C17_INPUT,00011,01,01,11
C17_INPUT,00100,00,00,11
C17_INPUT,00101,01,01,11
C17_INPUT,00110,00,00,11
C17_INPUT,00111,00,00,11
C17_INPUT,01000,11,11,10
C17_INPUT,01001,11,11,11
C17_INPUT,01010,11,11,10
C17_INPUT,01011,11,11,11
C17_INPUT,01100,11,11,10
C17_INPUT,01101,11,11,11
C17_INPUT,01110,00,00,11
C17_INPUT,01111,00,00,11
C17_INPUT,10000,00,00,11
C17_INPUT,10001,01,01,11
C17_INPUT,10010,00,00,11
C17_INPUT,10011,01,01,11
C17_INPUT,10100,10,10,11
C17_INPUT,10101,11,11,11
C17_INPUT,10110,10,10,11
C17_INPUT,10111,10,10,11
C17_INPUT,11000,11,11,10
C17_INPUT,11001,11,11,11
C17_INPUT,11010,11,11,10
C17_INPUT,11011,11,11,11
C17_INPUT,11100,11,11,00
C17_INPUT,11101,11,11,01
C17_INPUT,11110,10,10,11
C17_INPUT,11111,10,10,11
C17_FIXED,0000,10,32
C17_FIXED,0001,12,32
C17_FIXED,0010,13,32
C17_FIXED,0011,15,32
C17_FIXED,0100,12,32
C17_FIXED,0101,14,32
C17_FIXED,0110,13,32
C17_FIXED,0111,15,32
C17_FIXED,1000,10,32
C17_FIXED,1001,12,32
C17_FIXED,1010,13,32
C17_FIXED,1011,15,32
C17_FIXED,1100,12,32
C17_FIXED,1101,14,32
C17_FIXED,1110,13,32
C17_FIXED,1111,15,32
C17_BAD,26,32
PASS tb_c17_gatelock
$finish called at time : 512 ns : File "C:/HST/GateLock_Antigravity/GateLock_Base_Paper/verification/tb/tb_c17_gatelock.sv" Line 44
exit
INFO: [Common 17-206] Exiting xsim at Fri Nov 27 17:42:08 2026...
```

---

## 4. Independent Icarus Verilog 14.0 Execution

- **Build Directory:** `GateLock_Base_Paper/results/task_c_c17/build_iverilog`
- **Environment:** `C:\VLSI_Tools\oss-cad-suite\environment.bat`
- **Commands Executed:**
  ```cmd
  iverilog -g2012 -s tb_c17_gatelock -o tb_c17.vvp -c files.f
  vvp tb_c17.vvp
  ```
- **Exit Codes:**
  - `iverilog`: `0`
  - `vvp`: `0`
  - Overall Process: `0`
- **Simulation Runtime:** 512 ns ($finish called at 512000 ps)
- **Warnings / Errors:** 0 Errors, 0 Warnings
- **Generated Waveform File:**
  - `c17.vcd`: 48,106 bytes

### Complete Icarus Execution Log (`vvp.log` extract):
```text
VCD info: dumpfile c17.vcd opened for output.
C17_INPUT,00000,00,00,11
C17_INPUT,00001,01,01,11
C17_INPUT,00010,00,00,11
C17_INPUT,00011,01,01,11
C17_INPUT,00100,00,00,11
C17_INPUT,00101,01,01,11
C17_INPUT,00110,00,00,11
C17_INPUT,00111,00,00,11
C17_INPUT,01000,11,11,10
C17_INPUT,01001,11,11,11
C17_INPUT,01010,11,11,10
C17_INPUT,01011,11,11,11
C17_INPUT,01100,11,11,10
C17_INPUT,01101,11,11,11
C17_INPUT,01110,00,00,11
C17_INPUT,01111,00,00,11
C17_INPUT,10000,00,00,11
C17_INPUT,10001,01,01,11
C17_INPUT,10010,00,00,11
C17_INPUT,10011,01,01,11
C17_INPUT,10100,10,10,11
C17_INPUT,10101,11,11,11
C17_INPUT,10110,10,10,11
C17_INPUT,10111,10,10,11
C17_INPUT,11000,11,11,10
C17_INPUT,11001,11,11,11
C17_INPUT,11010,11,11,10
C17_INPUT,11011,11,11,11
C17_INPUT,11100,11,11,00
C17_INPUT,11101,11,11,01
C17_INPUT,11110,10,10,11
C17_INPUT,11111,10,10,11
C17_FIXED,0000,10,32
C17_FIXED,0001,12,32
C17_FIXED,0010,13,32
C17_FIXED,0011,15,32
C17_FIXED,0100,12,32
C17_FIXED,0101,14,32
C17_FIXED,0110,13,32
C17_FIXED,0111,15,32
C17_FIXED,1000,10,32
C17_FIXED,1001,12,32
C17_FIXED,1010,13,32
C17_FIXED,1011,15,32
C17_FIXED,1100,12,32
C17_FIXED,1101,14,32
C17_FIXED,1110,13,32
C17_FIXED,1111,15,32
C17_BAD,26,32
PASS tb_c17_gatelock
C:\HST\GateLock_Antigravity\GateLock_Base_Paper\verification\tb\tb_c17_gatelock.sv:44: $finish called at 512000 (1ps)
```

---

## 5. Functional Verification Summary

| Verification Item | Tested Signals / Conditions | Checked Property | XSim Status | Icarus Status |
|---|---|---|---|---|
| **Original Reference Equivalence** | `golden` vs `ref_outputs(x)` | Behavioral model matches structural C17 reference across all 32 inputs | **PASS (32/32)** | **PASS (32/32)** |
| **Correct Activation Equivalence** | `active` vs `golden` | `c17_gatelock_top` matches `c17_orig` across all 32 inputs | **PASS (32/32)** | **PASS (32/32)** |
| **Unknown Value Checks** | `^opened`, `^swapped` | No X or Z values present on outputs for any input vector | **PASS (0 X/Z)** | **PASS (0 X/Z)** |
| **Fixed Key Non-Equivalence** | `opened` vs `golden` across keys $0..15$ | No single fixed key matches across all 32 inputs ($\max = 15/32$) | **PASS** | **PASS** |
| **Key Memory Corruption** | `swapped` (`INIT=16'h03cf`) | Misconfigured memory corrupts 26 out of 32 functional vectors (81.25%) | **PASS (26/32)** | **PASS (26/32)** |
| **Simulation Termination** | Final assertion | Reaches `PASS tb_c17_gatelock` at 512 ns without fatal assertions | **PASS** | **PASS** |

---

## 6. Source Integrity Report

SHA-256 hashes were recorded before and after execution:

| Source File | Pre-Execution SHA-256 | Post-Execution SHA-256 | Status |
|---|---|---|---|
| `rtl/c17/c17_orig.sv` | `45ca43c0309e95009835032d10ec968addf2bc1bde1123a103ccdeb2ed519cfe` | `45ca43c0309e95009835032d10ec968addf2bc1bde1123a103ccdeb2ed519cfe` | **UNCHANGED** |
| `rtl/c17/c17_locked.sv` | `88f91590f775daa8027dba94551e67227bf7ae7e45952432773ba541278f0c43` | `88f91590f775daa8027dba94551e67227bf7ae7e45952432773ba541278f0c43` | **UNCHANGED** |
| `rtl/c17/c17_gatelock_top.sv` | `447a8f08ab8c0a7c1d88064b43be407b621c6a471f9eb2b6267f88be45955a4a` | `447a8f08ab8c0a7c1d88064b43be407b621c6a471f9eb2b6267f88be45955a4a` | **UNCHANGED** |
| `rtl/gates/locked_nand.sv` | `082b6bc027b8ee0bf9a1d0cecb4cb6373f2065ceb69b902ee0159a66155beb75` | `082b6bc027b8ee0bf9a1d0cecb4cb6373f2065ceb69b902ee0159a66155beb75` | **UNCHANGED** |
| `rtl/memory/key_mem.sv` | `7d79a3c0987c85f0d0d54d1522520307e3a8ff9af9e5f1277d6968e7678e2756` | `7d79a3c0987c85f0d0d54d1522520307e3a8ff9af9e5f1277d6968e7678e2756` | **UNCHANGED** |
| `verification/tb/tb_c17_gatelock.sv` | `b69a0c3ad6ac94f51a3de91d380bb59c195e167f67abef27f0c00aa6e11f6568` | `b69a0c3ad6ac94f51a3de91d380bb59c195e167f67abef27f0c00aa6e11f6568` | **UNCHANGED** |
| `verification/tb/tb_small.sv` | `d2e65ed49c731bf1df20e74df08b8adc1173345b00a4d42c87b14db4085a9c68` | `d2e65ed49c731bf1df20e74df08b8adc1173345b00a4d42c87b14db4085a9c68` | **UNCHANGED (Task B preserved)** |

---

## 7. Vivado GUI Reproduction Instructions

### 7.1 RTL Schematic Reproduction
1. Open Vivado 2023.2:
   ```cmd
   call "C:\Users\thali\Vivado\2023.2\settings64.bat"
   vivado
   ```
2. In the Tcl Console, create an in-memory project or OOC session:
   ```tcl
   create_project -in_memory -part xc7a35tcpg236-1
   read_verilog -sv {
       C:/HST/GateLock_Antigravity/GateLock_Base_Paper/rtl/gates/locked_nand.sv
       C:/HST/GateLock_Antigravity/GateLock_Base_Paper/rtl/memory/key_mem.sv
       C:/HST/GateLock_Antigravity/GateLock_Base_Paper/rtl/c17/c17_orig.sv
       C:/HST/GateLock_Antigravity/GateLock_Base_Paper/rtl/c17/c17_locked.sv
       C:/HST/GateLock_Antigravity/GateLock_Base_Paper/rtl/c17/c17_gatelock_top.sv
   }
   ```
3. Synthesize/Elaborate the Activated Top:
   ```tcl
   synth_design -top c17_gatelock_top -part xc7a35tcpg236-1 -mode out_of_context
   start_gui
   show_schematic [get_cells]
   ```
4. **Schematic Hierarchy Observed:**
   - Top-level `c17_gatelock_top` contains `u_mem` (`key_mem`) and `u_c17` (`c17_locked`).
   - `u_mem` accepts primary inputs $n_1, n_2$ and routes key bits $k10_1, k10_2, k16_1, k16_2$ internally.
   - `u_c17` instantiates two `locked_nand` instances (`u_g10` and `u_g16`) alongside unlocked gates.

### 7.2 Interactive Waveform Reproduction
1. Launch simulation top `tb_c17_gatelock`:
   ```tcl
   set_property top tb_c17_gatelock [get_filesets sim_1]
   launch_simulation
   ```
2. Or open the generated static waveform database (`.wdb`):
   ```tcl
   open_wave_database C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_c_c17/build_xsim/tb_c17_snap.wdb
   ```
3. Key signals to observe:
   - Primary inputs: `tb_c17_gatelock/x[4:0]` ($n_1, n_2, n_3, n_6, n_7$)
   - Original reference output: `tb_c17_gatelock/golden[1:0]` ($n_{22}, n_{23}$)
   - Activated output: `tb_c17_gatelock/active[1:0]` ($n_{22}, n_{23}$)
   - Key memory dynamic keys: `tb_c17_gatelock/correct/k10_1`, `k10_2`, `k16_1`, `k16_2`
   - Misconfigured output: `tb_c17_gatelock/swapped[1:0]`
4. Note that `active` matches `golden` at every step from $t = 0\text{ ns}$ to $t = 512\text{ ns}$.
