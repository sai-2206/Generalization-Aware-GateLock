# GateLock — Project Implementation Specification

**Hardware Security and Trust | Base-paper reproduction | Revision 1.0 | 27 November 2026**

**Audience:** OpenAI Codex and the project owner. **Purpose:** normative build, verification and reporting instructions. This is a specification, not a claim that the new implementation has been executed. The Markdown file is the authoritative machine-readable document; a formatted copy, if supplied, is for convenient reading.

## 1. Authority, scope and decision rules

Implement the nine stages below before introducing the previous greedy/fault-impact selection novelty. The reference is V. S. Rathor et al., “GateLock: Input-Dependent Key-Based Locked Gates for SAT Resistant Logic Locking,” IEEE TVLSI, vol. 32, no. 2, Feb. 2024, pp. 361–371, DOI 10.1109/TVLSI.2023.3340350. Inputs are the supplied PDF and `Gate_LOCK_HST (2).zip`. Preserve both unchanged. Use the paper for the original algorithm and this specification for the deliberately reduced experimental scope. Document divergences; never manufacture results or silently alter requirements.

**Mandatory:** original IDKLL example; all six locked gates; input-dependent LUTs; random gate replacement; C17 functional demonstration; C432, C880, C1908 with 8/16/32/64 replacements; simulation, formal equivalence, conventional fixed-key SAT, bounded practical brute force, mathematical security comparisons, Vivado resource/power/timing evaluation. All HDL hardware is Verilog/SystemVerilog; Python supports generation, SAT, mathematical analysis and results only. Vivado is the primary RTL simulation and FPGA evaluation environment.

**Out of scope:** greedy selection (retain separately for later novelty); full ISCAS/ITC suite; Cadence/Nangate45 ASIC reproduction; independent implementation of SARLock, ASB, TTLock, CAS-Lock, SAS; implementation of all attack variants; mandatory physical board deployment. Do not claim universal SAT resistance or exact ASIC numerical reproduction.

**Defaults requiring explicit acknowledgment, not previously explicit owner approval:** use mixed eligible two-input gates (recommended Option A), nested random selections, one seed initially (default 1), Artix-7 xc7a35tcpg236-1, 10 ns registered-wrapper target, 300 s SAT timeout, and 20,000 reproducible functional vectors. Record these in configuration and expose overrides. The owner agreed to the nine-stage plan generally but did not explicitly select the gate-type option. Mixed selection is the only proposed policy that preserves direct replacement and the full requested matrix without normalization; treat it as the working default and disclose it before generation. Do not normalize to NAND-only, truncate 64 replacements, or substitute a benchmark without owner approval. If a mandatory input is missing, implement unaffected stages and report BLOCKED for dependent runs.

## 2. Initial audit and reuse policy

Before writing new project files, inventory every archive member and classify source, benchmark, testbench, script, report, generated/cache, and obsolete duplicate. The archive inspected for this specification contains 1,132 entries including directories; count files separately. Extract safely to a staging directory inside the new project (reject absolute paths, traversal, unsafe links); do not overwrite the original archive. Read relevant sources and dependencies; compare duplicate versions by SHA-256 and semantics. Record relative archive path, hash, purpose, disposition (REUSE / MODIFY / NEW / ARCHIVE ONLY), target path, rationale and verification result in `docs/reuse_manifest.csv`. Keep legacy results as historical, never present them as new results. Avoid copying Vivado caches, .runs, .sim databases, .Xil, duplicate RTL, executables or machine-specific paths into active source trees.

| Candidate in archive (relative to Gate_LOCK_HST/) | Disposition and required action |
|---|---|
| `Gate_lock/Gate_lock.srcs/sources_1/new/locked_{and,nand,or,nor,xor,xnor}.sv` | REUSE after truth-table check. Canonical library; use named connections. XOR port declaration order differs. |
| `Gate_Lock_claude/c17/{c17_orig,c17_locked,c17_gatelock_top,key_mem,tb_c17_gatelock}.sv` | REUSE design/memory; MODIFY testbench for exhaustive and independent checks. |
| `Gate_Lock_claude/c432.bench`, `Gate_Lock_claude/c880.bench` | REUSE original benchmark inputs after parser and hash checks. Compare copies under study folders. |
| `Gate_Lock_claude/gatelock_locker.py` (also study copies) | MODIFY: robust parsing, nested selection, 64 gates, general CLI, reproducibility, full verification and manifests. |
| `Gate_lock/Gate_lock.srcs/sources_1/imports/designs/gl_key2.sv` and `Gate_Lock_claude/locked/gl_key2.sv` | REUSE one verified canonical distributed memory. |
| `Gate_Lock_claude/c432_study/scripts/gl_sat.py`, `gl_sat_a5_corrected.py`, `gl_miter.py`, `gl_miter_a3.py` | Audit and adapt only validated logic; do not assume newest filename is correct. |
| `Gate_Lock_claude/c880/c880_sat_attack_package/scripts/gl_sat_c880_const.py` | Candidate for generalized conventional SAT flow; check solver encoding, fixed key semantics and oracle separation. |
| `Gate_Lock_claude/c880/c880_memory_aware_sat_package_xorfix/scripts/gl_sat_c880_memory.py` and `c880_formal_equivalence_positive_cnf/scripts/verify_memory_equivalence_positive.py` (under c880) | ARCHIVE ONLY for extended threat model; preserve historical caveat. May reuse independently verified CNF primitives. No mandatory new memory-aware attack. |
| Existing greedy scripts, studies, reports and older Vivado projects | ARCHIVE ONLY; do not import into baseline experiment. |
| C1908 BENCH; basic Figure 1 demo if absent; consolidated tests, manifests, Tcl, result scripts | NEW or acquire as described below. |

