# GateLock — Codex Correction and Completion Specification

**Revision 1.0 | 27 November 2026 | Hardware Security and Trust**  
**Applies to:** existing `GateLock_Base_Paper/` implementation.  
**Authority:** supplement to `GateLock_Implementation_Specification.md`, Revision 1.0. Read both completely. This document clarifies how to remedy audited deficiencies; it does not replace or expand the original nine-stage scope. The original specification controls any requirement not expressly clarified here. The owner's subsequent implementation prompt authorizes the mixed eligible gate policy.

## 1. Objective and non-negotiable boundaries

Correct the existing project in place, preserving its validated baseline. Complete the omitted mandatory experiments, execute the pending XSim and Vivado runs, and repair the reporting and reproducibility infrastructure. Do not create a second competing canonical implementation or restart from scratch. Do not claim completion from file existence alone.

- Preserve the original paper, original ZIP, supplied C1908 BENCH/Verilog and current project snapshot. Make a backup or version-control checkpoint before edits. Keep new outputs in uniquely named run directories. Never overwrite historical execution evidence.
- Preserve all existing benchmark gate selections and seed 1, the nested 8/16/32/64 gate replacement policy, mixed eligible two-input AND/NAND/OR/NOR/XOR/XNOR gate types, original input ordering and net connectivity. Do not change a selection to obtain a desirable security result.
- Preserve the six canonical locked-gate equations, IDKLL example, C17 topology, memory initialization semantics, original benchmark files and generated open/activated hardware unless a concrete defect is demonstrated. Document and regression-test any necessary change. Adding consistent simulation timescale declarations is permissible if needed; it must not alter Boolean behavior.
- C17 remains a small exhaustive functional/brute-force demonstration. Main experimental matrix: C432, C880, C1908 × G={8,16,32,64}, external key width 2G={16,32,64,128}, logical distributed storage 4G bits. Three original cores, 12 open locked cores, 12 activated cores: 27 FPGA cases.
- Use Vivado as primary hardware simulation and FPGA evaluation tool, Yosys for independent formal equivalence, Icarus as secondary simulator, PySAT for the conventional fixed-key evaluation, Python for supporting generation, bounded brute-force evaluation, mathematics and reporting. No new greedy novelty, additional benchmark families, ASIC flow, competing locking RTL, physical board requirement or new attack variants.
- Restrict the security experiments to the supplied local synthetic ISCAS benchmark designs. No external target or third-party system is involved. The paper's trusted-memory and hidden-mapping assumptions must be distinguished from the actual functional LUT model. Fixed-key failure does not establish universal resistance.
- Work in `GateLock_Base_Paper/` as the canonical source folder. The owner's independently maintained GUI Vivado project must remain separate and untouched by automated runs. Do not write an `.xpr` into the canonical source tree or alter existing GUI project files. Use isolated build/run directories, reference source files by path, and retain exact source manifests.

## 2. Starting evidence and audit findings

These observations are from the prior project audit and the user's subsequent toolchain logs, not newly executed project tests. Recheck the current working tree against them before acting.

| Stage | Existing evidence | Remaining requirement |
|---|---|---|
| 1–3 | IDKLL example, six equations, combined C17 and distributed LUT modules; supplied unit tests; 96 independent Boolean checks | Primary XSim unit tests and representative waves/schematic instructions |
| 4–5 | Deterministic regeneration of all hardware matched; 12 nested selections; C432 101, C880 255, C1908 378 eligible gates | Preserve selection and source hashes; provenance of C1908 |
| 6 | 12 canonical T1 runs, 20,000 vectors each, zero mismatches; 43 supplied formal proof logs with matching sources/miters; 444 RTL metric rows independently cross-checked | XSim unit and complete benchmark T1–T4 verification; address Icarus crash handling and scalar timeout evidence |
| 7 | `security/sat/SCOPE.md` documents exclusion, `scripts/status.py` hardcodes NOT_RUN | Mandatory conventional fixed-key SAT implementation and 12 actual experiment attempts/results |
| 8 | Small brute-force tests, theory script, threat-model and attack discussion; corruption results | Three 16-bit benchmark exhaustive fixed-key experiments were excluded; archive previous memory-aware evidence |
| 9 | 27 core manifests, constraints, wrappers, activity fixtures and Tcl/report collectors | All 27 previous runs blocked by incorrect Vivado discovery; pilot and complete PPA matrix, validate timing/power |

Specific audited paths: `scripts/preflight.py`, `scripts/verify.py`, `scripts/status.py`, `scripts/audit.py`, `scripts/vivado_matrix.py`, `scripts/xsim_activity.py`, `scripts/collect_vivado.py`, `vivado/tcl/run_core.tcl`, `vivado/tcl/xsim_activity.tcl`, `vivado/constraints/core.xdc`, `vivado/constraints/registered.xdc`, `manifests/vivado.json`, `manifests/vivado_import.json`, `manifests/unit_import.json`, `docs/implementation_report.md`, `docs/reuse_manifest.csv`, `docs/source_manifest.csv`, `docs/threat_model.md`, `docs/attack_analysis.md`.

