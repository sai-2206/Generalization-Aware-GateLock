# TASK E.1 REPORT — Corrective Functional Verification and Final Task E Acceptance

**Project:** GateLock Hardware Security Architecture Technical Audit & Functional Verification  
**Target Device:** AMD Artix-7 `xc7a35tcpg236-1`  
**Host Environment:** Windows (x86_64)  
**Primary Simulator:** Vivado XSim 2023.2 (`C:\Users\thali\Vivado\2023.2\bin\vivado.bat`)  
**Secondary Simulator:** Icarus Verilog 14.0 (`C:\VLSI_Tools\oss-cad-suite\environment.bat`)  
**Python Runtime:** Python 3.12.10 (`C:\Users\thali\gatelock_env\Scripts\python.exe`)  
**Date:** November 28, 2026  
**Status:** Substantially Implemented — Awaiting G64 Methodology Approval  

---

## 1. Executive Summary & Audit Response

Following the independent technical audit of Task E, this report provides the authorized corrective verification, documentation rectification, reporting script remediation, and packed-methodology validation.

### Status of Verification Matrix
- **Vivado XSim 2023.2 (Primary Engine):** **12 of 12 configurations PASSED** (100% complete).
  - 240,000 functional input vectors evaluated ($12 \times 20,000$).
  - 4,640,000 output-bit evaluations ($4 \times 140\text{k} + 4 \times 520\text{k} + 4 \times 500\text{k}$).
  - 0 activated vector mismatches; 0 activated bit mismatches; 0 unexplained X/Z states.
  - All 432 XSim metric rows verified.
- **Icarus Verilog 14.0 (Secondary Engine):** **9 of 12 configurations PASSED**; **3 configurations INCOMPLETE (TIMEOUT)**.
  - Completed: C432 (G8, G16, G32), C880 (G8, G16, G32), C1908 (G8, G16, G32).
  - All 222 completed cross-simulator metric comparisons exhibit **exact numerical agreement** with XSim.
  - Incomplete: C432 G64, C880 G64, C1908 G64 exceeded the 3,600s scalar simulation timeout.
- **Bit-Parallel (Packed) Validation:** Conducted controlled regressions on C432 G8 and C432 G16 under the verified toolchain. Both passed with clean **exit code 0** and exact metric parity. Execution on G64 is halted pending user approval.
- **Reporting Script:** Corrected [aggregate_results.py](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_e_benchmark_matrix/aggregate_results.py) to resolve all 6 identified defects. Validated against 7 automated test conditions in [reporting_validation.csv](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_e1_closure/reporting_validation.csv).

---

## 2. Incomplete G64 Secondary Verification & Packed Methodology Assessment

Scalar Icarus Verilog simulations of C432 G64, C880 G64, and C1908 G64 timed out after 3,600 seconds due to the single-threaded interpretive loop overhead in `vvp.exe` ($1,380,000$ sequential vector cycles). These runs are formally classified as `TIMEOUT`, and overall matrix completion remains `INCOMPLETE`.

### 2.1 Investigation of Historical Exit Code `3221225477` (`0xC0000005`)
Historical records in `results/simulation/packed-02/summary.csv` logged `compile_exit: 3221225477`. Investigation confirms this was caused by invoking `iverilog` on Windows without initializing the OSS CAD Suite environment (`environment.bat`), leading to heap corruption during compiler process exit cleanup.

Under our verified runner ([scripts/toolchain.py](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/scripts/toolchain.py)), `iverilog` executes inside an initialized shell wrapper, producing clean **exit code 0**.

### 2.2 Controlled Validation Checkpoint Results
Fresh controlled regressions were executed against two accepted configurations:
- **C432 G8 Validation:**
  - Compiler Exit Code: **`0`** (`failure: null`, runtime 0.22s)
  - Simulator Exit Code: **`0`** (`failure: null`, runtime 3.39s)
  - Total Runtime: **3.61s** (vs scalar Icarus 38.67s $\implies 10.7\times$ speedup)
  - Metric Agreement: **100% exact integer match across all 14 metric rows** against Vivado XSim and scalar Icarus.
  - Raw Logs: [c432_g8_compile.log.json](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_e1_closure/packed_validation_logs/c432_g8_compile.log.json), [c432_g8_simulation.log](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_e1_closure/packed_validation_logs/c432_g8_simulation.log).