Actual source inspection confirms the six assign expressions, C17 LUT INIT, distributed LUT and candidate counts. The earlier archive contained multiple SAT revisions including XOR corrections; revalidate all reused encoders with truth tables and independent formal tests. Do not assume stored reports constitute fresh runs.

## 3. Project layout and source ownership

Create `<provided_working_directory>/GateLock_Base_Paper/` only. Use relative paths, portable Python pathlib, Tcl path normalization, and no absolute user-specific paths. Suggested layout is normative by responsibility; exact helper filenames may vary if documented.

```text
GateLock_Base_Paper/
  README.md                  # exact setup/run/import commands and status
  config/project.json        # sizes, seeds, device, vectors, timeouts
  docs/                     # specification, reuse manifest, decisions, threat model
  reference/                # paper pointer/hash, source provenance
  legacy/                   # selected historical evidence, never in compile list
  rtl/idkll_example/         # Stage 1 original, locked, memory, top
  rtl/gates/                 # one canonical copy of each locked_*.sv
  rtl/memory/                # gl_key2.sv; C17 key_mem only once
  rtl/c17/                   # original, locked, activated C17
  benchmarks/original/       # c432.bench, c880.bench, c1908.bench
  generated/<benchmark>/    # <name>_orig.sv and per-size g08/g16/g32/g64/
  manifests/                # selected gates, ports, hashes, source lists
  verification/tb/          # basic, gates, memory, C17, generated benchmark TBs
  verification/formal/      # miter scripts and proof commands
  security/sat/             # conventional fixed-key evaluation
  security/bruteforce/       # small/16-bit bounded exhaustive tests
  security/theory/           # calculations and literature analysis
  vivado/constraints/        # common XDC and wrapper constraints
  vivado/wrappers/           # optional/common registered wrappers
  vivado/tcl/                # report and non-project batch scripts
  scripts/                   # audit, generate, validate, run, collect, plot
  results/{simulation,formal,sat,bruteforce,theory,vivado}/
  requirements.txt          # tested Python packages/versions
```

Do not create or modify the owner's separate interactive Vivado .xpr directory unless explicitly requested. Tcl batch experiments may create transient run/checkpoint files under a designated `results/vivado/work/` or a user-supplied scratch directory, not the manually maintained .xpr. Provide source manifests for each top and simulation fileset. Never include legacy or duplicated modules in a compile list. Archive results with run IDs and source hashes; do not silently overwrite previous results.

## 4. Stage 1 — Basic IDKLL example

Reference: Section IV-A, Figs. 1–2 and Table II. Reproduce Fig. 1(a)'s original XOR function (truth vector 0,1,1,0 in AB order 00,01,10,11), its locked circuit, and Fig. 2's lookup/activation. The intended locked expression is `(~K1 & B) | (K1 & ~A & ~B) | (K2 & ~B)`; verify against the actual figure and deterministic Fig. 2(b) before use. Do not copy an ambiguous OCR overbar. Partition AB by A; valid key 00 for A=0 and 11 for A=1. Generate `idkll_original.sv`, `idkll_locked.sv`, `idkll_key_memory.sv`, `idkll_top.sv`, `tb_idkll.sv` (or reuse verified equivalent files). Expose A,B,K1,K2 and Y separately in the locked module. Activated top internally generates K1,K2. Exhaustively check 16 (AB,key) combinations, four correctly activated cases, and fixed-key validity for each of four keys. Reproduce Table II's illustrative elimination sequence (DIPs 01,10,11), distinguishing a chosen teaching sequence from solver-selected DIPs. Preserve waveforms and truth-table CSV; save Vivado RTL schematic instructions. Acceptance: all deterministic truth values match, all activated outputs match, no globally correct constant key for this example.

## 5. Stage 2 — Six locked gates

