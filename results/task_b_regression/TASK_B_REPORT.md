# Task B Technical Report — Minimal Testbench Correction & Independent Regression

**Project:** GateLock (HST BTech Academic Project)  
**Task:** Task B — Minimal Testbench Correction and Independent Functional Regression  
**Date:** 27 November 2026  
**Status:** SUCCESSFUL REGRESSION (PASS on both XSim 2023.2 and Icarus Verilog 14.0)

---

## 1. Executive Summary

In Task B, the single authorized testbench modification was applied to `GateLock_Base_Paper/verification/tb/tb_small.sv`. Prior to the modification, a full baseline backup and SHA-256 integrity snapshot were recorded for all 12 canonical hardware RTL files and the original testbench.

Following the minimal 6-character formatting adjustment (`dip[1:0]` -> `dip` in `$display`), independent compilations, elaborations, and simulations were executed in fresh, isolated build directories for both:
1. **AMD Vivado XSim 2023.2**
2. **OSS CAD Suite Icarus Verilog 14.0**

Both simulators successfully completed all functional checks (truth tables, fixed-gate suppression, IDKLL activation, combined key memory, and distributed key memory) and reached the final `PASS tb_small` marker without encountering any fatal assertion.

---

## 2. Exact Source Modification

### Authorized Source File:
`GateLock_Base_Paper/verification/tb/tb_small.sv` (Line 68)

### Unified Diff:
```diff
--- tb_small_orig.sv
+++ tb_small.sv
@@ -65,7 +65,7 @@
         for (dip=1; dip<=3; dip=dip+1) begin
             for (integer k=0; k<4; k=k+1)
                 if (expected[4*k+dip][1] != plain[dip][1]) survivors[k]=0;
-            $display("TABLE_II,%02b,%04b",dip[1:0],survivors);
+            $display("TABLE_II,%02b,%04b",dip,survivors);
             if (survivors !== ((dip==1) ? 4'b0011 : (dip==2) ? 4'b0010 : 4'b0000))
                 $fatal(1,"Table II elimination discrepancy");
         end
```

No changes were made to verification algorithms, expected values, loop bounds, assertions, or acceptance thresholds.

---

## 3. Diagnostic Evidence and Analysis

### 3.1 Observed Simulator Behavior
- In the original `tb_small.sv`, `dip` was declared as `integer dip;` (32-bit signed integer).
- When line 68 executed `$display("TABLE_II,%02b,%04b", dip[1:0], survivors);`, Vivado XSim 2023.2 corrupted the upper bits `[31:2]` of `dip` to `x` (`32'bxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx01`).
- Consequently, array indexing `expected[4*k+dip]` and `plain[dip]` received an index with `x` bits, producing `6'bxxxxxx` and bit selects of `1'bx`.
- The comparison `(1'bx != 1'bx)` yielded `1'bx` (unknown), which Verilog `if` statements treat as false.
- `survivors[k] = 0;` never executed, leaving `survivors` at `4'b1111` and triggering the fatal assertion at 22 ns.
- In contrast, Icarus Verilog 14.0 correctly evaluated `dip[1:0]` on `integer` without variable corruption, passing the original testbench.

### 3.2 Evidence Supporting Proposed Workaround
- In format strings, `%02b` formats the argument into at least 2 binary digits.
- When `dip` is passed as a complete argument without bit-slicing (`$display("TABLE_II,%02b,%04b", dip, survivors);`), XSim 2023.2 outputs the lower 2 bits as `01`, `10`, `11` identical to the intended format, avoiding the simulator's part-select code generation issue.
- Under Icarus Verilog, passing `dip` formats the 32-bit integer representation (`TABLE_II,00000000000000000000000000000001,0011`), while functional evaluation of `survivors` proceeds identically (`0011` -> `0010` -> `0000`).

