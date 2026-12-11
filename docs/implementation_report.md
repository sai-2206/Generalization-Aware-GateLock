# Implementation and verification report

The matrix uses mixed eligible two-input gates and nested selections with seed 1. It uses 20,000 vectors per benchmark and Artix-7 part xc7a35tcpg236-1. C17 uses the two designated NAND replacements. All supplied files and the separate interactive Vivado directory were preserved. The canonical project includes the retained RTL, benchmark/import manifests, scalar and packed testbenches, proof scripts and raw execution records. [Specification](GateLock_Implementation_Specification.md) · [Source provenance](../reference/provenance.md)

## Benchmark audit

| Design | Inputs | Outputs | Assignments | Eligible pool |
| --- | ---: | ---: | ---: | --- |
| C17 | 5 | 2 | 6 | G10 and G16 designated NAND2 |
| C432 | 36 | 7 | 160 | 101, comprising 64 NAND2, 19 NOR2, 18 XOR2 |
| C880 | 60 | 26 | 383 | 255, comprising 105 AND2, 60 NAND2, 29 OR2, 61 NOR2 |
| C1908 | 33 | 25 | 880 | 378, comprising 30 AND2, 347 NAND2, 1 NOR2 |

The C1908 BENCH header's breakdown conflicts with its assignments. The parser finds 880 assignments. BENCH input and output ordering agrees with the supplied Verilog module and its port declarations. The proof verifies functionality under this mapping for all 33-bit vectors. C432 and C880 archived SV references also match their BENCH originals. [Benchmarks and hashes](../manifests/benchmarks.json) · [Source verification](../results/preflight/initial/source_verification.log) · [Original and matrix proofs](../results/formal/formal-02/summary.csv)

## Stage evidence

| Stage | Outcome | Evidence |
| --- | --- | --- |
| 1. IDKLL example | 16 locked cases and four activation cases passed. The fixed illustrative sequence agreed with Table II. | [Truth table](../results/simulation/units-02/tb_small/truth.csv) · [Sequence](../results/simulation/units-02/tb_small/table_ii.csv) |
| 2. Six gates | 96 deterministic output checks passed. All had correct activation and no fixed key matched all four inputs in the unit test. | [Truth table](../results/simulation/units-02/tb_small/truth.csv) · [Fixed-key matches](../results/simulation/units-02/tb_small/fixed_gate.csv) |
| 3. Key memory | 32 distributed row checks and all four C17 combined rows passed. G10 addresses with n1 and G16 with n2. | [Distributed rows](../results/simulation/units-02/tb_small/distributed.csv) · [Combined rows](../results/simulation/units-02/tb_small/combined.csv) |
| 4. Selection | 11 negative parser controls and a topological reorder passed. Regeneration was byte-identical and all selections were nested. Arbitrary-data/key open RTL versus BENCH passed in every configuration. | [Generation tests](../results/generation/generation-02/checks.json) · [Formal results](../results/formal/formal-02/summary.csv) |
| 5. Benchmarks | All three originals proved against independent references. The 27 configurations and the C17 demo were generated. | [Original checks](../results/formal/formal-02/summary.csv) · [Import matrix](../manifests/vivado_import.json) |
| 6. Verification | All 12 canonical activated designs passed 20,000 four-state vectors each, with zero mismatches. All 12 passed formal equivalence. C17 passed all 32 inputs and formal equivalence. The four-state packed run produced 432 T1–T4 metric rows, including 360 single-LUT faults. An independently encoded model agreed on every metric numerator and denominator. The formal run also proved scalar T3 fixture equivalence against the production LUT settings. XSim is blocked. | [Canonical T1](../results/simulation/t1-icarus-01/activation.csv) · [Formal results](../results/formal/formal-02/summary.csv) · [Packed corruption](../results/simulation/packed-02/corruption.csv) · [Cross-check](../results/simulation/model-03/rtl_crosscheck.csv) |
| 7. Conventional key recovery | Omitted. No new benchmark SAT-attack outcomes. Published values are labeled separately. | [Published Table V](attack_analysis.md) |
| 8. Unit coverage and theory | Unit cases and theoretical comparison complete. For C17 this comprises 16 keys over 32 assignments. Benchmark-wide 16-bit search was omitted. | [C17 counts](../results/simulation/units-02/tb_c17_gatelock/c17_fixed.csv) · [Table VI](../results/theory/theory-02/table_vi.csv) · [Threat model](threat_model.md) |
| 9. FPGA PPA | Vivado and XSim batch files and import manifests are included. All 27 runs are blocked at tool startup. This workspace has no fresh utilization, timing, power, route or SAIF evidence. | [Vivado summary](../results/vivado/vivado-02/summary.csv) · [Metrics availability](../results/vivado/vivado-02/metrics.csv) |