Reference: Fig. 3, Tables III and IV. Preserve canonical modules and named ports A,B,K1,K2, output Y1–Y6. No random or X outputs in the synthesizable library. `~` is single-bit complement; `&` AND, `|` OR. The table below is grounded in the existing six source assignments.

| Module | Output | Required Boolean expression |
|---|---|---|
| locked_and | Y1 | `(K2 & ~A) | (K2 & B) | (~K1 & A & ~B)` |
| locked_nand | Y2 | `(~K1 & ~A) | (~K1 & B) | (K2 & A & ~B)` |
| locked_or | Y3 | `(K2 & ~B) | (K2 & A) | (~K1 & ~A & B)` |
| locked_nor | Y4 | `(~K1 & A) | (~K1 & ~B) | (K2 & ~A & B)` |
| locked_xor | Y5 | `(~K1 & B) | (K2 & ~B) | (K1 & ~A & ~B)` |
| locked_xnor | Y6 | `(~K1 & ~B) | (K2 & B) | (~K2 & A & ~B)` |

**Source discrepancy:** Fig. 3 caption prints the OR final literal as complemented K2 and the XOR final literal as complemented K1; the existing RTL uses complemented K1 for OR and uncomplemented K1 for XOR, consistent with the deterministic Table IV and the intended key behavior. Verify visually against the diagram and Table IV, document discrepancy; do not blindly transcribe caption. Table III's don't-cares are design choices, not simulation X values. A=0 uses 00, A=1 uses 11. For each gate test all 16 patterns and assert deterministic expected outputs against an independently encoded truth table. For each fixed key count correctness across AB and assert no key achieves 4/4. Assert all six activated gates achieve 4/4. Save 96 checks, six truth tables, simulator logs/waves, and schematic instructions. If a paper-versus-code mismatch remains, report it rather than silently changing gate logic. Optional alternative key pair 01/10 demonstration is not mandatory; it would require a corresponding rederived locked function and verification, not simply changing INIT.

## 6. Stage 3 — LUT key memory and trust boundary

Use combined LUT for C17 and distributed LUT for larger benchmarks. C17 existing `key_mem` is a 4-row x 4-bit table addressed by `{n1,n2}`; INIT=16'hFC30. Address 00→0000, 01→0011, 10→1100, 11→1111; output concatenation `{k10_1,k10_2,k16_1,k16_2}`. Keep G10's A=n1 and G16's A=n2 (verify actual connections in source). Validate all four rows and all C17 inputs.

For each replaced gate i, instantiate `gl_key2 #( .INIT(INITS[4*i +: 4]) )` with local first input A (from the actual circuit, including upstream locked outputs). `row = a ? INIT[3:2] : INIT[1:0]`; `k1=row[1]`, `k2=row[0]`. GOOD_INIT=4'b1100; BAD_INIT=4'b0011 (swap rows). No clock or feedback. For G gates, activation parameter INITS is 4G bits; locked external key port is 2G bits. Key[2*i]=K1, key[2*i+1]=K2. Document that numerical display of the packed vector is not textual K1K2 ordering unless explicitly decoded. Use named connections, preserve A/B ordering, and test all 16 INIT values for both addresses in a memory unit TB. Activation's correct setting must not depend on the golden circuit's internal signals.

| Replacements G | Key input bits | Logical LUT content bits |
|---:|---:|---:|
| 8 | 16 | 32 |
| 16 | 32 | 64 |
| 32 | 64 | 128 |
| 64 | 128 | 256 |

With GOOD_INIT, K1=K2=A; synthesis can remove memory and restore original functionality. These are logical table bits, not guaranteed physical storage. Hardcoded ROM is not tamper-proof and published uniform mapping is inferable if structure is known. Paper Sec. IV-A(2) assumes trusted memory, excludes detailed security and overhead evaluation. Keep original, locked/open, and activated netlists separate; primary SAT input excludes memory/manifest, and primary hardware cost includes locked-core separately. Optional programmable LUT or preservation attributes are not required and must not replace baseline.

## 7. Stage 4 — Random selection and generation

Parse the original BENCH netlist without restructuring. Preserve primary input/output order, all gates, fanout and arity. Support AND/NAND/OR/NOR/XOR/XNOR at original arities, NOT/INV and BUF/BUFF; reject unsupported syntax, duplicate drivers, undefined nets, cycles, duplicate ports, key-name collisions and invalid arity. Topologically sort if needed; preserve source line identity. No silent skipped lines. Validate original HDL versus independent BENCH semantics. Gate pool consists ONLY of original two-input AND/NAND/OR/NOR/XOR/XNOR. No NOT, buffer or multi-input replacement, no gate duplication, no decomposition, no greedy ranking. Randomly shuffle a stable candidate order once per benchmark and seed using a documented PRNG (Python random.Random with stable integer/string seed, never process-randomized hash). Use prefixes of 8/16/32/64 for nested configurations. Prior script includes G in seed, so modify it. Fail explicitly if fewer than 64 eligible gates. Use same stable gate index for each prefix. Each selected gate becomes matching locked gate, same A,B and output; all other original gates unchanged. Generate plain BENCH locked expression expansion from the canonical library, with unique internal names, explicit keyinput0..2G-1, no trusted memory. Verify expanded BENCH and locked RTL for arbitrary data/key values via independent equivalence. Do not pass private selection manifest to SAT solver; maintain it for experiment provenance only.

