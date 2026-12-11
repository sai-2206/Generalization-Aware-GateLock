# Project Architecture, Workflow, and Novelty Methodology Summary

**Study Title:** Generalization-Aware Fault-Impact-Based Gate Selection for Input-Dependent Logic Locking  
**Workspace:** `S:\HST\GateLock_Antigravity\GateLock_Base_Paper` (`novelty_v1/` isolated from canonical frozen baseline)

---

## 1. Overall System Architecture & Two-Layer Separation

1. **Frozen Canonical GateLock Baseline (`benchmarks/`, `rtl/`, `scripts/`, `generated/`, `manifests/`, `security/`):**
   - Implements ISCAS-85 netlist parsing (`scripts/bench.py`), six universal 2-input locked gates (`rtl/gates/locked_{and,nand,or,nor,xor,xnor}.sv`), 2-row input-addressed LUT key memory (`rtl/memory/gl_key2.sv`, correct programming `INIT = 4'b1100`), bit-parallel Python fault evaluator (`scripts/model_corruption.py`), packed RTL testbench (`scripts/sim_packed.py`), and `68` SHA-256-frozen reference artifacts tracked in [baseline_reference_manifest.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_j_baseline_closure/baseline_reference_manifest.csv).
2. **Isolated Novelty Evaluation Layer (`novelty_v1/`):**
   - Imports frozen helpers **read-only** via `novelty_v1/pipeline/eval_common.py` and `novelty_v1/pipeline/generate_variants.py`.
   - Enforces automated pre/post baseline freeze verification via [check_baseline_freeze.py](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/novelty_v1/pipeline/check_baseline_freeze.py).
   - Stores disjoint datasets under `novelty_v1/datasets/<bench>/`, selectors under `novelty_v1/selectors/`, generated RTL/BENCH under `novelty_v1/generated/`, and immutable stage results under `results/task_{l,m,n,o}_*/`.

---

## 2. End-to-End Experimental Workflow

```text
benchmarks/original/{c432,c880,c1908}.bench
   │
   ├─► dataset_gen.py ──► train (10,000) | val (5,000) | test (5,000)  [verified disjoint + disjoint from historical 20k]
   │
   ├─► selectors.py (train only)
   │      ├── Method 1: random_frozen_seed1 (+ secondary seeds 2..5)
   │      ├── Method 2: greedy_ref (incremental T2 BC%, tie-break source_gate_index)
   │      └── Method 3: gen_aware (5-fold variance + PO-entropy regularized T2 BC%)
   │
   ├─► tune_c432_val.py (train + val ONLY, test locked) ──► freezes (lambda=5.0, alpha=1.0) in task_m_frozen.json
   │
   ├─► generate_variants.py ──► novelty_v1/generated/{method}/{bench}/g{08,16,32,64}/ (_open, _top, _activity_fixture, _locked.bench)
   │
   └─► Evaluation & Verification Suite:
          ├── Python bit-parallel T1-T4, PO dispersion, 5-subset std, generalization gaps
          ├── Sequential Icarus Verilog (--jobs 1, max 3 retries on 0xC0000005) cross-checked against Python
          ├── Yosys SAT formal equivalence (open_bench, activated, single_fault_fixture)
          └── Yosys generic synthesis (synth -top <top>; stat; $scopeinfo excluded)
```

---

## 3. Technical Specification of the Proposed Novelty

Conventional greedy gate selection maximizes empirical fault impact on a fixed training corpus $D_{\text{train}}$ without accounting for sub-sample variance or output-cone concentration. Given a netlist with $n_{\text{po}}$ primary outputs and $K = 5$ contiguous disjoint subsets $\{D_{\text{train}}^{(1)}, \dots, D_{\text{train}}^{(5)}\}$ of the `10,000`-vector training split (`2,000` vectors each), `select_generalization_aware` constructs a nested subset hierarchy $S_8 \subset S_{16} \subset S_{32} \subset S_{64}$ by greedily adding at step $t \in \{1,\dots,64\}$ the candidate gate $g \in \text{pool} \setminus S_{t-1}$ maximizing:

$$J_{\lambda, \alpha}(S') = \mu_{\text{BC}}(S') - \lambda \, \sigma_{\text{BC}}(S') + \alpha \, H_{\text{norm}}(S')$$

where for all-bad key injection ($K_{\text{bad}} = \{4\text{'b}0011\}^t$):
- $\mu_{\text{BC}}(S') = \frac{1}{5} \sum_{k=1}^{5} \text{BC}\%(S', D_{\text{train}}^{(k)})$ equals full-training T2 bit corruption,
- $\sigma_{\text{BC}}(S') = \sqrt{\frac{1}{5} \sum_{k=1}^{5} (\text{BC}_k - \mu_{\text{BC}})^2}$ penalizes across-fold corruption sensitivity, and
- $H_{\text{norm}}(S') = -\sum_{j=1}^{n_{\text{po}}} \frac{p_j \ln p_j}{\ln n_{\text{po}}} \in [0, 1]$ (with $p_j$ = fraction of corrupted output bits on primary output $j$, summing fold counts without extra pass overhead) encourages multi-output dispersion.

Ties within $\epsilon = 10^{-12}$ break deterministically by lowest `source_gate_index`. Hyperparameters $(\lambda^*, \alpha^*) = (5.0, 1.0)$ were selected over $\lambda \in \{0.5, 2.0, 5.0\} \times \alpha \in \{1.0, 5.0, 10.0\}$ using only `c432` `train` + `val` via:
$$\text{ValObj} = \frac{1}{4}\sum_{G \in \{8,16,32,64\}} \Big[\text{BC}_{\text{val}}(G) - |\text{BC}_{\text{train}}(G) - \text{BC}_{\text{val}}(G)| + 5.0 \, H_{\text{norm,val}}(G)\Big]$$
and transferred frozen to `c880` and `c1908` prior to any held-out `test` evaluation.