Historical result directories include `results/formal/formal-02/`, `results/simulation/t1-icarus-01/`, `results/vivado/vivado-02/`. Treat historical PASS and BLOCKED records as historical, not current outcomes. The audit did not independently replay every HDL tool run; the independent checks included regeneration, Boolean evaluation, source/miter integrity and corruption-model cross-checks. Do not represent the audit as a fresh Vivado run.

## 3. Verified Windows tool environment — critical correction

The user independently performed all five smoke tests successfully on Windows. Use these exact known locations, with configurable overrides. **Do not use `C:\Xilinx\Vivado\2023.2`**: it is a residual directory lacking normal launchers and settings. Previous attempt to invoke its internal unwrapped executable failed with 3221225781 (0xC0000135). The actual working installation is different.

| Tool | Verified location / version |
|---|---|
| Vivado root | `C:\Users\thali\Vivado\2023.2` |
| Initialization | `C:\Users\thali\Vivado\2023.2\settings64.bat` |
| Vivado launcher | `C:\Users\thali\Vivado\2023.2\bin\vivado.bat` |
| XSim launchers | Same `bin` directory: `xvlog.bat`, `xelab.bat`, `xsim.bat` |
| Vivado version | 2023.2, SW Build 4029153 |
| FPGA | `xc7a35tcpg236-1` (Basys 3); `get_parts` confirmed |
| OSS CAD Suite | `C:\VLSI_Tools\oss-cad-suite`, initialize `environment.bat` |
| Yosys | `bin\yosys.exe`, 0.71+128, git 8759daead |
| Icarus/VVP | OSS CAD Suite, Icarus 14.0 development build |
| Python | `C:\Users\thali\gatelock_env\Scripts\python.exe`, 3.12.10 |
| PySAT | 1.9.dev25; MiniSAT22 SAT and UNSAT controls passed |
| NumPy / Matplotlib | 2.5.5 / 3.11.2 |
| Independent smoke-test directory | `C:\GateLock_Tool_Test` |

Run in appropriate fresh CMD sessions (paths verified by owner):

```cmd
call "C:\Users\thali\Vivado\2023.2\settings64.bat"
where vivado
where xvlog
where xelab
where xsim
vivado -version
xvlog -version
xelab -version
xsim -version
```

```cmd
call "C:\VLSI_Tools\oss-cad-suite\environment.bat"
call "%USERPROFILE%\gatelock_env\Scripts\activate.bat"
yosys -V
iverilog -V
python -m pip check
```

Use separate initialized environments for AMD and OSS tools to avoid PATH/DLL contamination. Invoke the absolute Python executable where practical; it does not require activation. A `call settings64.bat` in one subprocess does not initialize another independent subprocess. Implement a reusable launcher/environment helper used by all affected scripts. On Windows use an explicitly initialized CMD child or capture the initialized environment once and pass it to each child; invoke `.bat` launchers through CMD with correct quoting and `call` when inside another batch script. Do not pass the extensionless Unix shell script returned by `where` as the Windows executable; resolve the `.bat` explicitly. Do not use internal `unwrapped` binaries. Preserve paths with spaces and verify subprocess working directories. Avoid unsanitized shell strings; validate arguments and use controlled wrappers where needed. Make launchers configurable via CLI/config/environment, with verified paths as host defaults. Never globally change PATH, uninstall, or reinstall software without owner approval. Document any Codex sandbox/access limitation instead of claiming local installation failure.

### 3.1 Smoke-test evidence to preserve

User log `Pasted text(2).txt` (if supplied to Codex, retain a copy under `docs/evidence/`): final xvlog/xelab/xsim each returned 0; four AND inputs passed; XSim snapshot generated and test ended at 40 ns. Corrected single-line Tcl synthesis used xc7a35tcpg236-1, generated one LUT2, successfully obtained synthesis and implementation licenses; `opt_design`, `place_design`, `route_design`, utilization/timing/power/DRC reports ran; final exit 0. Icarus compile exit 0 and VVP four tests PASS. Yosys positive proof `mismatch=0` SUCCESS and negative proof `mismatch=1` expected FAIL with counterexample. Python pip check no broken requirements, imports PASS, MiniSAT22 SAT=True and UNSAT=True.

Do not mistake early failed attempts in the same log for the final status. The earlier XSim failure was missing timescale in one module; corrected by adding `1ns/1ps`. Earlier Tcl errors were copied formatting and broken multiline continuation; corrected command explicitly included `-part` and `-mode out_of_context` on one line. The first synthesis used default Kintex-7 and is not relevant to the target. No smoke-test metrics are GateLock results.

Warnings still requiring investigation on actual projects: `Route 35-198` missing `HD.PARTPIN_LOCS`, `Place 30-2953` no critical terminals, `Place 46-29` timing disabled, `Constraints 18-8777` unable to split tiles, recurring `The system cannot find the path specified`, vectorless power. Do not suppress or interpret them as successful timing signoff. `ECHO is off.` alone is not an error. Positive estimated WNS in a tiny OOC smoke design is not proof of accurate boundary timing.

### 3.2 Mandatory preflight improvements