For each benchmark, produce `<name>_orig.sv`; each G produces `<name>_g<G>_open.sv`, `<name>_g<G>_top.sv`, `<name>_g<G>_locked.bench`, `tb_<name>_g<G>.sv`, `selection.json`, `source_list.txt`, and port-map manifest. Preserve source names/indices, original output, type, A/B nets, key indices, RNG seed, netlist hash and selected order. Activated top may instantiate gate logic directly using local LUTs rather than open core wrapper if required to expose internal A signals; prove both represent the same selected gate structure. Record source and tool versions, deterministic input vector seed; rerunning identical inputs produces identical generated source and selection manifest. Additional seeds (e.g. three total) optional after initial results; do not cherry-pick seeds based on successful UNSAT or low overhead.

## 8. Stage 5 — Benchmarks and experimental matrix

C17 is functional demonstration only (no mandatory main SAT/PPA matrix). Reuse original C17 six-NAND circuit, lock G10 and G16 with two key bits each; exhaustively verify all 32 inputs; small brute-force test also required by Stage 8. C432, C880 and C1908 are the main ISCAS-85 designs. No C499 or large sequential/ITC circuits in mandatory scope.

| Benchmark | PI / PO | Candidate pool evidence | Required G / key bits |
|---|---|---|---|
| C17 | 5 / 2 | Two designated NAND replacements | 2 / 4 (demo) |
| C432 | 36 / 7 | 64 NAND2, 19 NOR2, 18 XOR2 = 101 | 8/16, 16/32, 32/64, 64/128 |
| C880 | 60 / 26 | 105 AND2, 60 NAND2, 29 OR2, 61 NOR2 = 255 | 8/16, 16/32, 32/64, 64/128 |
| C1908 | 33 / 25 | Not found in ZIP; validate downloaded netlist | 8/16, 16/32, 32/64, 64/128 |

Counts are for supplied BENCH representations; C880 contains 383 parsed gate assignments including 26 buffers. C432 has 160. C1908 conventionally has 880 gates; representation may vary. Verify actual input/output order and counts. Single NAND2 policy cannot select 64 in C880; no single supported type satisfies 64 in both C432 and C880. Mixed pool is the closest direct reproduction and uses existing six modules. Validate C1908 capacity before generating; if insufficient report blocker, do not silently change the benchmark. Deliver 12 locked and 12 activated variants plus 3 original cores (27 hardware configurations), plus C17 and unit examples. C17 excluded from main PPA and SAT tables; report its brute-force data separately.

## 9. Stage 6 — Functional simulation and formal verification

