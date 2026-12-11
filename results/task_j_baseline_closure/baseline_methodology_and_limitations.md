# Baseline Methodology, Scope, and Limitations

**Project:** GateLock Base-Paper Reproduction (Hardware Security and Trust)  
**Date:** 2026-11-29 | **Evaluation Date:** December 4, 2026  

---

## 1. Revised Software-Only Evaluation Scope

- **Mandatory Toolchain (Active):** Python `3.12.10` (`S:\HST\gatelock_env312\Scripts\python.exe`), PySAT `1.9.dev25` (`minisat22`), `numpy==2.5.5`, `matplotlib==3.11.2`, and OSS CAD Suite (`S:\VLSI_Tools\oss-cad-suite`: `Yosys 0.71+140`, `Icarus Verilog 14.0 devel`, `VVP 14.0 devel`).
- **Non-Mandatory / Historical Tools:** AMD Vivado, XSim, physical FPGA implementation, bitstream generation, and board programming are no longer mandatory (`config/project.json`: `"evaluation_mode": "software_only"`). Preflight validation intentionally marks Vivado and XSim as `SKIPPED`.
- **Preservation of Historical Evidence:** Existing Task G/H Vivado Artix-7 PPA data (`results/vivado/task_h_vivado/`, `ppa_full_matrix.csv`, `ppa_overhead_matrix.csv`) and Task E XSim simulation logs (`results/task_e3_reconciliation/`) are preserved unchanged as historical reference.

---

## 2. Guidelines for Subsequent Novelty Work

### 2.1 Sequential Icarus Execution on Windows
Because OSS CAD Suite's Windows `iverilog.exe` 14.0-devel driver exhibited an intermittent `0xC0000005` (`3221225477`) access violation on exit during parallel `--jobs 2` execution (`task-i-units-smoke`) while passing cleanly with `0/0` exit codes under `--jobs 1` (`task-i-units-smoke-seq`), **all subsequent Icarus Verilog functional simulation runs on Windows should use `--jobs 1`** (and prefer the 256-lane bit-parallel `sim_packed.py` methodology for 20,000-vector G=64 runs to avoid >3,600s scalar `vvp` timeouts).

### 2.2 Consistent Yosys Synthesis & `$scopeinfo` Exclusion
- Future synthesis-based area/resource comparisons between baseline GateLock and proposed novelty variants must use **consistent Yosys settings** (e.g., `hierarchy -check -top <top>; proc; flatten; opt -full; synth -top <top>; stat`).
- **Mandatory Cell Filtering:** As observed in Task I (`c432_g8_top` synthesis produced `122` logic cells plus `16` `$scopeinfo` cells = `138` total), **`$scopeinfo` metadata cells (and any non-logic hierarchy/debug pseudo-cells) MUST be excluded** from logic-resource counts and overhead comparisons.

### 2.3 Frozen Baseline Reference Configuration
Novelty comparisons must evaluate against the exact frozen baseline parameters recorded in [baseline_reference_manifest.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_j_baseline_closure/baseline_reference_manifest.csv):
- **Benchmarks:** `c432` (36 PI, 7 PO, 160 gates, 101 eligible), `c880` (60 PI, 26 PO, 383 gates, 255 eligible), `c1908` (33 PI, 25 PO, 880 gates, 378 eligible).
- **Selection Policy:** Mixed eligible 2-input gates (`AND2`, `NAND2`, `OR2`, `NOR2`, `XOR2`, `XNOR2`), nested prefixes `G = [8, 16, 32, 64]`, `seed = 1`.
- **Stimulus:** `20,000` deterministic vectors per benchmark (`generated/<bench>/vectors.mem`: all-zero, all-one, and seeded PRNG draws).

---

## 3. Security Claim Boundaries and Methodological Limitations

### 3.1 Fixed-Key Unsatisfiability $\neq$ Universal Security
- **Stage 7 (`sat-01`):** `UNSAT_FIXED_KEY` across all 12 configurations establishes **only** that no single input-independent external `2G`-bit key vector makes `<bench>_g<K>_locked.bench` globally equivalent to `<bench>.bench`.
- **Stage 8.2 (`bf-01`):** Rejection of all `65,536` fixed keys at `G=8` over `20,000` deterministic vectors provides sound refutation of any fixed `16`-bit key (a key failing on even one vector cannot be globally equivalent), without exhaustively testing $2^{36}$, $2^{60}$, or $2^{33}$ primary inputs.
- **What Is NOT Proven:** Neither result proves security against:
  1. **Known-address / input-dependent LUT recovery:** Each distributed `gl_key2` cell has only `4` logical bits (`4G` total, giving at most $2^{4G}$ unconstrained LUT assignments, and uniform `INIT = 4'b1100` implies $K_1 = K_2 = A$).
  2. **Constant propagation / removal / structural attacks:** When `GOOD_INIT` is embedded as ordinary synthesizable RTL, synthesis (confirmed in both Vivado Task H and Yosys Task I) absorbs the key memory into combinational logic.
  3. **Literature attacks:** All 9 comparison attacks in `docs/attack_analysis.md` remain `NOT EXPERIMENTALLY TESTED`.

### 3.2 Theoretical Combinatorial Model (Stage 8.3)
- **Published vs. Corrected Eq. 4:** Paper Eq. 3 sums $\sum_{i=1}^{b} \frac{b!}{(b-i)!}$ where $b = 2^k$. With $r = b - i$, the lower limit is $r = 0$, giving $\text{PC}_{\text{corrected}} = b!\sum_{r=0}^{b-1}\frac{1}{r!}$. Printed Eq. 4 starts at $r = 1$, omitting exactly $b!$.
- **Model Scope:** Both `theory-02/table_vi.csv` totals (e.g., `44` printed vs `68` corrected at `k=2`; `8.87E+287193` vs `1.40E+287194` at `k=16`) and `large_keys.csv` Stirling bounds (`log10` $\approx 1.296 \times 10^{40}$ at `k=128`) apply solely to the authors' unconstrained permutation abstraction, NOT to the `2^(4G)` known-address local LUT space (`2^256` at `k=128`).

### 3.3 Formal Equivalence Scope (Task F)
- The 43 `PASS_EQUIVALENT` Yosys SAT proofs exhaustively verify combinational equivalence across the full primary-input domain ($2^{36}$, $2^{60}$, $2^{33}$) for: original references vs `.bench`, open RTL vs locked `.bench` (all PI + key bits), activated `_top.sv` vs `_orig.sv`, and `activity_fixture` vs parameterized `_top.sv`. They validate **functional correctness** of the baseline implementation, not cryptographic hardness.

### 3.4 Historical Vivado PPA Limitations (Tasks G & H)
- **OOC Boundary Timing:** Combinational out-of-context synthesis on `xc7a35tcpg236-1` lacks package pin locations (`Route 35-198` warnings), making datapath delays preliminary boundary-dependent estimates (interconnect accounts for ~75%–87% of delay; $F_{\max}$ is undefined for unclocked combinational logic).
- **Static Power Floor:** On Artix-7, static leakage (~0.068 W) dominates dynamic power (0.001–0.002 W), masking small-circuit dynamic differences at CAD reporting precision.
- **Optimization Absorption:** Activated LUT counts drop sharply vs open cores (and even go slightly negative vs original in C1908 `G=16, 32, 64` at `-2.53%` to `-5.06%`) because constant `gl_key2` truth tables fold into 6-LUTs.