- **C432 G16 Validation:**
  - Compiler Exit Code: **`0`** (`failure: null`, runtime 0.23s)
  - Simulator Exit Code: **`0`** (`failure: null`, runtime 5.89s)
  - Total Runtime: **6.13s** (vs scalar Icarus 177.14s $\implies 28.9\times$ speedup)
  - Metric Agreement: **100% exact integer match across all 22 metric rows** against Vivado XSim and scalar Icarus.
  - Raw Logs: [c432_g16_compile.log.json](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_e1_closure/packed_validation_logs/c432_g16_compile.log.json), [c432_g16_simulation.log](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_e1_closure/packed_validation_logs/c432_g16_simulation.log).

### 2.3 Gating Statement
A complete technical assessment has been documented in [packed_methodology_assessment.md](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_e1_closure/packed_methodology_assessment.md). Because the packed methodology evaluates lifted 256-bit SIMD continuous assignments rather than structural RTL module instances, **execution of the packed methodology on C432 G64, C880 G64, and C1908 G64 is halted pending explicit user approval.**

---

## 3. Reporting Script Corrections & Validation

The aggregation script [results/task_e_benchmark_matrix/aggregate_results.py](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_e_benchmark_matrix/aggregate_results.py) was audited and corrected:

1. **TIMEOUT Disaggregation:** `TIMEOUT` is strictly distinguished from `FAIL`, `PASS`, `ERROR`, and `INCOMPLETE`.
2. **Rigorous PASS Classification:** A configuration is classified as `PASS` only if:
   - Compilation and elaboration exit codes are strictly `0`.
   - Simulation exit code is strictly `0`.
   - The final PASS marker (`PASS <top>`) is present.
   - All expected metric rows are present ($G+6$).
   - No fatal assertion was encountered.
   - T1 golden equivalence satisfied ($vc=0, bc=0$).
3. **Qualified Unknown-State Reporting:** Rather than a hardcoded zero, `unknown_states_xz` reports `VERIFIED_0` for fully validated passes (verified via the testbench assertion `if ((^actual === 1'bx) || (^golden === 1'bx)) $fatal`), and `NOT_EVALUATED` for timeouts or incomplete runs.
4. **Missing Comparison Handling:** Missing secondary simulator results are explicitly reported as `NOT_AVAILABLE` (for numerical columns) and `NOT_COMPARABLE` (for match status), preventing false mismatch flags.
5. **Enforced Overall Readiness:** The script checks all 24 required runs. If any configuration has not passed, it prints `OVERALL STATUS: INCOMPLETE (Awaiting G64 secondary verification resolution)` and refuses to declare overall acceptance.
6. **Path Portability:** Hardcoded paths were replaced with dynamic resolution relative to script location (`Path(__file__).resolve().parents[2]`), with optional `--root` and `--out-dir` command-line overrides.

The patch is archived in [aggregation_changes.diff](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_e1_closure/aggregation_changes.diff).

### Automated Reporting Validation
The corrected logic was validated against 7 automated tests in [validate_reporting.py](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_e1_closure/validate_reporting.py), producing [reporting_validation.csv](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_e1_closure/reporting_validation.csv):
- `V01`: Successful XSim executions classified as PASS — **PASS** (12/12)
- `V02`: Completed scalar Icarus executions classified as PASS — **PASS** (9/12)
- `V03`: Timed-out scalar Icarus G64 classified as TIMEOUT — **PASS** (3 TIMEOUT, 0 PASS)
- `V04`: Missing comparison evidence classified as NOT_COMPARABLE — **PASS** (210 rows)
- `V05`: Completed dual-engine evidence verified for exact agreement — **PASS** (222/222 rows)
- `V06`: Unknown-state status accurately qualified — **PASS** (21 VERIFIED_0, 3 NOT_EVALUATED)
- `V07`: Overall matrix acceptance blocked while incomplete — **PASS** (Blocked)