Vivado XSim is the primary simulator. Provide self-checking SystemVerilog benches, no manual waveform inspection as sole evidence. Use a common deterministic input-vector file per benchmark and seed, shared across all G and configurations. Generate at least 20,000 binary vectors of exact PI width; no 32-bit truncation for C432/C880. Include all-zero/all-one and reproducible random vectors, state whether directed vectors count toward total. Wait for combinational settling (e.g. #1 ns with timescale 1ns/1ps); use case inequality and fail separately on any X/Z. Keep bench constructs outside synthesis filesets.

| Test | Required behavior and metrics |
|---|---|
| T1 | Original vs activated GOOD_INIT for all vectors. Zero vector/bit mismatch; nonzero exit/fatal on mismatch or X/Z. |
| T2 | All memories BAD_INIT. Count vector and bit corruption; zero corruption is a valid measured finding, not a correctness pass/fail criterion. |
| T3 | Exactly one BAD_INIT at a time, every selected gate i, all others GOOD_INIT. Per-gate vector/bit counts, mean, min, max; not only gate 0 (legacy script limitation). |
| T4 | Open core under fixed all-zero, all-one, alternating and seeded random key patterns. Record each pattern and corruption; do not label a pattern globally invalid until verified. |
| T5 | Formal miter original vs correctly activated for every binary PI assignment. SAT gives counterexample; UNSAT means equivalent. |

Use 32 exhaustive C17 inputs and small exhaustive stage tests. For bit corruption sum popcount of XOR across output bits; VC=100*mismatch_vectors/N; BC=100*mismatch_bits/(N*PO). Record numerator, denominator, seed, test, gate index or key, elapsed time, logs. Use identical vectors for comparisons. Produce waveforms (WDB/VCD as supported) for representative correct/wrong cases and CSV for complete data. Avoid huge waveform dumps on all T3 iterations by default. Correctness is mandatory; corruption need not be monotonic or positive for every selected gate.

Formal: use Yosys SAT or validated CNF with PySAT (Yosys recommended independent RTL proof). Build miter with symbolic shared PI and OR of per-output XORs. Prove mismatch=0 or check satisfiability of mismatch=1. Independently verify the RTL/BENCH mapping; test CNF encodings exhaustively for all gate types/arities including XOR/XNOR parity, complement, buffer, NOT, and locked functions. No shared-output variable aliasing or inverted polarity errors. Use known equal/unequal controls. For every main configuration and C17 report PASS_EQUIVALENT, FAIL_COUNTEREXAMPLE, TIMEOUT or ERROR; never report timeout as equivalence. Include counterexample input/output if failure, solver/version/time and source hash. A sampled simulation is not a proof. Rerun after source changes.

## 10. Stage 7 — Conventional SAT evaluation

Paper Sec. V-B, Fig. 5 and Table V. This is the first of only two mandatory attack implementations. Use only locally supplied benchmark designs, open locked netlist and original reference circuit as oracle. Model one fixed 2G-bit key across all observations; no access to activated key table or private manifest in attacker model. Run every one of 12 main configurations. A standard distinguishing-input experiment must use a real SAT solver (not random sampling, fabricated outputs or key enumeration mislabeled SAT). Record DIPs, iterations, solver/CPU and wall time, stop reason, and independently validate any candidate. Use default 300 s per configuration as configurable time limit; count iterations consistently and record convention. Distinguish inconsistent accumulated key constraints (UNSAT_FIXED_KEY), no remaining distinguishing input with surviving candidate (candidate requires global equivalence validation), recovered globally equivalent fixed key (RECOVERED_EQUIVALENT), candidate not equivalent (RECOVERY_FAILED with counterexample), TIMEOUT and ERROR. Never equate an UNSAT miter between two candidates with impossibility of key recovery. Check globally against original oracle using independent miter. Report actual outcomes even if a fixed key exists, since internal masking may allow one at circuit level. Do not select another seed to hide recovery.

Reference values for comparison only (iterations / seconds, both key widths reported UNSAT in paper Table V): C432 16-bit 8/0.023494, 32-bit 5/0.19515; C880 16-bit 2/0.022509, 32-bit 1/0.011458; C1908 16-bit 1/0.017569, 32-bit 1/0.016471. Check transcription directly against supplied Table V before publication; do not expect equal runtime or iteration counts. No mandatory memory-aware rerun; archive old memory-aware results and report that they suggest functional recovery under more informed assumptions. Do not interpret conventional failure as all-attack immunity. Paper's assumed hidden mapping is stronger than uniform published local mapping used here.

## 11. Stage 8 — Brute force and theoretical security (final simplified scope)

Only two actual attack types are mandatory across the project: conventional SAT (Stage 7) and fixed-key brute force (this stage). No new attack frameworks. Stage 8.1 documents threat model: attacker sees open locked netlist, PI/PO, key width and oracle behavior; trusted LUT contents/mapping assumed inaccessible in paper model. Clarify that our static parameter memory is not physically protected and known architecture weakens that assumption. Discuss limitations of the constant-key model.

Stage 8.2: exhaustive fixed-key experiments for Stage 1 example, each of six locked gates (four keys and four inputs each), C17 (16 keys and 32 inputs), and attempt each G=8 main benchmark (65,536 keys each). Use RTL testbench for small designs; efficient automated evaluation for 16 bits, using validated circuit model or batched RTL simulation and formal checking of survivors. Test deterministic vectors and reject a key on first mismatch. Every candidate must be enumerated or accounted for; count rejected, surviving sampled, formally rejected, proven equivalent, unevaluated/timeouts. All 65,536 rejected with witnesses is proof no fixed key works; survivors require formal equivalence before labeling valid. Set a configurable practical runtime limit; if incomplete, report INCOMPLETE and exact counts, not a security pass. Do not enumerate 32/64/128-bit spaces. C17 remains a small functionality/brute-force demo, not a main benchmark SAT/PPA case.

Stage 8.3: theoretical calculations only. Conventional fixed-key space b=2^k; Anti-SAT model in paper Eq.2 lambda=2^(k/2). Paper Eq.3 PC=sum_{i=1..b} b!/(b-i)!; printed Eq.4 b!*sum_{r=1..b-1}1/r! omits r=0. Report both published and mathematically corrected PC=b!*sum_{r=0..b-1}1/r!, and Total=b+PC; increased attempts=PC under authors' model. Reproduce Table VI for k=2,4,6,8,10,12,14,16 with n=k/2, m=8 and the exact column models as displayed (SARLock 2^k, ASB 2^n, TTLock 2^k, CAS 2^n, SAS (2^n+m)/2, GateLock published expression). Explicitly flag paper rounding/model discrepancies. For k=16,32,64,128 also provide fixed-key spaces and log10 of permutation estimate using arbitrary precision/log-factorial or Stirling with error bound; for huge b do not materialize factorial or loop to b. Distinguish log10(search space) from search space itself; publish assumptions, approximations and units. No claim this counts actual minimum attacks, or that SAT iterations and brute-force attempts cost equally. The local distributed architecture has 4G logical memory bits, hence at most 2^(4G) possible unconstrained table-bit assignments in a known-address model, not the authors' permutation lower bound. This is a limitation explanation, not a new attack requirement.

Stage 8.4: reuse Stage 6 T1–T4 results for corruption analysis; no duplicate runs. Stage 8.5: short literature-only discussion of key sensitization, removal, App-SAT, double-DIP, bypass, signature-based SAT, bit-flipping, FALL, IFS/KBM: objective, authors' rationale, and NOT EXPERIMENTALLY TESTED. SARLock, ASB, TTLock, CAS-Lock and SAS are comparison locking techniques, not attacks to implement. Preserve prior memory-aware results separately and qualify threat model; no fresh mandatory extended attack. Deliver `threat_model.md`, `attack_analysis.md`, brute-force logs/CSV, theoretical script, published-vs-corrected comparison CSV and log-scale plots. No invented runtime or attack resistance.

## 12. Stage 9 — FPGA resource, power and timing evaluation

Replace paper's Cadence RTL Compiler / Nangate45 ASIC overhead experiment with Vivado FPGA methodology. Target same Artix-7 part for all cases (default xc7a35tcpg236-1). No ASIC area in µm² or equivalence to paper numbers. Use identical tool version, synthesis/implementation strategies, constraints, clock, activity, voltage/temperature and report settings. Capture part, version, settings and run hashes. Primary comparison: original vs locked/open core; supplementary activated design cost (may simplify). 3 originals + 12 locked + 12 activated = 27 configurations. Run synthesis for all; attempt place and route where feasible. Save separate post-synthesis and post-route records; do not compare one stage against another as if equivalent. No required bitstream or physical FPGA measurement. Basys 3 I/O capacity is insufficient for direct full key and data ports. Use out-of-context flow for core measurements (avoid package I/O constraints); if routed OOC unsupported, use a controlled registered/internal wrapper and document it. Never fabricate pin assignments or suppress genuine errors.

**Resource measurement:** synthesize combinational cores separately; extract LUTs used as logic, LUTs as memory, total LUTs, FFs, slices, BRAM and I/O where relevant. OOC lacks physical package I/O measurements; mark N/A. Normal optimization primary; optional KEEP/DONT_TOUCH experiment labeled separately. Record actual primitive counts and whether activation collapsed. Do not compare wrapper totals to core-only baseline. Use `report_utilization` at both stages; placed slice count is a physical implementation measure.

**Timing:** combinational logic has no inherent Fmax. For direct core paths, use consistent explicit virtual-clock/input/output delays or max-delay constraints, report worst relevant data path and logic/routing components, verify paths are constrained. For registered-wrapper experiments use a common clock (initial 10 ns), input/key launch and output capture registers and equivalent environment. Use OOC or compact internal interfaces rather than hundreds of physical pins. Report core-only and wrapper figures separately; key-register count differs by G, report separately. If using internal vector generation or signature capture, avoid pruning/constant folding of functionality, and separate generator/control cost. Timing paths must include relevant functional/key paths; report worst data-to-output and key-to-output separately if possible, setup WNS/TNS for registered runs, and clock period. Fmax estimate only from appropriately constrained single-clock register paths; do not infer Fmax from arbitrary unconstrained WNS. Report unconstrained paths as errors/limitations; record failed timing closure without hiding. Use `report_timing_summary`, `report_timing`, `check_timing`, `report_drc`, route status, and methodology checks where supported. Post-route actual routing delays are preferred final estimates.

**Power:** use `report_power` for each stage; record total, static, dynamic and logic/signal/clock/I/O/memory components, confidence, activity coverage, voltage, temperature and frequency. Use common deterministic stimulus at specified rate (e.g. one vector per 10 ns for power runs; functional #1 ns is separate). For activated cores use correct LUTs. For open-core activity, choose and document a consistent key workload (e.g. deterministic random external keys; label non-operational locking workload). Do not equate open-core power with correctly activated power; report both and explain extra toggling. Prefer SAIF generated with XSim and `read_saif` with correct hierarchy/strip path; use post-synthesis/post-route simulation activity where feasible; verify matches/unmatched nets and confidence. If SAIF unavailable or coverage low, report vectorless estimates separately with assumptions, not as measured power. Exclude I/O/wrapper contribution from core comparison where available or report explicitly. Static power may dominate small cores; if dynamic baseline zero/below precision, overhead N/A, report absolute delta. No claim of silicon-measured power.

**Overhead:** 100*(locked-original)/original separately for LUTs, dynamic power, total power and relevant delay, with units, matching stage and workload. Activated vs original separately. Negative overhead is allowed and explained by optimization; zero denominator N/A. Paper's reported 128-bit average 1.43% ASIC area, 1.08% power, 3.6% delay is context only, not target or direct numerical comparison. Produce separate tables per benchmark and plots vs G, plus raw reports. Use `report_switching_activity` if supported in installed version (check `help`, otherwise use power report/activity diagnostics). Do not mark a report as generated until it exists and contains valid metrics.

## 13. Separate Vivado and Codex directories (approved workflow)

This is technically appropriate and recommended. Canonical source is the Codex project folder; Vivado directory owns .xpr, fileset metadata, runs, checkpoints, waveforms and generated data. In Vivado create RTL project, select part and Add Sources from canonical folder. **Uncheck Copy Sources into Project** for both HDL and XDC; use referenced files so edits propagate. Simulation sources go in sim_1; design RTL in sources_1; XDC in constrs_1. Select SystemVerilog for .sv; set synthesis top to chosen original/open/activated/wrapper, simulation top to matching TB. Use per-configuration source manifest; never add entire archive recursively. Verify compile order and named ports, and avoid duplicate module definitions. Use one top per run or separate filesets; reset old run after changing top/constraints. Keep absolute paths stable or re-link after moving directory. Source changes are detected by Vivado, but an open elaborated design or completed run can be stale. Refresh/reload sources, update compile order, restart simulation/relaunch elaboration, reset synthesis and implementation and rerun. For new/renamed/deleted files update fileset references; content edits to referenced files usually need no re-add. If using copied sources instead, manually replace/update local copies and compare hashes; never edit both versions. Do not copy Vivado-local edits back silently; make corrections in canonical Codex source. Archive results with hashes and exact top, file list and timestamp; invalidate prior results when source/config changes. Tcl helpers should print resolved source paths and top, report missing sources before build, and work with manual GUI or optional batch flows. Keep project directory outside canonical source tree (e.g. working directory sibling `GateLock_Vivado/`). Do not write .xpr into Codex folder. Reference files can be used across several Vivado projects, but avoid concurrent edits during a run. Use version control or backups for canonical sources, not bulky generated cache files.

Manual workflow: create project → add only manifest RTL by reference → add matching testbench as simulation source → choose sim top and run behavioral simulation → inspect transcript PASS and waves → choose correct design top/constraints → run synthesis → export reports → run implementation when feasible → export post-route reports → collect under canonical results with metadata. For batch use documented `vivado -mode batch -source <script> -tclargs ...` commands and explicit output path; do not mutate manual .xpr. See AMD UG895 remote-source instructions and UG906/UG907 guidance listed in Section 16.

## 14. Prerequisites and acquisition checklist

| Item | Required? | Availability/action |
|---|---|---|
| Base paper PDF and ZIP | Mandatory | Already provided; preserve originals. |
| C17 RTL and C432/C880 BENCH | Mandatory | Found in ZIP; audit/reuse. |
| Original C1908 BENCH | Mandatory | Not found in ZIP. Obtain unmodified ISCAS-85 c1908.bench; record source, license/terms, hash; validate 33 PI/25 PO and >=64 eligible gates. If only Verilog available, obtain BENCH rather than silently remapping. |
| Vivado with Artix-7 device support, XSim | Mandatory | User has Vivado workflow; verify installed version, license/device support and executable path. Not bundled in ZIP. |
| Python 3 (recommend 3.10+), pip, venv | Mandatory | Verify host; used for automation. |
| python-sat (PySAT) or compatible existing solver | Mandatory for SAT | Install `python -m pip install python-sat` in venv; verify chosen backend with known SAT/UNSAT tests. No need for separate MiniSAT binary if package backend works. |
| Yosys | Recommended | Independent RTL equivalence; obtain separately if absent (e.g. WSL or supported Windows build). Validated CNF proof fallback acceptable if RTL/BENCH equivalence is independently checked. |
| matplotlib | Recommended | Plot generation; install if needed, standard CSV/JSON otherwise. |
| Icarus Verilog/GTKWave | Optional | Secondary simulation/waveform viewing, not replacement for required Vivado evidence. |
| Basys 3 board/XDC | Optional | Physical demo outside required scope; no board needed for OOC PPA. |
| Cadence, Nangate45, OpenSTA/OpenROAD | Not required | Explicitly excluded for revised FPGA-only evaluation. |
| Additional attack libraries, other locking RTL | Not required | Literature-only comparisons. |

Provide exact tested dependencies in requirements.txt, preflight script (Python version, solver backend, optional Yosys, Vivado availability, files/hashes and candidate counts) and platform notes for Windows/PowerShell and Linux where practical. If Codex environment cannot run Vivado, generate validated scripts and exact manual steps; mark Vivado execution NOT_RUN and do not claim passed. Obtain benchmark from a reputable repository; do not use a locked/generated variant as original.

## 15. Execution order, deliverables and acceptance gates

Run preflight and audit → stages 1–3 unit tests → parser/selection regression → benchmark import and 12 variants → stage 6 simulation and formal checks → stage 7 SAT → stage 8 brute force/theory → stage 9 Vivado reports → final consistency review. Stop dependent experiments on functional failure, while preserving diagnostics. Report security outcomes rather than enforce expected attack failure as build pass. Rebuild generated artifacts if source hashes differ.

| Stage | Completion evidence |
|---|---|
| 1 | Exact example truth table, 16 patterns, dynamic/fixed-key checks, illustrative Table II sequence, waveform/log. |
| 2 | Canonical six gates; 96 deterministic checks; fixed-key counts, activated checks; six schematics/waveforms or instructions and actual-run status. |
| 3 | Combined and distributed LUTs, row tests, C17 mapping, storage/key distinction, trusted-memory limitation. |
| 4 | Parser rejects invalid input; seeded nested selection, 12 manifests, arbitrary-key RTL/BENCH consistency, reproducibility. |
| 5 | All three originals and 12 locked + 12 activated designs, correct counts, C17 functional demo. |
| 6 | T1 zero mismatches and formal equivalence for all; T2–T4 corruption tables; C17 exhaustive. |
| 7 | 12 SAT results, DIPs/time/status, candidate verification and paper comparison. |
| 8 | Small and attempted 16-bit brute force; theory CSV/plots; attack discussion; reuse corruption results. |
| 9 | 27 synthesis attempts/results and applicable routing attempts; raw reports, comparable metrics, SAIF status and plots. |

Provide root README with one-command or explicit per-stage commands, expected input files, Vivado GUI import source lists, synthesis and simulation top names, and debugging instructions. Provide `results/status.csv` with stage, benchmark, G, key width, seed, run ID, source hash, tool/version, status, artifact path and reason; use PASS, FAIL, BLOCKED, NOT_RUN, TIMEOUT, INCOMPLETE, ERROR or specific SAT statuses. Each result must be traceable to raw logs. Generate summary tables and plots only from measured data or explicitly labeled theoretical/published data; missing values remain N/A. Provide final `docs/implementation_report.md` with paper mapping, deviations, known weaknesses and remaining manual work. Deliver all reusable and new source files, testbenches, configuration, manifests, scripts, constraints, documentation and results. No placeholders masquerading as working code; if a tool unavailable, specify exact blocker and command owner must run. Do not integrate greedy novelty until owner asks. Keep baseline selection manifests for later identical-condition comparison.

## 16. Reference and supporting resources

1. Supplied GateLock paper, DOI https://doi.org/10.1109/TVLSI.2023.3340350. Sec. IV-A and Figs. 1–2 (example/memory), IV-B Fig. 3 Tables III–IV (gate functions), Fig. 4 (replacement), IV-C Eqs. 1–7 (security), V-A/B Fig. 5 Table V (SAT), Table VI (theory), V-C/D Tables VII–VIII Fig. 6 (ASIC context only).
2. Supplied `Gate_LOCK_HST (2).zip` (source inventory and RTL inspection; no new Vivado runs performed during specification preparation).
3. Benchmark repository: https://ddd.fit.cvut.cz/www/prj/Benchmarks/index.php?page=download (ISCAS benchmark collection, select original BENCH); alternative https://github.com/welles2000/ISCAS-85-Benchmarks (verify exact netlist and provenance before use). C1908 has not been downloaded or validated here.
4. AMD Vivado UG895, remote sources: https://docs.amd.com/r/en-US/ug895-vivado-system-level-design-entry/Using-Remote-Sources-or-Copying-Sources-into-Project ; UG906 timing: https://docs.amd.com/r/2025.2-English/ug906-vivado-design-analysis/Report-Timing-Summary ; UG907 switching activity: https://docs.amd.com/r/en-US/ug907-vivado-power-analysis-optimization/Specifying-Switching-Activity-for-Power-Analysis ; UG900 XSim SAIF: https://docs.amd.com/r/en-US/ug900-vivado-logic-simulation/Power-Analysis-Using-Vivado-Simulator . Consult matching installed version.

**Final consistency statement:** this specification is a reduced-scope methodological reproduction, not full numerical reproduction. The two actual attack types, four selected benchmarks, twelve main variants, six locked gates, memory architecture and FPGA-only evaluation are retained. The unconfirmed mixed-gate policy and operational defaults are explicitly identified; all measured results must be generated later. No claim is made that the new project or Vivado runs have already been completed.