### 3.3 Hypotheses Regarding Internal Simulator Cause
- AMD Vivado 2023.2's static elaborator (`xelab`) / code generator appears to handle part-select operations on 32-bit 4-state `integer` constructs within system task argument lists by allocating temporary memory or in-place slicing that fails to preserve the unselected upper bits of the variable across loop iterations.
- This is a toolchain-specific handling issue rather than an officially confirmed vendor defect, as IEEE 1800-2017 allows part-selects on integer types.

---

## 4. Independent Regression Test Results

### 4.1 AMD Vivado XSim 2023.2
- **Build Directory:** `GateLock_Base_Paper/results/task_b_regression/build_xsim`
- **Environment:** `C:\Users\thali\Vivado\2023.2\settings64.bat`
- **Commands Executed:**
  ```cmd
  xvlog -sv -prj tb_small.prj -log xvlog.log
  xelab -debug typical -relax -L xil_defaultlib xil_defaultlib.tb_small -snapshot tb_small_snap -timescale 1ns/1ps -log xelab.log
  xsim tb_small_snap -runall -log xsim.log
  ```
- **Exit Codes:**
  - `xvlog`: `0`
  - `xelab`: `0`
  - `xsim`: `0`
- **Simulation Runtime:** 22 ns ($finish called at 22 ns)
- **Final Marker:** `PASS tb_small`
- **Waveforms Generated:**
  - VCD: `GateLock_Base_Paper/results/task_b_regression/build_xsim/small.vcd` (10,238 bytes)
  - WDB: `GateLock_Base_Paper/results/task_b_regression/build_xsim/tb_small_snap.wdb` (28,937 bytes)

### 4.2 Icarus Verilog 14.0
- **Build Directory:** `GateLock_Base_Paper/results/task_b_regression/build_iverilog`
- **Environment:** `C:\VLSI_Tools\oss-cad-suite\environment.bat`
- **Commands Executed:**
  ```cmd
  iverilog -g2012 -s tb_small -o tb_small.vvp -c files.f
  vvp tb_small.vvp
  ```
- **Exit Codes:**
  - `iverilog`: `0`
  - `vvp`: `0`
- **Simulation Runtime:** 22 ns ($finish called at 22000 ps)
- **Final Marker:** `PASS tb_small`
- **Waveforms Generated:**
  - VCD: `GateLock_Base_Paper/results/task_b_regression/build_iverilog/small.vcd` (7,600 bytes)

---

## 5. Functional Verification Summary

| Check Group | Target Elements | Expected Outcome | XSim 2023.2 Status | Icarus 14.0 Status |
|---|---|---|---|---|
| **IDKLL Reference** | `idkll_original` vs `plain[d][1]` | Exact functional match across 4 inputs | PASS | PASS |
| **IDKLL Activated** | `idkll_top` vs `gold` | Exact equivalence ($active \equiv gold$) across 4 inputs | PASS | PASS |
| **Locked Gate Truth Tables** | 6 gates $\times$ 4 keys $\times$ 4 inputs | All 96 output combinations match Table IV | PASS | PASS |
| **Fixed-Gate Suppression** | 6 gates $\times$ 4 keys | No gate constant under fixed key ($\le 3 \ne 4$) | PASS | PASS |
| **Combined Key Memory** | `key_mem` (C17) | 4 rows match $\{AB[1], AB[1], AB[0], AB[0]\}$ | PASS | PASS |
| **Distributed Key Memory** | 16 $\times$ `gl_key2` | 32 rows match parameterized LUT contents | PASS | PASS |
| **Table II Elimination** | DIP sequence $\{01, 10, 11\}$ | Survivors: $4'b0011 \to 4'b0010 \to 4'b0000$ | PASS | PASS |
| **Final Testbench Assertion** | `tb_small` | Reaches `PASS tb_small` at 22 ns | PASS | PASS |

---

## 6. Source Integrity Report

