# GateLock base-paper reproduction

The canonical project contains the original, open and activated GateLock designs for C432, C880 and C1908. The design matrix includes 8, 16, 32 and 64 randomly selected two-input replacements per benchmark. C17 and the paper's XOR example are separate functional demonstrations. See the [implementation report](docs/implementation_report.md), [run status](results/status.csv), [reuse manifest](docs/reuse_manifest.csv) and [authoritative specification](docs/GateLock_Implementation_Specification.md). [Reference paper](https://doi.org/10.1109/TVLSI.2023.3340350)

## Windows environment

From the canonical `GateLock_Base_Paper` folder in CMD (`setup_environment.bat` initializes Python 3.12.10 and OSS CAD Suite, keeping the Python venv first on `PATH`):

```cmd
cd /d S:\HST\GateLock_Antigravity\GateLock_Base_Paper
call setup_environment.bat
python --version
```

Or in PowerShell:

```powershell
$GateLockPy = 'S:\HST\gatelock_env312\Scripts\python.exe'
$env:GATELOCK_OSS_ROOT = 'S:\VLSI_Tools\oss-cad-suite'
& $GateLockPy --version
```

The current evaluation scope is **software-only** (`config/project.json`: `"evaluation_mode": "software_only"`). Vivado and XSim are intentionally skipped during software-only preflight validation; historical Vivado PPA results are preserved under `results/vivado/` and `results/task_h_ppa_matrix/`. Linux uses the same relative Python commands after placing `yosys`, `iverilog` and `vvp` on PATH. The pinned Python dependencies record the tested environment. Existing installations can be reused.

Run IDs name new directories and must be unique per run. Generation rewrites generated artifacts deterministically for the given configuration. Save the current generated source and its manifests before changing seed if you need to reproduce an older run workspace.

## Execution order

```powershell
& $GateLockPy scripts/audit.py --import-sources
& $GateLockPy scripts/preflight.py --run-id preflight-local
& $GateLockPy scripts/generate.py
& $GateLockPy scripts/reproducibility.py --run-id generation-local
& $GateLockPy scripts/verify.py units --run-id units-local
& $GateLockPy scripts/verify.py formal --run-id formal-local --jobs 3
& $GateLockPy scripts/check_activation.py --run-id activation-local --jobs 3
& $GateLockPy scripts/sim_packed.py --run-id packed-local --jobs 3 --lanes 2048 --timeout 900
& $GateLockPy scripts/model_corruption.py --run-id model-local --compare-rtl packed-local activation-local
& $GateLockPy security/theory/calculate.py --run-id theory-local
& $GateLockPy scripts/vivado_matrix.py --prepare
```

- **Audit and generation.** The audit records the supplied archive member inventory, file hashes and staging decisions. Generation writes 27 designs, 12 locked BENCH expansions, testbenches, selection manifests and three vector files. The first two of the 20,000 vectors are all zero and all one. Subsequent vectors are reproducible PRNG draws. `scripts/generate.py --seed 2 --vectors 30000` overrides the baseline seed and vector count. The selection PRNG uses a stable string with benchmark and seed, and each larger configuration takes a longer prefix. Defaults live in [config/project.json](config/project.json).
- **Unit simulation.** `tb_small` checks Figs. 1–3 and Tables II/IV. `tb_c17_gatelock` checks each of 32 inputs and the 16 fixed unit-test keys. CSVs and VCDs live under `results/simulation/<run-id>/<test-top>/`.
- **Formal equivalence.** Expect 43 `PASS_EQUIVALENT` rows. This includes C17, six original BENCH/RTL proofs, 12 open-RTL versus locked-BENCH proofs with symbolic data and key inputs, 12 activated equivalence proofs, and 12 single-LUT fault fixture miters. `miter.sv`, `prove.ys` and `yosys.log` are under each case. `--timeout` overrides the per-case limit, in seconds.
- **Benchmark functional simulation.** The activation-only run checks the canonical activated RTL with four-state simulation and asserts zero discrepancies. The packed run exercises T1–T4 over all vectors through a separate four-state bit-parallel RTL fixture. The model uses the independently transcribed paper truth table and compares numerator and denominator for every available RTL row. `corruption.csv` reports vector and bit counts and percentages. `single_fault_summary.csv` aggregates per-gate T3 results. Running `scripts/verify.py sim --run-id scalar-local --jobs 3 --timeout 2400` exercises the full scalar canonical design with the original testbench. It is substantially slower than the packed fixture. Representative VCDs are written for scalar runs. The Windows Icarus driver emitted an access violation after writing a simulation image on this host. The runner validates that this image runs successfully and reports the expected number of rows and PASS marker.
- **Theory.** The Decimal script writes the published and corrected Table VI, large-key logarithms and a plot under `results/theory/<run-id>/`. The unit truth-table checks and comparisons are recorded separately from key-recovery experiments.
- **Status.** The index command below collects the completed runs. Include `--scalar scalar-local` if you ran the scalar suite. Include `--xsim xsim-local` after a completed XSim run or `--xsim-blocked` if startup failed.