## Paper and source discrepancies

- The Fig. 3 OR and XOR captions disagree with their diagrams. The OR diagram uses complemented K1 in the final term and the XOR diagram uses uncomplemented K1. The canonical archive RTL follows the diagrams and reproduced all Table IV outputs. Table III uses don't-cares at design time. The synthesizable cell library has deterministic values. [GateLock, Fig. 3 and Tables III–IV](https://doi.org/10.1109/TVLSI.2023.3340350)
- The reused key memory comment mentions tamper-proof programming. The actual HDL is a parameterized combinational lookup. Its 4G logical content bits can optimize away. The trust model documents this difference. [GateLock, Sec. IV-A](https://doi.org/10.1109/TVLSI.2023.3340350) · [Threat model](threat_model.md)
- Table VI matches the printed permutation formula at the published precision. Eq. 4 omits the r=0 term produced by the index substitution in Eq. 3. The resulting difference is b! before adding the fixed-key term. [GateLock, Eqs. 3–4 and Table VI](https://doi.org/10.1109/TVLSI.2023.3340350) · [Theory analysis](attack_analysis.md)
- The archive inventory records 1,132 entries, 976 files and 156 directories. Exact duplicate and source digests distinguish imported RTL and benchmarks from historical projects, reports and attack scripts. The baseline replaces the old scalar C17 testbench and selection generator. The C17 testbench now uses an independent reference and fatal assertions. The generator preserves original gates, uses stable nested mixed selection and handles 64 replacements. [Reuse manifest](reuse_manifest.csv) · [Archive audit](../results/preflight/initial/audit.log)

## Tool limitations and remaining execution

Yosys 0.71+128 passed the known-equal and known-unequal controls. The Icarus 14.0 driver emitted Windows exception 0xC0000005 after producing VVP bytecode. Successful rows require a separate VVP execution, PASS output, and all expected metric rows. Direct scalar runs that exceeded their limit retain explicit timeout evidence. A 256-lane test run likewise timed out in four configurations. The completed 2,048-lane run used the same stimulus and compared all available scalar and model counts. [Preflight](../results/preflight/preflight-02/summary.json) · [First packed run](../results/simulation/packed-01/summary.csv) · [Completed packed run](../results/simulation/packed-02/summary.csv) · [Verification status](../results/status.csv)

The Vivado 2023.2 directory exposes an unwrapped binary. The normal launcher and XSim tools did not resolve. Direct execution initially failed with 0xC0000135. A recovery probe exposed shared DLLs from the same-version Vitis HLS tree and reached Vivado initialization, which reported missing Tcl initialization files. The Vivado data and standard script directories were also absent at the probed path. A historical host log identifies build 4029153. I cannot confirm a currently runnable build or part availability. All 27 core and 27 optional wrapper tops elaborated in Yosys from the exact import manifests. The batch scripts still need execution in a working Vivado installation to publish Vivado metrics. [Host tool probe](../results/preflight/initial/vivado_probe.txt) · [Import check](../results/preflight/import-01/summary.csv) · [README](../README.md)

Vivado PPA uses a combinational, virtual-clock, out-of-context comparison. Activation could reduce area through constant propagation. Power will initially be vectorless unless a SAIF import and coverage are confirmed. The paper's Cadence/Nangate45 measurements have a different implementation basis. [GateLock, Sec. V-C and Tables VII–VIII](https://doi.org/10.1109/TVLSI.2023.3340350) · [AMD UG906 timing](https://docs.amd.com/r/2023.2-English/ug906-vivado-design-analysis/Report-Timing-Summary) · [AMD UG907 activity](https://docs.amd.com/r/2023.2-English/ug907-vivado-power-analysis-optimization/Specifying-Switching-Activity-for-Power-Analysis)