---

## 4. Rectification of Documentation Inaccuracies

All 10 inaccuracies identified in the audit have been corrected using verified source files and execution records:

1. **`tb_small.sv` Diff Context:**
   Direct unified diff confirms the loop context on line 65 is `for (dip=1; dip<=3; dip=dip+1) begin` and only line 68 was modified (`$display("TABLE_II,%02b,%04b",dip,survivors);`).
2. **Cryptographic Hashes:**
   All hashes were computed directly from disk:
   - `verification/tb/tb_small_orig.sv`: `7640fe902c72d2269dbd29131309b4f00187a3a0cd7f5b529f9aaef39c2b59ac`
   - `verification/tb/tb_small.sv`: `d2e65ed49c731bf1df20e74df08b8adc1173345b00a4d42c87b14db4085a9c68`
   - `generated/c432/vectors.mem`: `c2fc5b1415fb7fe01307049086999449a76249ca9a2a70d68a3336bfd148697d`
   - `generated/c880/vectors.mem`: `87958a6c2790592fb65ef3be89433471bed000e8e810ed1217c62cfdbd90a76f`
   - `generated/c1908/vectors.mem`: `58f8bccfbbf8d1e0f3876bffc4ccc0b81ecbe3384865aeeefe35b4d8ed424998`
3. **C432 Primary-Input Description:**
   While early benchmark literature described C432 as a 27-channel interrupt controller, the canonical ISCAS'85 `.bench` netlist ([c432.bench](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/benchmarks/original/c432.bench)), manifest ([benchmarks.json](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/manifests/benchmarks.json)), and RTL netlist ([c432_orig.sv](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/generated/c432/c432_orig.sv)) define exactly **36 primary inputs** (`data_i[35:0]`), exactly matching the 36-bit width of `vectors.mem`.
4. **T3 Memory-Fault Injection Mechanism:**
   T3 does not toggle a register bit in a dynamic key register. Instead, the testbench modifies the static initialization nibble (`INITS`) for gate $j$ in the activity fixture:
   ```systemverilog
   inits = GOOD;
   if (j < G) inits[4*j +: 4] = 4'h3;
   ```
   This flips the 4-bit truth table configuration in the IDKLL memory cell from correct (`4'hc` = `1100b`) to faulty (`4'h3` = `0011b`), simulating non-volatile memory cell corruption.
5. **T4 Predefined Test Patterns:**
   In `pattern(p)` across all testbenches:
   - Pattern 0: All zeros (`'0`)
   - Pattern 1: All ones (`'1`)
   - Pattern 2: Alternating bit pattern (`5555...` hex)
   - Pattern 3: Fixed pseudorandom pattern (`8a0daff37188898388328929a07b4929` for C432, generated by seeded PRNG in `bench.py`), NOT alternating 10.
6. **Precise Mismatch Counts:**
   Example metrics are quoted directly from exact integer counts:
   - `tb_c432_g8` T2 deactivated: 11,493 / 20,000 vector mismatches (57.4650%), 36,358 / 140,000 bit mismatches (25.9700%).
   - `tb_c432_g8` T3 gate 0: 3,607 / 20,000 vector mismatches (18.0350%), 10,583 / 140,000 bit mismatches (7.5593%).
   - `tb_c432_g8` T3 gate 7: 1,661 / 20,000 vector mismatches (8.3050%), 1,661 / 140,000 bit mismatches (1.1864%).
7. **`verify.py` Normalization Scope:**
   Path normalization using `.as_posix()` was applied to two distinct locations:
   - Command-line plusarg: `-testplusarg vectors={(ROOT / vector).as_posix()}`
   - Timescale wrapper generation: `files.append(str(path.as_posix()))` in `xsim_sources()`.
8. **Cross-Simulator Coverage Qualification:**
   Cross-simulator regression is explicitly qualified as **partially complete** (9 of 12 configurations passed; 3 G64 configurations timed out on scalar Icarus).