Update `scripts/preflight.py`, shared `scripts/verify.py` command runner, `scripts/vivado_matrix.py`, `scripts/xsim_activity.py`, and any other executable discovery consumers. Add actual project-independent XSim compile/elaborate/run controls, Yosys positive and negative controls, Icarus compile/run controls, PySAT SAT/UNSAT and chosen backend, target-part check and Vivado tiny synthesis/route/report probe or import the owner smoke log as supplementary evidence. Require both compilation and simulation success for Icarus (existing preflight checks simulation only). Use fresh output files to prevent accidental execution of stale VVP/snapshot artifacts. Check exact exit codes and expected markers. On failure distinguish missing executable, initialization failure, tool crash, timeout, HDL error and missing output. Use bounded execution and terminate the full process tree on timeout, not merely its parent. Save versions, resolved paths, commands, times, logs, exit codes, hashes, and relevant environment settings (not secrets). Run this preflight in the actual Codex execution environment before dependent experiments.

## 4. Preserve and regress Stages 1–5

Use the embedded specification and `docs/reuse_manifest.csv` / `docs/source_manifest.csv` to identify canonical sources. Recheck hashes before editing. Keep `rtl/idkll_example/`, `rtl/gates/`, `rtl/memory/`, `rtl/c17/`, `benchmarks/original/`, `reference/rtl/`, `generated/` and selection manifests intact where correct. Inspect `scripts/generate.py`, `scripts/bench.py`, `scripts/reproducibility.py` and `scripts/verify_sources.py`; do not rewrite the working generator. Verify deterministic nested selections and unchanged logical hardware; metadata can differ by Python version without changing selected gates. Confirm benchmark PI/PO/counts: C432 36/7, 160 gates, 101 eligible; C880 60/26, 383 gates, 255 eligible; C1908 33/25, 880 gates, 378 eligible. Record exact netlist hashes. Do not re-download or normalize unless a demonstrated issue requires it and owner agrees.

Fix `scripts/audit.py` exact-name assumptions for `c1908 (1).bench` and `c1908 (1).v`: accept explicit paths, or unambiguous discovery of the supplied files; if multiple candidates exist, use documented hashes or report ambiguity. Preserve downloaded files and canonical copies; record provenance URL if known, otherwise explicitly mark user-supplied provenance not independently established. Do not guess a source URL. Verify reference Verilog equivalence with BENCH-derived original.

Run the unit and generator regressions from the original specification. Confirm all 16 example combinations, 96 gate combinations, dynamic and fixed-key checks, all memory row tests and C17 exhaustive 32 PI inputs/16 fixed keys. Maintain deterministic Table IV equations, including documented paper-caption discrepancies. Verify all four key-memory initialization bits and actual local A input connections. No hardcoded memory redesign or DONT_TOUCH in main baseline. If any canonical source changes, regenerate dependent artifacts as necessary without changing selection, rehash, and rerun all affected proofs and simulation metrics.

## 5. Stage 6 correction — complete primary XSim verification

Use existing `verification/tb/tb_small.sv`, `verification/tb/tb_c17_gatelock.sv`, generated benchmark testbenches, manifests and `scripts/verify.py`. Run XSim for both unit test groups and all 12 main configurations with T1–T4. Existing commands support `verify.py units|sim --engine xsim --run-id <unique-id> --jobs <n> --timeout <seconds>`; inspect actual options and fix as required, document exact final commands. Use SystemVerilog compilation (`xvlog -sv`), explicit top, unique snapshot and per-case working directories. Fix consistent timescale across all compiled design modules/testbenches if necessary or use a supported explicit simulator timescale setting; ensure functional stimulus timing is unchanged. Do not indiscriminately change validated RTL.

- T1: at least 20,000 identical full-width vectors per benchmark across all G; zero vector and bit mismatches, fail on X/Z. Reuse existing vector files, seed and exact stimulus order.
- T2: all memories BAD_INIT as already specified, compare with original, report vector/bit corruption numerators and denominators.
- T3: each selected memory separately BAD_INIT, all others GOOD_INIT, all 360 single-memory cases (3×(8+16+32+64)); per-case counts and mean/min/max.
- T4: all-zero, all-one, alternating and seeded random fixed key patterns (48 rows). Preserve actual patterns and full widths. Do not turn corruption into a pass/fail security claim.
- Total expected benchmark packed metric rows: 12 T1 + 12 T2 + 360 T3 + 48 T4 = 432; canonical activation evidence adds 12 rows. Verify actual coverage rather than relying only on row count. Cross-check new XSim counts with `scripts/model_corruption.py` and the historical verified counts where hashes/stimuli agree.
- Use scalar canonical XSim as primary where feasible; if large T3 cases run slowly, use the existing bit-parallel RTL fixture with independent equivalence proof, explicit actual lane count, identical vectors, and canonical scalar controls. Do not quietly substitute Python for primary RTL simulation. Record any timeout as incomplete and document how to rerun the remaining cases. Store representative correct/wrong WDB/VCD, avoid huge per-vector waveform dumps. Provide exact GUI instructions for example, six gate and C17 schematics/waveforms; do not invent screenshots.
- Recheck all 43 previous formal categories: C17 (1), original-reference (3), original BENCH-to-RTL (3), open locked BENCH-to-RTL (12), activated equivalence (12), single-fault fixture (12). Preserve historical results; rerun affected proofs and, preferably, the full suite under corrected preflight. Use symbolic shared inputs, independent miter and positive/negative controls. Treat a proof timeout as TIMEOUT, not PASS.
- Address prior Icarus 0xC0000005 compiler issue: clean work directory, inspect return code, log and artifact freshness. Basic owner smoke passed; larger packed compile still unconfirmed. A nonzero compiler exit is ERROR even when generated bytecode runs; any salvage run is supplementary and explicitly labeled. Do not block primary XSim solely due to optional secondary compiler crash.

