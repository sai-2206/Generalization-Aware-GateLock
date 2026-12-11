# Task M — Finalized Comparative Methodology (Frozen Before Held-Out Evaluation)

**Study Title:** Generalization-Aware Fault-Impact-Based Gate Selection for Input-Dependent Logic Locking  
**Benchmark:** ISCAS-85 `c432` (`36` inputs, `7` outputs, `160` gates, `101` eligible 2-input logic gates)  
**Freeze Artifact:** [task_m_frozen.json](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/novelty_v1/config/task_m_frozen.json) (`test_set_accessed = false`)  
**Workspace:** `novelty_v1/` (strictly isolated from canonical `generated/` and Task L outputs)

---

## 1. Resolution of Open Task L Decisions

1. **Decision L-D1 — Fault-Impact Greedy Reference (`greedy_ref`):**
   - Cleanly implemented in [selectors.py](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/novelty_v1/selectors/selectors.py) as `select_greedy_ref`, separately labeled from the unavailable archived `c880_greedy_select.py` (which is **not** claimed to be reproduced).
   - At each step $t = 1 \dots 64$, selects the candidate $g \in \text{pool} \setminus S_{t-1}$ maximizing cumulative **T2 all-bad Bit Corruption** $\text{BC}\%(S_{t-1} \cup \{g\}, D_{\text{train}})$ over the `10,000` training vectors. Ties within $\epsilon = 10^{-12}$ break deterministically by lowest canonical `source_gate_index`.
2. **Decision L-D2 — Proposed Generalization-Aware Selector (`gen_aware`):**
   - Implemented as `select_generalization_aware` in [selectors.py](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/novelty_v1/selectors/selectors.py).
   - Partitions `train` (`10,000` vectors) into $K = 5$ sequential disjoint folds of `2,000` vectors each and optimizes at step $t = 1 \dots 64$:
     $$J_{\lambda,\alpha}(S') = \mu_{\text{BC}}(S') - \lambda \, \sigma_{\text{BC}}(S') + \alpha \, H_{\text{norm}}(S')$$
     where $\mu_{\text{BC}}$ and $\sigma_{\text{BC}}$ are the mean and population standard deviation of fold-level `T2 BC%`, and $H_{\text{norm}} \in [0,1]$ is normalized Shannon entropy of cumulative per-output bit corruption across all `7` primary outputs.
   - **Pre-Registered Validation Selection Rule:** Evaluated over $\lambda \in \{0.5, 2.0, 5.0\} \times \alpha \in \{1.0, 5.0, 10.0\}$ exclusively using `train` + `val` (`5,000` vectors; `test_vectors.mem` never loaded):
     $$\text{ValObj}(\lambda, \alpha) = \frac{1}{4}\sum_{G \in \{8,16,32,64\}} \Big[\text{BC}_{\text{val}}(G) - |\text{BC}_{\text{train}}(G) - \text{BC}_{\text{val}}(G)| + 5.0 \, H_{\text{norm,val}}(G)\Big]$$
   - **Frozen Hyperparameters Selected on Validation (`51.703s`):** $\lambda^* = 5.0$, $\alpha^* = 1.0$, achieving $\text{ValObj} = 47.952029$ (compared to `greedy_ref` $\text{ValObj} = 45.229502$).
3. **Decision L-D3 — Benchmark Matrix Boundary:**
   - Scope strictly limited to **C432** in Task M; scaling to `c880` and `c1908` awaits Task M review.

---

## 2. Frozen Comparative Matrix & Reuse Policy

- **Primary Methods ($G \in \{8, 16, 32, 64\}$, nested $S_8 \subset S_{16} \subset S_{32} \subset S_{64}$):**
  1. `random_frozen_seed1`: Reuses verified Task L C432 datasets, `48/48` sequential RTL functional simulations, `14/14` Yosys formal proofs, `13/13` generic Yosys syntheses, and fault metrics without re-running completed Task L experiments.
  2. `greedy_ref`: Newly generated variants under `novelty_v1/generated/greedy_ref/c432/`.
  3. `gen_aware` ($\lambda=5.0, \alpha=1.0$): Newly generated variants under `novelty_v1/generated/gen_aware/c432/`.
- **Secondary Variability Study:** `random_seed2`, `random_seed3`, `random_seed4`, `random_seed5` generated with `gatelock:select:c432:{seed}` under `novelty_v1/generated/random_seed{2..5}/c432/`, evaluated in Python on `train`/`val`/`test` and cross-checked with sequential Icarus RTL simulation on `test`.

---

## 3. Verification, Resource, and Interpretation Protocols

- **Datasets:** Strictly `10,000` `train`, `5,000` `val`, `5,000` `test` + `20,000` frozen `historical_baseline` (`11/11` Task L integrity checks reused and re-verified).
- **Functional Equivalence & RTL Cross-Check:** Every comparative variant must pass sequential (`--jobs 1`) Icarus `T1`–`T4` packed RTL simulation (`T1 = 0` mismatches) with exact integer `MATCH` against `model_corruption.py` (with bounded retries logged for any transient Windows `iverilog` `0xC0000005` driver exit crashes) and Yosys `sat -verify -prove mismatch 0` for `open_bench`, `activated`, and `single_fault_fixture`.
- **Generic Yosys Synthesis:** Runs `hierarchy -check -top <top>; proc; flatten; opt -full; synth -top <top>; stat`, excluding `$scopeinfo` metadata from net logic-cell counts and separating `original`, `open`, `activated (_top)`, and `activity_fixture` views.
- **Scope Disclaimer:** Fault-response metrics (`VC%`, `BC%`, `T3`, `T4`, output entropy, subset variation, generalization gaps) quantify output corruption and stability, **not** resistance against SAT, structural, removal, or brute-force attacks.