```powershell
& $GateLockPy scripts/status.py --units units-local --formal formal-local --generation generation-local --t1 activation-local --packed packed-local --model model-local --vivado vivado-full --theory theory-local
```

## Vivado GUI by reference

Use [manifests/vivado_import.json](manifests/vivado_import.json) to select the exact files for each of the 27 rows. The `top`, `sources` and `constraints` fields are the design top, synthesis source list and XDC list. `simulation_top`, `functional_simulation_only_files` and `vector_file` supply the functional simulator. For the demos use [manifests/unit_import.json](manifests/unit_import.json). C17 and the XOR example have no timing constraints for behavioral simulation.

1. Create or open your separate RTL Vivado project and target `xc7a35tcpg236-1`. In **Add Sources** uncheck **Copy Sources into Project** for design HDL, simulation HDL and XDC. Paths in the manifests are relative to this canonical folder.
2. Add only the row's `sources` to `sources_1`, its `constraints` to `constrs_1`, and `functional_simulation_only_files` to `sim_1`. Set files ending in `.sv` to SystemVerilog. Set the two tops separately. An original row uses the G=8 comparison bench for that benchmark.
3. In behavioral simulation settings supply `-testplusarg` followed by `vectors=<absolute full path of the row's vector_file>` as an XSim simulation option. The bench default points to the canonical working-directory relative path. In the Tcl simulation console, use `log_wave -r /` and run to completion. Check the transcript for the expected `METRIC,` rows and final PASS marker. For unit tests use each manifest source list and inspect the time- or hierarchy-specific traces in the wave viewer. Use **Open Elaborated Design** then **Schematic** to inspect the paper example and locked gates.
4. After a canonical source change, update compile order and reset stale synthesis/implementation runs. Re-elaborate or restart an existing simulation. Add and remove files explicitly when a path changes.
5. For physical core results, use the provided out-of-context batch flow. The optional registered wrappers have distinct tops, sources and XDC in the same import manifest. Their output latency is two clock edges from an applied data/key value before the first launch edge. Registered-wrapper timing and utilization are separate from combinational core results. [AMD UG895 remote sources](https://docs.amd.com/r/2023.2-English/ug895-vivado-system-level-design-entry/Using-Remote-Sources-or-Copying-Sources-into-Project)

## Vivado and XSim batch

Initialize a functioning Vivado command environment so `vivado`, `xvlog`, `xelab` and `xsim` resolve from PowerShell. Set `$env:GATELOCK_VIVADO` to an explicit launcher path when needed. The following commands use isolated result directories and do not create or modify the interactive project.

```powershell
& $GateLockPy scripts/verify.py sim --engine xsim --run-id xsim-local --timeout 1200
& $GateLockPy scripts/vivado_matrix.py --prepare --run-id vivado-local --top c432_orig
& $GateLockPy scripts/collect_vivado.py --run-id vivado-local
& $GateLockPy scripts/vivado_matrix.py --run-id vivado-full
& $GateLockPy scripts/collect_vivado.py --run-id vivado-full
```

The core batch flow applies a 10 ns virtual clock, 1 ns maximum input and output delays, zero minimum external delays and consistent OOC settings. Expected artifacts include synthesis and route checkpoints and raw utilization, timing, power, DRC and check-timing reports in separate directories. The collector compares each core only against the original for the same benchmark, stage and activity mode. Routes may fail OOC. If that happens, retain diagnostics and investigate registered-wrapper implementation separately. The available environment could not start Vivado or XSim, so the provided Tcl and report parser still need AMD-tool validation. The status CSV records unavailable values as N/A. [AMD UG906 timing reports](https://docs.amd.com/r/2023.2-English/ug906-vivado-design-analysis/Report-Timing-Summary)

Vectorless estimates are the default. For an activity-based run, elaborate the per-top `power_tb` fixtures. The original and activated variants get the common data stream and the open variants also receive an independent deterministic key stream. Behavioral stimulus is applied every 10 ns. A fresh SAIF batch uses:

```powershell
& $GateLockPy scripts/xsim_activity.py --run-id activity-local
& $GateLockPy scripts/vivado_matrix.py --run-id vivado-saif --saif-dir results/vivado_activity/activity-local --strip-path power_tb/dut
& $GateLockPy scripts/collect_vivado.py --run-id vivado-saif
```

Inspect `read_saif` matching diagnostics and power confidence before interpreting comparisons. Behavioral hierarchy can match poorly after synthesis. In that case report the actual coverage or capture a post-synthesis/post-route SAIF using the same workload. Package I/O is N/A for these OOC cores. Measured silicon power and combinational Fmax are outside this flow. [AMD UG900 XSim SAIF](https://docs.amd.com/r/2023.2-English/ug900-vivado-logic-simulation/Power-Analysis-Using-Vivado-Simulator) · [AMD UG907 activity](https://docs.amd.com/r/2023.2-English/ug907-vivado-power-analysis-optimization/Specifying-Switching-Activity-for-Power-Analysis)