Acceptance: both unit groups and all required XSim cases have actual self-checking evidence or explicit remaining blockers; correct-key mismatch zero; all corruption rows accounted for; independent formal evidence current. No source changed without regression.

## 6. Stage 7 correction — mandatory conventional fixed-key SAT evaluation

Restore Section 10 of the original specification. `security/sat/SCOPE.md` currently excludes the entire mandatory experiment; replace that exclusion with accurate scope and execution instructions. Implement the missing local benchmark evaluation and integrate it into the existing project runner/status system. Reuse compatible validated components from the original archive if possible, but do not import greedy configurations or historical measurements as new results.

### 6.1 Experimental contract

Use the generated open locked BENCH/RTL for each of the 12 unchanged configurations, and the corresponding original benchmark as the functional oracle. The tested model uses a single fixed external key shared across all input observations, not a key that changes with each input. The oracle provides functional outputs only; do not feed private key LUT contents or gate-selection metadata to the tested attacker model. Use actual PySAT MiniSAT22 or an explicitly validated compatible solver. Keep formal verification of correct activation (Stage 6) distinct from the key-recovery experiment (Stage 7).

Required matrix:

| Benchmark | G8 / 16 bits | G16 / 32 bits | G32 / 64 bits | G64 / 128 bits |
|---|---|---|---|---|
| C432 | Required | Required | Required | Required |
| C880 | Required | Required | Required | Required |
| C1908 | Required | Required | Required | Required |

Use the standard distinguishing-input methodology in the reference paper and original specification, not random sampling or brute force labeled SAT. Require validated circuit encoding, positive and negative controls, independent equivalence checking of any surviving fixed-key candidate, and a configurable wall-time budget (existing `paper_sat_timeout_s=300` default). Verify encoder polarity and variable independence; exhaustively cross-check supported Boolean operators including XOR/XNOR and multi-input original gate arities. Validate BENCH-to-RTL mapping against the existing independent proofs. Do not use a proof of equivalence between two candidate locked circuits as evidence that neither key exists. A global-equivalence claim must be checked against the original functional oracle. If internal masking permits a valid fixed key, report it; do not alter gate selections or discard such runs. No expected UNSAT outcome is an acceptance condition.

### 6.2 Required evidence and files

Create or adapt a runnable implementation under `security/sat/`, with a documented command for a single configuration and the whole matrix; filenames can follow existing conventions. Update `SCOPE.md`, README, configuration, status aggregation and dependency checks. Keep raw solver logs, per-configuration trace, and `results/sat/<run-id>/summary.csv` (or clearly documented equivalent). Record benchmark, G, key width, seed, source/selection/encoding hash, solver backend and version, time limit, wall time, solver time where supported, number of DIPs, iteration convention, stop reason, validation outcome and artifact paths. Record each DIP and oracle response in the trace with explicit bit ordering. Independently validate recovered candidates and record counterexamples where applicable. Distinguish at minimum:

- `UNSAT_FIXED_KEY`: actual inconsistent accumulated fixed-key constraints, not merely a lack of further distinguishing inputs.
- `RECOVERED_EQUIVALENT`: a surviving fixed key has been independently proven globally functionally equivalent to the oracle.
- `RECOVERY_FAILED`: a candidate failed independent global equivalence, with counterexample and explanation.
- `TIMEOUT`, `ERROR`, `BLOCKED`, `NOT_RUN`: distinct, with partial evidence and precise cause. Do not collapse these into UNSAT or PASS.

If no further distinguishing input exists but a candidate survives, independently verify it before drawing conclusions. Use explicit status for incomplete validation. Preserve publication comparison data separately: the paper reports C432 16/32 bits 8/5 iterations, C880 2/1, C1908 1/1; use the supplied paper's Table V to verify transcription, with times and units. No exact numerical match is required. Only 16- and 32-bit values are published for these cases; 64/128-bit results are our extended evaluation, not paper data. Separate DIPs from SAT calls and any candidate verification calls. A completed experiment is valid regardless of whether recovery succeeds.

Acceptance: all 12 runs actually attempted with verified inputs and real solver evidence, each classified honestly; no missing implementation or hardcoded exclusion. Unfinished timed-out or blocked cases remain visibly incomplete, with reproducible commands. Do not conflate fixed-key evaluation with universal resistance.

## 7. Stage 8 correction — bounded practical brute force and existing theory