9. **Source Integrity Claim Scope:**
   Source integrity claims are strictly scoped to the **96 tracked project source files** (canonical RTL, testbenches, generated netlists, memory tables, vectors, manifests, and core verification scripts).
10. **Simulator Performance & Trace Equivalence:**
    Speculative claims regarding CPU cache and memory bus bottlenecks have been removed. Results are reported using measured elapsed runtimes and kernel-reported peak memory:
    - XSim peak memory: 15.4 MB (`c880_g64`) to 208.2 MB (`c432_g64`).
    - Dual-engine equivalence is described as **aggregate metric agreement** across all 222 evaluated metric rows, rather than unverified cycle-by-cycle output waveform equality.

---

## 5. Corrected Functional & Performance Summaries

### 5.1 Corrected Benchmark Functional Summary
Archived in [results/task_e1_closure/benchmark_functional_summary.csv](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_e1_closure/benchmark_functional_summary.csv):

| Benchmark | Config | Locked Gates | Simulator | Status | T1 Vector Match | T1 Bit Match | T2 Deactivated Bit Corruption | T3 Fault Mean Bit Corruption | T4 Fixed Key Mean Bit Corruption | Unknown States (X/Z) |
| :--- | :---: | :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **C432** | G8 | 8 | XSim | **PASS** | 20000/20000 (100%) | 140000/140000 (100%) | 25.9700% | 9.6028% | 21.3252% | VERIFIED_0 |
| **C432** | G8 | 8 | Icarus | **PASS** | 20000/20000 (100%) | 140000/140000 (100%) | 25.9700% | 9.6028% | 21.3252% | VERIFIED_0 |
| **C432** | G16 | 16 | XSim | **PASS** | 20000/20000 (100%) | 140000/140000 (100%) | 29.1779% | 7.8854% | 26.6889% | VERIFIED_0 |
| **C432** | G16 | 16 | Icarus | **PASS** | 20000/20000 (100%) | 140000/140000 (100%) | 29.1779% | 7.8854% | 26.6889% | VERIFIED_0 |
| **C432** | G32 | 32 | XSim | **PASS** | 20000/20000 (100%) | 140000/140000 (100%) | 36.2286% | 6.7654% | 33.0845% | VERIFIED_0 |
| **C432** | G32 | 32 | Icarus | **PASS** | 20000/20000 (100%) | 140000/140000 (100%) | 36.2286% | 6.7654% | 33.0845% | VERIFIED_0 |
| **C432** | G64 | 64 | XSim | **PASS** | 20000/20000 (100%) | 140000/140000 (100%) | 37.1679% | 7.4241% | 36.3750% | VERIFIED_0 |
| **C432** | G64 | 64 | Icarus | **TIMEOUT** | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_EVALUATED |
| **C880** | G8 | 8 | XSim | **PASS** | 20000/20000 (100%) | 520000/520000 (100%) | 12.0138% | 1.9236% | 7.4413% | VERIFIED_0 |
| **C880** | G8 | 8 | Icarus | **PASS** | 20000/20000 (100%) | 520000/520000 (100%) | 12.0138% | 1.9236% | 7.4413% | VERIFIED_0 |
| **C880** | G16 | 16 | XSim | **PASS** | 20000/20000 (100%) | 520000/520000 (100%) | 8.9569% | 1.8598% | 8.9634% | VERIFIED_0 |
| **C880** | G16 | 16 | Icarus | **PASS** | 20000/20000 (100%) | 520000/520000 (100%) | 8.9569% | 1.8598% | 8.9634% | VERIFIED_0 |
| **C880** | G32 | 32 | XSim | **PASS** | 20000/20000 (100%) | 520000/520000 (100%) | 15.4048% | 2.0406% | 12.7952% | VERIFIED_0 |
| **C880** | G32 | 32 | Icarus | **PASS** | 20000/20000 (100%) | 520000/520000 (100%) | 15.4048% | 2.0406% | 12.7952% | VERIFIED_0 |
| **C880** | G64 | 64 | XSim | **PASS** | 20000/20000 (100%) | 520000/520000 (100%) | 28.6956% | 2.3247% | 22.3290% | VERIFIED_0 |
| **C880** | G64 | 64 | Icarus | **TIMEOUT** | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_EVALUATED |
| **C1908** | G8 | 8 | XSim | **PASS** | 20000/20000 (100%) | 500000/500000 (100%) | 20.9184% | 3.6917% | 12.9329% | VERIFIED_0 |
| **C1908** | G8 | 8 | Icarus | **PASS** | 20000/20000 (100%) | 500000/500000 (100%) | 20.9184% | 3.6917% | 12.9329% | VERIFIED_0 |
| **C1908** | G16 | 16 | XSim | **PASS** | 20000/20000 (100%) | 500000/500000 (100%) | 23.0260% | 2.8813% | 16.1374% | VERIFIED_0 |
| **C1908** | G16 | 16 | Icarus | **PASS** | 20000/20000 (100%) | 500000/500000 (100%) | 23.0260% | 2.8813% | 16.1374% | VERIFIED_0 |
| **C1908** | G32 | 32 | XSim | **PASS** | 20000/20000 (100%) | 500000/500000 (100%) | 30.7184% | 3.0586% | 22.2279% | VERIFIED_0 |
| **C1908** | G32 | 32 | Icarus | **PASS** | 20000/20000 (100%) | 500000/500000 (100%) | 30.7184% | 3.0586% | 22.2279% | VERIFIED_0 |
| **C1908** | G64 | 64 | XSim | **PASS** | 20000/20000 (100%) | 500000/500000 (100%) | 38.1354% | 2.7405% | 28.3748% | VERIFIED_0 |
| **C1908** | G64 | 64 | Icarus | **TIMEOUT** | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_AVAILABLE | NOT_EVALUATED |

