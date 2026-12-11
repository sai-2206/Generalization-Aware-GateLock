# Task M Validation Methodology Consistency Audit

**Date:** 2026-11-29  
**Audit Target:** Task M C432 hyperparameter tuning ([tune_c432_val.py](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/novelty_v1/pipeline/tune_c432_val.py)) and frozen parameter transfer ([task_m_frozen.json](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/novelty_v1/config/task_m_frozen.json))

---

## 1. Consistency Verification Findings

1. **Identical Validation Criterion Across All Candidates:** Verified directly from `tune_c432_val.py` and [c432_val_tuning.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/novelty_v1/c432_tuning/c432_val_tuning.csv) that all `10` evaluated candidates (`greedy_ref` at $\lambda=0, \alpha=0$ and the `3 x 3` grid $\lambda \in \{0.5, 2.0, 5.0\} \times \alpha \in \{1.0, 5.0, 10.0\}$) were scored using the exact same pre-registered formula across $G \in \{8, 16, 32, 64\}$:
   $$\text{ValObj} = \frac{1}{4}\sum_{G \in \{8,16,32,64\}} \Big[\text{BC}_{\text{val}}(G) - |\text{BC}_{\text{train}}(G) - \text{BC}_{\text{val}}(G)| + 5.0 \cdot H_{\text{norm,val}}(G)\Big]$$
   The winning parameters ($\lambda = 5.0, \alpha = 1.0$, $\text{ValObj} = 47.952029$ vs `greedy_ref` `45.229502`) match row 30–33 of `c432_val_tuning.csv`.
2. **Strict Held-Out Test Isolation:** `tune_c432_val.py` never loaded or accessed `test_vectors.mem` (`test_set_accessed = false` in `task_m_frozen.json`). Held-out `test` metrics were observed only after parameter freeze.
3. **Strict Parameter Freeze for Task N Transfer:** Task N executes `greedy_ref` ($\lambda=0, \alpha=0$) and `gen_aware` ($\lambda=5.0, \alpha=1.0, K=5$) on `c880` and `c1908` using `train_vectors.mem` only, **without retuning** on `c880`/`c1908` validation or test sets.

---

## 2. Documented Methodological Limitations (Preserved Without Retuning)

1. **`T2`-Only Objective Scope:** Both the incremental selection objective $J_{\lambda,\alpha}$ and validation score $\text{ValObj}$ optimize all-bad (`T2`) bit corruption, fold stability, and output-entropy balance; neither incorporates single-fault (`T3`) or fixed random-key (`T4`) corruption. Consequently, `gen_aware` does not constrain `T3`/`T4` trade-offs (as observed on C432 at $G=8..32$).
2. **Entropy Dynamic Range & Grid Granularity:** Across combinational circuits with high fan-out mixing, $H_{\text{norm}}(\text{PO})$ varies within a narrow range (`~0.88–0.97`), so the fold-variance penalty $-\lambda \sigma_{\text{BC}}$ (`lambda = 5.0`) dominates gate selection compared to small differences in $\alpha \in \{1.0, 5.0, 10.0\}$; several grid points (`0.5/1.0` vs `0.5/5.0`, `2.0/5.0` vs `2.0/10.0`, `5.0/5.0` vs `5.0/10.0`) converged to identical 64-gate selections on C432.
3. **Cross-Benchmark Parameter Transfer:** Freezing C432-tuned $(\lambda = 5.0, \alpha = 1.0)$ evaluates zero-shot transferability to `c880` (`60` PI, `26` PO) and `c1908` (`33` PI, `25` PO) cleanly, but does not establish whether per-benchmark validation tuning would yield better parameters on circuits with larger output widths (`26`/`25` vs `7`).
4. **Contiguous Fold Partitioning:** Splitting `train` into 5 sequential contiguous blocks (`2,000` vectors each) is valid only because `train_vectors.mem` contains uniformly shuffled i.i.d. PRNG draws; it would introduce bias if applied directly to ordered vectors such as historical `vectors.mem` (whose first two rows are all-zero and all-one boundary vectors).