`security/bruteforce/README.md` currently excludes the benchmark-wide searches. Restore the original Section 11 requirement. Preserve the small IDKLL, six-gate and C17 exhaustive checks and rerun them in the verified simulator. In addition, implement and attempt the complete 16-bit fixed-key candidate space on the unchanged C432 G8, C880 G8 and C1908 G8 configurations (65,536 candidates each). Do not add 32/64/128-bit exhaustive enumeration. A validated local circuit model or batched RTL implementation is acceptable for this specific bounded experiment; cross-check it against canonical RTL, exact bit ordering and independent formal verification. The hardware itself remains HDL, not a Python-only implementation.

Use deterministic stimuli, exact candidate accounting and a configurable finite runtime limit. Start with a documented practical default (e.g. 300 seconds per case, a suggested operational default rather than a new owner requirement), allow overrides and record actual budget. For each case, distinguish candidate rejection with a concrete mismatching input, candidate survival on sampled vectors only, formal rejection with a counterexample, globally equivalent candidates, and candidates not fully evaluated. Never interpret sampled survival as a valid key. Verify survivors against the original reference independently; report proof/timeout/error separately. If incomplete, report INCOMPLETE/TIMEOUT and exact remaining counts; do not infer full rejection from a partial search. Candidate categories must sum to 65,536 with no overlaps; also provide total enumerated, rejected, sampled survivors, formally resolved, and elapsed time. Preserve enough trace/witness information to reproduce rejection claims and identify relevant configuration hashes. Small exhaustive C17 remains 16 keys × 32 inputs; individual gate/example checks remain four keys × four inputs each.

Create or adapt a runnable benchmark experiment under `security/bruteforce/`, update README and `results/bruteforce/<run-id>/summary.csv` (or documented equivalent), include per-case detail and timeout diagnostics, and integrate into `scripts/status.py`. Require a small positive control with a known valid fixed key and a negative control without one. Reuse earlier correct small-circuit results only as historical evidence, not as freshly executed results.

### 7.1 Preserve and review theoretical analysis

Keep `security/theory/calculate.py` and the existing correct analytical methodology. Re-run the theory script and verify results against original specification Section 11 and the supplied paper. Preserve conventional b=2^k, the paper's permutation expression and corrected omitted r=0 term, Table VI comparison for k=2,4,6,8,10,12,14,16, and logarithmic/asymptotic estimates for larger keys. Compare published theoretical models only; do not implement SARLock, Anti-SAT, TTLock, CAS-Lock, SAS or other attacks. Label different measures and units; permutation counts are not proven attack lower bounds or measured runtimes. Preserve the known-address distributed-memory limitation and separate logical storage (4G bits) from exposed key width (2G bits). Review `docs/threat_model.md` and `docs/attack_analysis.md`; use actual Stage 7 and 8 findings, and reuse Stage 6 output corruption without duplicating its simulations. Never claim an untested attack was defeated.

### 7.2 Historical memory-aware evidence

Create `legacy/` or `docs/evidence/legacy/` with a manifest pointing to the original archive's memory-aware SAT and recovered-function equivalence summaries, including exact archive paths and hashes; copy relevant small evidence files if permitted. The previous c432 study contains `sat_attack_report.txt`, `miter_rand_recovered.txt`, `miter_fault_recovered.txt`; c880 includes `c880_memory_aware_sat_package_xorfix/results/memory_aware_sat_summary.csv` and `c880_formal_equivalence_positive_cnf/results/formal_equivalence_summary.csv`. Locate the actual members rather than assuming a relative path. Clearly mark historical experiment configurations (including greedy selections) and tool conditions as different from this baseline. Explain that prior reported functional recovery under a stronger, known-memory-structure model limits claims about universal resistance. Do not claim original secret bits were uniquely recovered. Do not add a mandatory new memory-aware attack or rerun it as part of this correction.

Acceptance: all three main 16-bit searches attempted with actual accounting/results; small exhaustive tests current; theory results present and appropriately qualified; historical evidence separated; no additional attack-framework scope creep.

## 8. Stage 9 correction — Vivado evaluation and measurement validity

The tool startup problem is resolved on the owner's machine. The previous `results/vivado/vivado-02/summary.csv` had all 27 configurations BLOCKED; it is not hardware evidence. Correct launch infrastructure, then validate a C432 pilot BEFORE the full matrix. `scripts/vivado_matrix.py` currently provides core runs and wrapper preparation, but lacks an integrated registered fallback. `vivado/tcl/run_core.tcl` reports data and key paths separately, and `scripts/collect_vivado.py` uses data delay as its sole primary delay comparison. Repair these weaknesses without changing the logical designs.

### 8.1 Pilot gate (mandatory before full matrix)

Run C432 original, C432 G8 open, and C432 G8 activated. Derive exact top names and source lists from `manifests/vivado.json` and `manifests/vivado_import.json`, not guessed names. Verify source/constraint resolution, correct FPGA part, license, tool version, normal optimization, and valid raw report output after synthesis and route. Check the actual design contains intended logic and external keys in open core; activated logic may legitimately simplify. Record core primitive counts and separate memory resource counts. Confirm no missing dependencies, stale output or empty report accepted as successful. Inspect actual warnings, `check_timing`, DRC, route status, timing paths and activity annotation before approving measurement methodology. A command return code 0 is necessary but not sufficient for usable metrics.

