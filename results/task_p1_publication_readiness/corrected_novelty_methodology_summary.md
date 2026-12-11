# Corrected Novelty Methodology Summary

**Method Name:** Generalization-Aware Fault-Impact-Based Gate Selection (`gen_aware`)  
**Frozen Parameter Configuration:** `num_folds = 5`, `lambda = 5.0`, `alpha = 1.0`, `tie_tol = 1e-12` (fixed in [tune_c432_val.py](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/novelty_v1/pipeline/tune_c432_val.py) via `train`/`val` ONLY; transferred unchanged to C880 and C1908 without retuning against C880/C1908 or `test`).

---

## 1. Compared Selectors (Implemented in [selectors.py](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/novelty_v1/selectors/selectors.py))

All three selectors choose nested gate prefixes `G ∈ {8, 16, 32, 64}` from the same sorted eligible candidate gate pool (`bench.candidates(circ)`, ordered by `source_gate_index` for deterministic tie-breaking):

1. **`random_frozen_seed1` (Frozen Seed-1 Baseline; plus Secondary Seeds `2–5`):** Shuffles `bench.candidates(circ)` using `random.Random(f"gatelock:select:{bench_name}:{seed}")` and selects the first `max_g = 64` gates. Uses zero dataset information.
2. **`greedy_ref` (Training-Set Greedy Reference):** Evaluates candidate `g_c \in remaining` jointly with already selected prefix `selected` across all training vectors `train_vectors` (`N = 10,000`) under wrong key activation (`bad="all"`), picking the candidate maximizing overall training T2 bit corruption `BC%` at each step `1..64`. *(Documented fresh implementation replacing the unavailable historical greedy code.)*
3. **`gen_aware` (Proposed Selector):** Partitions `train_vectors` (`N = 10,000`) contiguously into `K = 5` folds (`2,000` vectors each). At each greedy step `1..64`, for each remaining candidate `g_c` added to `selected`, it evaluates per-fold T2 bit corruption `BC_k` (`k = 1..5`) and total per-output mismatched bits summed across folds `B_j` (`j = 1..n_PO`), maximizing:
   $$\text{Score}(g_c) = \mu_{\text{fold}}(\text{BC}) - \lambda \cdot \sigma_{\text{pop,fold}}(\text{BC}) + \alpha \cdot H_{\text{norm}}(\mathbf{B})$$

---

## 2. Exact Mathematical Definitions Verified in Source Code

Let `n_vecs` be the evaluated vector count, `n_po = |PO|` be primary-output width, `y_i^{(gold)}` be the uncorrupted output vector, and `y_i^{(test)}` be the locked/faulted output vector:

- **T2 Vector Corruption (`VC%`):** Percentage of input vectors with $\ge 1$ differing output bit:
  $$\text{VC\%} = \frac{100}{n_{\text{vecs}}} \sum_{i=1}^{n_{\text{vecs}}} \mathbb{I}\!\left[\bigvee_{j=1}^{n_{\text{po}}} (y_{i,j}^{(gold)} \oplus y_{i,j}^{(test)})\right]$$
- **T2 Bit Corruption (`BC%`):** Percentage of differing output bits over all `(n_vecs * n_po)` output bit-positions:
  $$\text{BC\%} = \frac{100}{n_{\text{vecs}} \cdot n_{\text{po}}} \sum_{j=1}^{n_{\text{po}}} b_j, \quad b_j = \sum_{i=1}^{n_{\text{vecs}}} (y_{i,j}^{(gold)} \oplus y_{i,j}^{(test)})$$
- **Normalized Primary-Output Entropy (`H_norm`, Base-$e$ Natural Logarithm):** Verified in `selectors._norm_entropy` and `eval_common._po_dispersion` using Python `math.log` (base $e$):
  $$p_j = \frac{b_j}{\sum_{r=1}^{n_{\text{po}}} b_r}, \qquad H_{\text{norm}} = \frac{-\sum_{j:\,b_j > 0} p_j \ln(p_j)}{\ln(n_{\text{po}})} \in [0, 1]$$
  *(Returns `0.0` if total mismatched bits $\le 0$ or $n_{\text{po}} \le 1$.)*
- **Fold & 5-Subset Population Standard Deviation (`statistics.pstdev`, Divisor $K = 5$):** Used consistently in BOTH `select_generalization_aware` (`std_bc = statistics.pstdev(fold_bcs)` over 5 training folds of `2,000` vectors) and `eval_common.py` (`t2_bc_subset5_std_pct` across 5 disjoint `1,000`-vector subsets of the `N = 5,000` held-out `test` split):
  $$\sigma_{\text{pop}} = \sqrt{\frac{1}{K} \sum_{k=1}^{K} (x_k - \bar{x})^2}$$
- **Per-PO Dispersion & T3 Single-Fault Std Dev:** `_po_dispersion` (`po_bc_std_pct`) and `t3` (`std_vc_pct`, `std_bc_pct`) also use `statistics.pstdev`.
- **5-Seed Random Variability (`statistics.stdev`, Divisor $S - 1 = 4$):** In `random_seed_variability.csv` (`Task N`), summary dispersion across the `S = 5` random seeds (`seed 1..5`) uses sample standard deviation `s = sqrt((1/(S-1)) * sum((x_r - xbar)^2))`. Both are descriptive summaries — **not** confidence intervals or significance tests.
- **T4 Pattern Scope Distinction:** Historical Task E (`results/task_e3_reconciliation`) reported `sim_t4_bit_corruption_mean_pct` as a 4-pattern average from SystemVerilog (`00..`, `11..`, `0101..`, seeded). Novelty evaluation (`eval_common.py` line 107) reports T4 on **one** deterministic seeded fixed wrong-key pattern `random.Random(f"gatelock:fixed-pattern:{bench_name}:{seed}:{g}").getrandbits(2*g)`, keeping Task E (`4`-pattern mean) and `novelty_v1` (`1`-pattern) strictly separate.

---

## 3. Hyperparameter Selection & Zero-Retuning Protocol

- **C432 Validation Tuning Only ([tune_c432_val.py](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/novelty_v1/pipeline/tune_c432_val.py)):** Evaluated the `3 x 3` grid `λ ∈ {0.5, 2.0, 5.0}`, `α ∈ {1.0, 5.0, 10.0}` exclusively on C432 `train` (`10,000`) and `val` (`5,000`) sets (`test_vectors.mem` never accessed), maximizing the mean across `G ∈ {8, 16, 32, 64}` of:
  $$\text{ValObj}_G = \text{val\_T2\_BC\%} - \left|\text{train\_T2\_BC\%} - \text{val\_T2\_BC\%}\right| + 5.0 \cdot \text{val\_H\_norm}$$
- **Transfer Without Retuning:** Winning tuple `(\lambda=5.0, \alpha=1.0)` was frozen into `novelty_v1/config/task_m_frozen.json` and applied unchanged to C880 and C1908.