| File Path | Baseline SHA-256 | Post-Regression SHA-256 | Status |
|---|---|---|---|
| `rtl/gates/locked_and.sv` | `fe53a1bb4c498f975187cd1ba2c8d4da5d761518291056ee0a524dfd98b63eec` | `fe53a1bb4c498f975187cd1ba2c8d4da5d761518291056ee0a524dfd98b63eec` | UNCHANGED |
| `rtl/gates/locked_nand.sv` | `082b6bc027b8ee0bf9a1d0cecb4cb6373f2065ceb69b902ee0159a66155beb75` | `082b6bc027b8ee0bf9a1d0cecb4cb6373f2065ceb69b902ee0159a66155beb75` | UNCHANGED |
| `rtl/gates/locked_nor.sv` | `5b4375158e0df066c834e379b84096cc2c913516b7ceb51fab2f4b30f77e6d73` | `5b4375158e0df066c834e379b84096cc2c913516b7ceb51fab2f4b30f77e6d73` | UNCHANGED |
| `rtl/gates/locked_or.sv` | `fccc70f1f2a252d483bfeebd32f6a861de40d3e86134d8be2d6dc99bf0c2510d` | `fccc70f1f2a252d483bfeebd32f6a861de40d3e86134d8be2d6dc99bf0c2510d` | UNCHANGED |
| `rtl/gates/locked_xnor.sv` | `53e87e919bd157a87f39d11c90f07180b5754c223acde3a62a5bd94c47914f5d` | `53e87e919bd157a87f39d11c90f07180b5754c223acde3a62a5bd94c47914f5d` | UNCHANGED |
| `rtl/gates/locked_xor.sv` | `7d19a9264c91c60808e80dbfe18c0559930f3f5bd8eafd25c9f64f48c0e683fa` | `7d19a9264c91c60808e80dbfe18c0559930f3f5bd8eafd25c9f64f48c0e683fa` | UNCHANGED |
| `rtl/idkll_example/idkll_key_memory.sv` | `7f66d644dcb456e4307e1ffa4dd6637c4fcbf323de691efa82054355966c1ba8` | `7f66d644dcb456e4307e1ffa4dd6637c4fcbf323de691efa82054355966c1ba8` | UNCHANGED |
| `rtl/idkll_example/idkll_locked.sv` | `fd44e28599a56608f9967bad9d6959e71eca743721e3239d547d072624992056` | `fd44e28599a56608f9967bad9d6959e71eca743721e3239d547d072624992056` | UNCHANGED |
| `rtl/idkll_example/idkll_original.sv` | `dd972527905136e0f7f929ce34f2cfbad7583c9636bee45ba63ad69419cb6e2e` | `dd972527905136e0f7f929ce34f2cfbad7583c9636bee45ba63ad69419cb6e2e` | UNCHANGED |
| `rtl/idkll_example/idkll_top.sv` | `a5f681d9674982d494bec239ba4096c946cfd1006d7a7e6230b7f2013ae7473d` | `a5f681d9674982d494bec239ba4096c946cfd1006d7a7e6230b7f2013ae7473d` | UNCHANGED |
| `rtl/memory/gl_key2.sv` | `3e6649aff7ee310c52f76eb55a0595524e85d13ff5e131969508b2ede4802477` | `3e6649aff7ee310c52f76eb55a0595524e85d13ff5e131969508b2ede4802477` | UNCHANGED |
| `rtl/memory/key_mem.sv` | `7d79a3c0987c85f0d0d54d1522520307e3a8ff9af9e5f1277d6968e7678e2756` | `7d79a3c0987c85f0d0d54d1522520307e3a8ff9af9e5f1277d6968e7678e2756` | UNCHANGED |
| `verification/tb/tb_small.sv` | `7640fe902c72d2269dbd29131309b4f00187a3a0cd7f5b529f9aaef39c2b59ac` | `e99da8c9735a4d34a5d89855fb6615b3c5c56c244c4fae8fae8fe1bc89a81e9b` | MODIFIED (Authorized line 68) |

All benchmark manifests (`manifests/benchmarks.json`, `manifests/vivado.json`, `manifests/unit_import.json`) and original ISCAS benchmark netlists (`benchmarks/original/c432.bench`, `c880.bench`, `c1908.bench`) remain 100% bit-identical.