Choose and document the measurement mode based on pilot evidence. OOC synthesis remains the canonical core resource baseline. OOC routing may be feasible but lacks physical boundary routing unless appropriate partition-pin constraints are provided; the owner smoke test explicitly warned that input-to-output timing may be inaccurate. Do not silently suppress those warnings or present OOC boundary delay as full-chip signoff. If reliable comparable port timing cannot be established, implement the registered-wrapper fallback described below for all relevant matched comparisons, not only failed locked cases. Record separate core and wrapper measurements. Do not invent board pin assignments. Do not require bitstream generation or physical board deployment.

### 8.2 Constraints and timing corrections

Use consistent timing constraints for each original/open/activated comparison, applied before synthesis as well as through implementation; `read_xdc` before `synth_design` is already present in `run_core.tcl`, so validate rather than unnecessarily rewrite. Preserve 10 ns virtual clock default and 1 ns input/output max delay / 0 ns min delay in core flow unless an evidence-based correction is needed and documented. Ensure target part is explicitly set in every synthesis call. Avoid broken Tcl multiline continuation; log exact resolved constraints and source files.

For combinational core report functional data-to-output, key-to-output (open only), and overall worst relevant data-path delay; for nonexisting paths report N/A with reason, not zero. Determine worst delay from valid paths, not simply largest negative slack where constraints differ. Record path endpoints, logic and routing delay components, constraint coverage, slack, path type and any route-boundary limitation. Use `report_timing`, `report_timing_summary -report_unconstrained`, `check_timing`, `report_drc`, route status and methodology reports if supported. Validate timing properties supported by Vivado 2023.2 and use a documented extraction fallback when absent. Do not infer Fmax for bare combinational circuits. An unexpected unconstrained path or invalid boundary estimate must remain visible and disqualify the corresponding comparison from final timing conclusions.

Registered fallback: use existing `vivado/wrappers/` and `registered.xdc` as starting points. Add an explicit wrapper execution mode to `scripts/vivado_matrix.py` and reporting Tcl (or separate Tcl) using the correct wrapper top, sources and constraints. Use the common 10 ns clock, registered data/key launch and output capture; measure register-to-register core paths rather than unchanged input-port-to-output-port report logic. Capture separately data-register-to-output-register, key-register-to-output-register, worst relevant path and WNS/TNS. Verify launch/capture endpoints, clock constraints, no pruning of relevant logic and matched wrapper treatment across original/open/activated. Record wrapper registers/control overhead independently. If internal vector generator is needed, ensure functional reachability and avoid artificial pruning; document overhead. Report achievable-frequency estimate only if justified by valid single-clock register timing. Do not compare wrapper totals directly with bare core totals. Keep OOC estimates and wrapper metrics clearly separate.

### 8.3 Power and SAIF corrections

Use `scripts/xsim_activity.py`, `vivado/tcl/xsim_activity.tcl`, and existing `vivado/activity/<top>/power_tb.sv` fixtures; verify timescale, stimulus width/order, plusargs, hierarchy and actual test PASS. Use identical benchmark data stimulus and documented 10 ns vector interval for power, distinct from functional simulation time. Use correct activation for activated circuit. For open core use existing deterministic random key workload and label it non-operational/open-core workload; do not silently tie keys to constants or claim it is equivalent to activated behavior. Preserve key workload seeds and hashes. Record period, toggle assumptions, voltage/temperature, device, and simulation window. Use per-top SAIF, correct `read_saif -strip_path` based on actual generated hierarchy; do not assume `power_tb/dut` matches all netlists. Verify annotations after both synthesis and route, record matched/unmatched nets and available coverage/confidence. Prefer mapped simulation activity where feasible when RTL SAIF mapping is poor. If activity mapping is unsuccessful, record it, report vectorless power separately with assumptions, and avoid claiming high-confidence activity-based results. Use `report_switching_activity` if supported; otherwise retain power diagnostics and note unavailable metrics.

Record total/static/dynamic power and logic, signals, clock, I/O, memory and other relevant components, with actual precision. Extract operating conditions, confidence and activity annotation coverage, or N/A with evidence. Static power may dominate; do not interpret equal rounded total estimates as proof of zero overhead. For zero or below-resolution baseline dynamic power, report absolute delta and N/A percentage. Distinguish estimated FPGA power from measured silicon power. Do not mix SAIF and vectorless rows as if equivalent experimental conditions.

### 8.4 Reports and collector

Validate `scripts/collect_vivado.py` on actual pilot reports, including the exact 2023.2 table labels, units, scientific notation, zero/blank/N/A cases, and missing/truncated files. Add tests for report parser failure and zero-denominator handling. Preserve raw reports and do not substitute fabricated values. Record stage-specific metrics validity rather than treating all metrics as valid if only one exists. Report LUTs (total, logic, memory), FFs, slices, BRAM and relevant I/O; OOC physical I/O N/A where appropriate. Save synthesis/route checkpoints where feasible; raw utilization, power, timing, DRC, route status and methodology/activity logs. Extract separate functional-data, key and overall relevant delay; retain logic/routing components and WNS/TNS as appropriate. Record actual clock constraints, activity type, coverage, tool, strategy, part, source/config hashes and warnings.

