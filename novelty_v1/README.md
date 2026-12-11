# GateLock Novelty Workspace (`novelty_v1`)

Isolated software-only comparative evaluation workspace for:

> **Generalization-Aware Fault-Impact-Based Gate Selection for Input-Dependent Logic Locking**

## Isolation Guarantee

- Frozen Task A-J artifacts under `benchmarks/`, `config/`, `generated/`, `manifests/`, `reference/`, `rtl/`, `scripts/`, `security/`, `verification/`, `vivado/`, and `results/task_*` are **never** modified.
- `novelty_v1/pipeline/check_baseline_freeze.py` verifies all 68 SHA-256 digests recorded in `results/task_j_baseline_closure/baseline_reference_manifest.csv` before and after execution.
- Shared baseline helpers (`scripts/bench.py`, `scripts/generate.py` string-generation helpers, `scripts/model_corruption.py`, `scripts/sim_packed.py`, `scripts/verify.py` miter helpers, `scripts/toolchain.py`) are imported **read-only**.

## Directory Structure

- `config/novelty_v1.json`: Approved split sizes, PRNG seeds, gate counts, sequential simulation (`jobs=1`), and generic Yosys settings.
- `datasets/<bench>/`: Disjoint `train_vectors.mem`, `val_vectors.mem`, `test_vectors.mem`, and `split_manifest.json`.
- `pipeline/`: Dataset generation, baseline freeze guard, common simulation/formal/synthesis evaluators, and pilot runner.
- `../results/novelty_v1/`: Raw outputs, verification workspaces, and per-run summaries.
- `../results/task_l_novelty_pilot/`: Task L methodology specification, validation CSVs, logs, and review bundle.

## Task L Status

- Implemented in Task L: isolated workspace scaffolding, disjoint C432 train/val/test dataset generation + integrity verification, common Python/Icarus/Yosys evaluation pipeline, and C432 frozen random (`seed=1`, `G in {8, 16, 32, 64}`) validation.
- Deferred beyond Task L: greedy fault-impact selector, proposed generalization-aware selector, secondary random seeds (`2..5`), C880/C1908 runs, and comparative SAT/brute-force runs (pending Task L methodology sign-off).
