# Pending Methodology Decisions (Approval Required Before Implementation)

**Project:** GateLock Novelty Study — Generalization-Aware Fault-Impact-Based Gate Selection  
**Date:** 2026-11-29  

The following methodological choices must be confirmed before implementing the selectors or generating novelty datasets.

---

## Decision 1 — Dataset Splitting Protocol (Train / Validation / Held-Out Evaluation)
- **Context:** Currently only one 20,000-vector file (`generated/<bench>/vectors.mem`, `seed=1`) exists per benchmark.
- **Options:**
  - *Option A (Recommended):* Keep `generated/<bench>/vectors.mem` (`20,000` vectors) untouched as a canonical baseline cross-check, and generate three strictly disjoint PRNG splits under `novelty_v1/datasets/<bench>/`: e.g., `train` (`5,000` or `10,000` vectors), `validation` (`5,000` vectors), and `held_out_test` (`20,000` vectors) using distinct domain-separated PRNG seeds with verified zero-intersection (for `c432`/`c880`/`c1908`, 33–60 bit space makes accidental collision negligible, and exact set-disjointness is checked).
  - *Option B:* Split the existing `20,000` vectors into e.g. `10k train / 5k val / 5k test` (smaller test set; diverges from baseline 20k-vector evaluation size).
- **Decision Needed:** Approve split sizes (`train`, `val`, `test`) and whether the canonical `20,000`-vector `vectors.mem` also serves as an additional fixed baseline reference set.

## Decision 2 — Baseline Fault-Impact Greedy Selection Objective
- **Context:** `c880_greedy_select.py` is archived only (`ARCHIVE ONLY` in `docs/reuse_manifest.csv`) and not active in `GateLock_Base_Paper`.
- **Options:**
  - *Option A (Recommended):* Define greedy selection cleanly using marginal **bit corruption (BC)** or **vector corruption (VC)** under all-bad vs. single-gate fault injection (`T2` incremental marginal gain: at step $t$, select candidate gate $g \in \text{pool} \setminus S_{t-1}$ maximizing $\text{BC}(S_{t-1} \cup \{g\})$ on `train_vectors`, with deterministic tie-breaking by gate index).
  - *Option B:* Single-gate fault impact (`T3` static ranking: rank gates independently by single-fault corruption and take top-$G$).
  - *Option C:* Retrieve/inspect the legacy `c880_greedy_select.py` from external archive if supplied by owner, to match its exact historical heuristic.
- **Decision Needed:** Confirm whether existing greedy baseline means **incremental marginal greedy (`T2` cumulative)** or **static top-$G$ single-fault (`T3`)**, and whether corruption metric is **BC (%)** or **VC (%)** (or combined).

## Decision 3 — Generalization-Aware Objective Formulation
- **Context:** Standard greedy optimization on a single training vector sample can overfit to sample-specific observability/controllability paths or select clustered/redundant gates that degrade on unseen inputs or fail to maximize output-bit spread.
- **Options to Confirm:**
  - *Cross-fold / multi-batch stability:* Split `train_vectors` into $K$ sub-folds (e.g., $K=5$), score each candidate gate by mean corruption minus a variance/worst-fold penalty ($\mu_{\text{BC}} - \lambda \sigma_{\text{BC}}$ or $\min_k \text{BC}_k$), and tune $\lambda$ on `validation_vectors`.
  - *Out-of-distribution / distribution-shift robustness:* Include Hamming-weight-stratified or low/high-activity validation checks alongside uniform PRNG vectors.
  - *Output-entropy / dispersion term:* Penalize selections concentrated on few POs so corruption generalizes across all primary outputs.
- **Decision Needed:** Confirm the exact mathematical formulation of the generalization-aware score and hyperparameter tuning protocol on `validation_vectors`.

## Decision 4 — Nested Prefix vs. Independent Per-$G$ Selection
- **Context:** Baseline Random selection uses nested prefixes (`G=8 ⊂ G=16 ⊂ G=32 ⊂ G=64`). Incremental greedy naturally produces a nested sequence (`G=8 ⊂ 16 ⊂ 32 ⊂ 64`), whereas a hyperparameter-tuned generalization-aware selector (if $\lambda$ varies with $G$) or static selector might be either nested or per-$G$ independent.
- **Decision Needed:** Confirm whether all three selectors will be constrained to nested sequences across $G \in \{8, 16, 32, 64\}$ or evaluated independently per $G$.

## Decision 5 — Multi-Seed Evaluation for Random Baseline
- **Context:** Frozen baseline uses `seed=1`. Comparing a deterministic greedy/generalization-aware selector against a single random draw (`seed=1`) could reflect seed luck.
- **Decision Needed:** Confirm whether to retain `seed=1` as the canonical frozen point AND optionally run additional random seeds (e.g., `seeds = 1..5` under `novelty_v1/`) for mean $\pm$ std error bars without touching frozen `generated/`.

## Decision 6 — Consistent Yosys Synthesis Settings for Area Comparison
- **Context:** Task I validated generic Yosys `synth -top <top>; stat` (excluding `$scopeinfo` cells).
- **Decision Needed:** Confirm whether Yosys resource comparison should use:
  - *Option A:* Generic `synth -top <top>` (technology-independent logic gates: `$_AND_`, `$_NAND_`, `$_OR_`, `$_ORNOT_`, etc., excluding `$scopeinfo`), OR
  - *Option B:* Yosys Xilinx Artix-7 mapping (`synth_xilinx -family xc7 -top <top>; stat`, excluding `$scopeinfo`) for LUT count comparison aligned with historical Artix-7 methodology.