### 5.2 Corrected Runtime Summary
Archived in [results/task_e1_closure/runtime_summary.csv](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_e1_closure/runtime_summary.csv):

| Case | Gates | XSim Compile | XSim Elab | XSim Sim | XSim Total | XSim Status | Icarus Compile | Icarus Sim | Icarus Total | Icarus Status | Ratio (Icarus/XSim) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `tb_c432_g8` | 8 | 2.89s | 11.30s | 24.72s | 38.91s | **PASS** | 0.36s | 38.31s | 38.67s | **PASS** | $0.99\times$ |
| `tb_c432_g16` | 16 | 2.17s | 9.14s | 38.91s | 50.22s | **PASS** | 0.24s | 176.91s | 177.14s | **PASS** | $3.53\times$ |
| `tb_c432_g32` | 32 | 2.16s | 9.19s | 76.16s | 87.50s | **PASS** | 0.25s | 857.74s | 857.99s | **PASS** | $9.81\times$ |
| `tb_c432_g64` | 64 | 2.66s | 8.70s | 147.99s | 159.34s | **PASS** | 0.42s | 3601.13s | 3601.55s | **TIMEOUT** | N/A |
| `tb_c880_g8` | 8 | 2.72s | 13.67s | 64.63s | 81.02s | **PASS** | 0.53s | 135.31s | 135.84s | **PASS** | $1.68\times$ |
| `tb_c880_g16` | 16 | 2.75s | 13.66s | 108.00s | 124.41s | **PASS** | 0.55s | 261.38s | 261.92s | **PASS** | $2.11\times$ |
| `tb_c880_g32` | 32 | 2.95s | 13.77s | 197.30s | 214.02s | **PASS** | 0.64s | 1580.84s | 1581.48s | **PASS** | $7.39\times$ |
| `tb_c880_g64` | 64 | 2.28s | 10.38s | 456.80s | 469.45s | **PASS** | 0.70s | 3600.78s | 3601.49s | **TIMEOUT** | N/A |
| `tb_c1908_g8` | 8 | 3.08s | 21.02s | 192.30s | 216.39s | **PASS** | 0.84s | 405.03s | 405.88s | **PASS** | $1.88\times$ |
| `tb_c1908_g16` | 16 | 3.11s | 21.25s | 319.00s | 343.36s | **PASS** | 0.86s | 808.08s | 808.94s | **PASS** | $2.36\times$ |
| `tb_c1908_g32` | 32 | 3.33s | 19.45s | 554.83s | 577.61s | **PASS** | 0.91s | 2958.75s | 2959.66s | **PASS** | $5.12\times$ |
| `tb_c1908_g64` | 64 | 5.25s | 29.05s | 1528.78s | 1563.08s | **PASS** | 1.06s | 3600.88s | 3601.94s | **TIMEOUT** | N/A |