Overhead percentage = 100 × (variant - original) / original, computed only for compatible benchmark, stage, target, constraints, timing methodology and activity conditions. Keep original vs open primary, original vs activated supplementary. No division by zero; negative overhead allowed, explained by optimization. Compare separate timing categories explicitly; key delay has no direct original key-path counterpart. For overall delay comparison, use original worst functional path as the relevant baseline with definition clearly stated. Do not mix synthesis and route, wrapper and core, or unrelated workload rows. Produce per-benchmark tables and plots for resource, dynamic/total power and applicable delay. Use published ASIC averages only as context, not direct FPGA target values.

### 8.5 Full 27-case matrix after validated pilot

Run all three original cores and all 12 open + 12 activated designs using the same approved pilot methodology and target. Attempt route for all feasible cases. Use separate run IDs and output directories, independent timeout handling (existing Vivado default 1800 s may remain configurable), actual process exit codes and completion markers. Preserve partial synthesis metrics if routing fails; mark stage-specific failures and reasons. Do not label unsupported or invalid timing as successful signoff. Include wrapper runs separately when needed for defensible timing; do not count them as extra core configurations. Save actual measurements and graphs, not smoke-test results or paper values. If tools cannot execute in Codex's environment despite the owner's successful smoke tests, report the specific access issue and provide exact manual commands that use the verified installation. Do not mark missing metrics as measured.

Acceptance: validated pilot, all 27 synthesis attempts and applicable routing attempts/results, actual raw report evidence, explicit data/key/worst-path methodology, activity/coverage and limitations, comparable metrics/overhead tables and graphs. Any unresolved route/timing/power issue remains visible and prevents an unconditional final PPA-completion claim.

## 9. Status, provenance, reporting and portability corrections

Update `scripts/status.py`: remove the literal `Automated fixed-key recovery was excluded` and `Benchmark-wide fixed-key search was excluded` branches. Ingest actual Stage 7 and Stage 8 run summaries with explicit run IDs and configuration identity. Do not label missing rows as PASS. Distinguish historical runs, current runs, timeouts, incomplete, errors and blocked. Replace hardcoded Python/Yosys/Icarus version strings and `256-lane RTL` label (the supplied final packed run used 2048 lanes) with metadata from actual execution. Validate run metadata against current source hashes before indexing. Include benchmark/selection/vector/constraint/script hashes where relevant, solver version, actual seed, top, timestamps, simulator, mode and raw artifact path. A stale result must be explicitly STALE or excluded from current acceptance, with reason. Do not silently rewrite old records. Rebuild `docs/source_manifest.csv` for the corrected revision and retain pre-change hash snapshot. Verify every indexed artifact exists and every summary row links to the correct log; detect duplicates and incomplete matrix coverage. Distinguish verification status from research outcome (e.g. SAT recovery is a valid completed experiment, not necessarily desired security outcome).

Improve configurable paths, tool discovery, and per-stage timeouts throughout. Preserve original archive and benchmark provenance; update `docs/reuse_manifest.csv` with modifications and verification. Do not bundle unnecessary caches, transient bytecode or stale executables in source-only delivery; retain essential logs, waveforms, raw reports and checkpoints as appropriate. No destructive cleanup of historical evidence. Update requirements.txt only if required; record actual installed versions and solver backend, no unnecessary reinstall or upgrade. Use commands compatible with Windows CMD; if providing PowerShell commands, distinguish syntax. For Python entry points under subdirectories, ensure imports and project-root resolution work independently of current working directory, or clearly require canonical root. Verify launchers with paths containing spaces. Include exact commands for all corrected steps, a single configuration, full matrix and resume/retry of failed cases; do not provide placeholder paths without explaining substitution.

Update `README.md`, `docs/implementation_report.md`, `docs/threat_model.md`, `docs/attack_analysis.md`, relevant security READMEs, GUI import manifests, and final results index. Include a concise change log mapping each audit finding to changed files, tests, result evidence and residual issue. Keep source ownership and manual GUI workflow unchanged: Add Sources by reference, uncheck Copy Sources into Project, simulation vs synthesis filesets, correct top/constraints, update compile order and reset stale runs. User may begin small functional Vivado simulations in parallel; avoid editing canonical sources during an active run and do not treat independently generated GUI outputs as current until hashes match.

## 10. Required execution sequence and stop conditions

1. Read original specification, supplied paper and existing project reports. Snapshot source/selection hashes; audit current project against this correction document. Log planned changes; preserve validated files.
2. Repair tool launcher/environment helper and run preflight in actual execution environment. Confirm XSim, Vivado, Yosys and PySAT; record optional Icarus state. If a tool fails, isolate dependent tasks, continue independent ones, and document exact blocker.
3. Regress stages 1–5 and formal/equivalence controls. Resolve any demonstrated functional issue before dependent security or PPA experiments.
4. Run Stage 6 primary XSim tests, complete T1–T4 and compare independent metrics. Archive representative waves and current formal logs; if XSim timeout, report remaining coverage and rerun as feasible.
5. Restore Stage 7 mandatory experiments and run all 12 cases; restore Stage 8 mandatory bounded searches and run three G8 cases; re-run theory and preserve historical evidence. These tasks do not depend on successful Vivado PPA.
6. Correct Vivado report/constraint/SAIF workflow and run the C432 pilot (original/open/activated). Validate measurements and select documented core/registered timing treatment before launching full PPA matrix. If pilot fails, fix infrastructure first; do not multiply an invalid measurement across 27 runs.
7. Run 27-case matrix, applicable wrapper runs, collect reports, generate comparable tables/plots. Preserve actual error/timeouts and partial metrics.
8. Run final regression and provenance checks, rebuild status/report index, write correction completion report and exact remaining manual commands. Do not declare project complete if mandatory implementation is absent or evidence is missing. Distinguish completed implementation, executed experiments, and unresolved research/measurement limitations.

## 11. Acceptance matrix for final handoff

| ID | Requirement | Evidence required |
|---|---|---|
| C01 | Correct tool discovery and launch | Actual preflight logs for verified paths, version, smoke controls, exit codes |
| C02 | Baseline preserved | Before/after hashes, unchanged 12 selections, documented justified modifications |
| C03 | Basic HDL and memory | IDKLL/gate/memory/C17 XSim self-checks, representative waveforms or explicit capture instructions/status |
| C04 | Benchmark generation | Correct three originals and 12 open/12 activated designs, deterministic nested manifests and counts |
| C05 | Functional verification | 12 T1 zero mismatch, complete T2/T3/T4 coverage, X/Z checks, cross-check results, actual XSim evidence |
| C06 | Formal verification | Current independent proofs, controls, explicit status for every applicable check; no stale claims |
| C07 | Conventional fixed-key SAT | 12 actual attempts, solver logs/DIPs/time/stop status and independent candidate validation |
| C08 | Brute-force evaluation | Small exhaustive tests and three 65,536-key bounded experiments, exact accounting and witness/validation evidence |
| C09 | Theory/limitations | Published and corrected equations, labeled theoretical comparisons, threat assumptions, prior memory-aware evidence |
| C10 | Vivado pilot | Original/open/activated C432 G8 pilot, verified report parsing and documented timing/activity validity decision |
| C11 | Hardware evaluation | 27 core synthesis cases and applicable route attempts, separate wrapper fallback when needed, raw reports and comparable PPA results |
| C12 | Accurate status and documentation | Current hash-validated results/status.csv, no exclusions, run metadata, change log, exact commands, GUI source manifests, residual limitations |

For every acceptance row use `PASS`, `FAIL`, `PARTIAL`, `TIMEOUT`, `BLOCKED`, `NOT_RUN` or `STALE` with a precise reason and evidence path. For attack results retain the more specific research-outcome labels separately. A timeout is an honest attempted experiment, not a successful proof; report the distinction in final status. A successful small tool test establishes availability, not validity of all project runs. No aggregate percentage may hide a mandatory missing experiment.

## 12. Final deliverables and response format

Maintain the existing canonical `GateLock_Base_Paper/` tree. Add only needed files and folders; proposed paths for new outputs are `security/sat/`, `security/bruteforce/`, `results/sat/<run-id>/`, `results/bruteforce/<run-id>/`, `docs/evidence/legacy/`, and `docs/correction_report.md`. Existing conventions can be retained if the same artifacts and documented paths are provided. Keep original specification unchanged; place this correction specification in `docs/` as supplement. Include a machine-readable correction status table and updated `results/status.csv`. Provide runnable scripts rather than placeholders, tested single-case and matrix commands, dependency/config instructions, and explicit manual fallback commands. Do not alter the owner’s separate Vivado project.

In final response to owner provide: (a) summary of changed/new/preserved files; (b) test commands and actual outcomes with log paths; (c) coverage counts for XSim, formal, SAT, brute force, synthesis and route; (d) actual PPA methodology decision and limitations; (e) unresolved issues and exact next steps; (f) final acceptance matrix status. Do not claim resistance to all attacks, exact ASIC reproduction, physical tamper resistance, or physical FPGA measurement. Do not proceed to greedy novelty until owner approves the completed base-paper baseline.

## 13. Scope clarifications and remaining uncertainty

This correction specification is based on the original Markdown requirements, the prior audit of the supplied generated archive, and the owner's successful toolchain test logs. The original project remains unmodified by preparation of this document. The owner has verified local toolchain operation, but Codex process access, full benchmark XSim runs, large Icarus compilation, accurate OOC boundary timing, SAIF coverage, and actual PPA reports still require verification. The registered-wrapper fallback, run-directory names, configurable launcher design and suggested brute-force timeout are operational recommendations within the agreed scope, not a change to the benchmark or security methodology. If implementation discovers a material conflict with the original specification, document it and avoid unapproved design changes. The two mandatory practical security experiments remain limited to the provided synthetic benchmark circuits. No additional software is presently required based on the owner smoke tests; if an actual missing dependency is demonstrated, report it before installation.