### 5.3 Corrected Cross-Simulator Metric Comparison
Archived in [results/task_e1_closure/simulator_comparison.csv](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_e1_closure/simulator_comparison.csv):
- Total comparison rows: 432 rows (covering all tests T1, T2, T3, T4 across all 12 configurations).
- **Completed rows (222 rows):** All 222 rows evaluate to `exact_match = YES` and `discrepancy_bc = 0` (0.0000% delta).
- **G64 uncompleted rows (210 rows):** All 210 rows evaluate to `exact_match = NOT_COMPARABLE` and `discrepancy_bc = NOT_AVAILABLE`.

---

## 6. Outstanding Requirement Checklist & Next Actions

| Requirement | Current Status | Blocker / Resolution Path |
| :--- | :---: | :--- |
| **Vivado XSim Full Matrix (12/12)** | **COMPLETE (PASS)** | Preserved; 100% accepted in audit. |
| **Icarus Verilog Small/Medium (9/12)** | **COMPLETE (PASS)** | Preserved; 100% accepted in audit. |
| **Source Integrity Audit (96/96)** | **COMPLETE (PASS)** | Preserved; 100% cryptographic match. |
| **Aggregation Script Remediation** | **COMPLETE (PASS)** | Audited, corrected, and verified against 7 tests. |
| **Documentation Corrections** | **COMPLETE (PASS)** | All 10 audit discrepancies corrected from source files. |
| **Packed Methodology Assessment** | **COMPLETE (PASS)** | Provenance documented; clean 0 exit validated on G8 & G16. |
| **Icarus Verilog G64 Resolution (3/12)** | **INCOMPLETE (HALTED)** | **Awaiting user approval** to execute alternative packed methodology on C432 G64, C880 G64, and C1908 G64. |

---

## 7. Deliverables Index

All Task E.1 closure artifacts are archived under `GateLock_Base_Paper/results/task_e1_closure/`:
- **Executive Closure Report:** [TASK_E1_REPORT.md](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_e1_closure/TASK_E1_REPORT.md)
- **Packed Methodology Assessment:** [packed_methodology_assessment.md](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_e1_closure/packed_methodology_assessment.md)
- **Aggregation Script Patch Diff:** [aggregation_changes.diff](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_e1_closure/aggregation_changes.diff)
- **Reporting Validation Evidence:** [reporting_validation.csv](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_e1_closure/reporting_validation.csv)
- **Cryptographic Source Integrity:** [source_integrity.csv](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_e1_closure/source_integrity.csv)
- **Corrected Functional Summary:** [benchmark_functional_summary.csv](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_e1_closure/benchmark_functional_summary.csv)
- **Corrected Simulator Comparison:** [simulator_comparison.csv](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_e1_closure/simulator_comparison.csv)
- **Corrected Runtime Summary:** [runtime_summary.csv](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_e1_closure/runtime_summary.csv)
- **Controlled Packed Validation Logs:**
  - C432 G8 Compile Log: [c432_g8_compile.log.json](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_e1_closure/packed_validation_logs/c432_g8_compile.log.json)
  - C432 G8 Simulation Log: [c432_g8_simulation.log](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_e1_closure/packed_validation_logs/c432_g8_simulation.log)
  - C432 G16 Compile Log: [c432_g16_compile.log.json](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_e1_closure/packed_validation_logs/c432_g16_compile.log.json)
  - C432 G16 Simulation Log: [c432_g16_simulation.log](file:///C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_e1_closure/packed_validation_logs/c432_g16_simulation.log)
