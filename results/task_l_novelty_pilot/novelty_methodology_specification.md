# Task L — Novelty Methodology Specification (Phase L1)

**Study Title:** Generalization-Aware Fault-Impact-Based Gate Selection for Input-Dependent Logic Locking  
**Workspace Version:** `novelty_v1` (Software-Only Evaluation)  
**Baseline Freeze Reference:** Task J Canonical Baseline (`68` artifacts tracked in [baseline_reference_manifest.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_j_baseline_closure/baseline_reference_manifest.csv))  
**Initial Validation Benchmark:** ISCAS-85 `c432` (`36` primary inputs, `7` primary outputs, `160` total gates, `101` eligible 2-input logic gates)

---

## 1. Comparative Methodologies Under Evaluation

All three methodologies share the exact same frozen GateLock architecture (`rtl/gates/locked_<kind>.sv`, `rtl/memory/gl_key2.sv`, key width $2G$, key-memory bits $4G$), identical eligible candidate gate pool `candidates(circuit)` (2-input gates in `{AND, NAND, OR, NOR, XOR, XNOR}`), and nested cardinality hierarchy $G \in \{8, 16, 32, 64\}$ ($S_8 \subset S_{16} \subset S_{32} \subset S_{64}$):

1. **Method 1 — Original Random Selection (Baseline):**
   - Primary baseline uses the frozen canonical Task A–J selections (`seed = 1`, PRNG domain tag `gatelock:select:<bench>:1`) already validated under `generated/c432/g{08,16,32,64}/`.
   - Secondary variability analysis reserves four additional deterministic seeds (`secondary_random_seeds = [2, 3, 4, 5]`) generated solely inside `novelty_v1/` to quantify seed-to-seed variance without altering frozen baseline artifacts.
2. **Method 2 — Fault-Impact Greedy Selection (Conventional Baseline):**
   - *Provenance Note:* The historical `c880_greedy_select.py` script referenced in legacy documentation is absent from the active workspace (`ARCHIVE ONLY`). No claim is made that any legacy script is reproduced verbatim; the greedy comparator implemented in `novelty_v1` will be a clean, formally documented reference algorithm trained strictly on `train_vectors.mem`.
   - Exact objective formulation awaits final approval of Pending Decision L-D1 (Section 9).
3. **Method 3 — Proposed Generalization-Aware Fault-Impact Selection:**
   - Selects gates using fault-impact criteria regularized for cross-input stability and output dispersion, with hyperparameter(s) tuned exclusively on `val_vectors.mem` before a single locked evaluation on `test_vectors.mem`.
   - Exact objective formulation awaits final approval of Pending Decision L-D2 (Section 9).

---

## 2. Dataset Partitioning, Isolation, and Usage Rules

| Split ID | C432 Vector Count | PRNG Domain Seed | Authorized Consumers | Restrictions |
|---|---:|---|---|---|
| `train` | `10,000` | `gatelock:novelty_v1:c432:train:v1` | Method 2 & Method 3 scoring, sub-fold stability estimation | Must never contain `val`, `test`, or historical vectors |
| `val` | `5,000` | `gatelock:novelty_v1:c432:val:v1` | Hyperparameter selection ($\lambda$), generalization check, early overfitting diagnostics | Never used for direct per-gate training selection; disjoint from `train`/`test`/`historical` |
| `test` | `5,000` | `gatelock:novelty_v1:c432:test:v1` | Held-out final comparative evaluation only | Strictly locked & inaccessible to gate selection and parameter tuning |
| `historical_baseline` | `20,000` | `gatelock:bench:c432:1` (+ `0`/`ones`) | Read-only baseline cross-check against frozen Task A–J records | Frozen in `generated/c432/vectors.mem`; zero overlap with new 20,000 vectors |

### Mandatory Dataset Integrity Checks

Before any experiment runs, `novelty_v1/pipeline/dataset_gen.py` verifies:
1. Exact vector counts (`10,000` / `5,000` / `5,000`) and exact bit width (`npi = 36` binary digits per line).
2. Internal uniqueness within every split and across all `20,000` new vectors (`|train U val U test| == 20,000`).
3. Pairwise disjointness: `|train ∩ val| == 0`, `|train ∩ test| == 0`, `|val ∩ test| == 0`.
4. Separation from frozen historical baseline: `|(train U val U test) ∩ historical_baseline| == 0`.

---

## 3. Fault-Response Metric Definitions

Let $D = \{x^{(1)}, \dots, x^{(N)}\}$ denote an evaluation dataset of $N$ input vectors, $y^{(v)} \in \{0,1\}^{n_{\text{po}}}$ the unlocked reference output vector, and $\hat{y}^{(v)}(K) \in \{0,1\}^{n_{\text{po}}}$ the locked circuit output vector under key-memory programming $K$:

- **Vector Corruption ($\text{VC}\%$):** Percentage of input vectors exhibiting at least one corrupted primary output bit:
  $$\text{VC}\%(S, D; K) = \frac{100}{N} \sum_{v=1}^{N} \mathbb{I}\!\left[\hat{y}^{(v)}(K) \neq y^{(v)}\right]$$
- **Bit Corruption ($\text{BC}\%$):** Percentage of total primary output bits corrupted across all vectors and output pins:
  $$\text{BC}\%(S, D; K) = \frac{100}{N \cdot n_{\text{po}}} \sum_{v=1}^{N} \sum_{j=1}^{n_{\text{po}}} \mathbb{I}\!\left[\hat{y}_j^{(v)}(K) \neq y_j^{(v)}\right]$$
- **Test Stimulus Modes (Matching Baseline T1–T4 Protocol):**
  - **T1 (Golden Active Key, $K_{\text{good}} = \{4\text{'b}1100\}^G$):** Verification mode; requires exact zero corruption ($M_{\text{vec}} = 0, M_{\text{bit}} = 0$).
  - **T2 (All-Bad Key, $K_{\text{bad}} = \{4\text{'b}0011\}^G$):** All $G$ locked gates simultaneously receive inverted key polarity. Reports $\text{T2 VC}\%$, $\text{T2 BC}\%$, and primary-output dispersion metrics: active corrupted outputs ($\#\{j : \text{BC}_j\% > 0\} / n_{\text{po}}$), across-output standard deviation $\sigma_{\text{PO}}$, and normalized Shannon entropy $H_{\text{norm}} = -\sum_j p_j \ln(p_j) / \ln(n_{\text{po}}) \in [0, 1]$ where $p_j = \text{BC}_j / \sum_{k} \text{BC}_k$.
  - **T3 (Single-Gate Fault Sweep, $i \in \{0, \dots, G-1\}$):** Gate $i$ receives $4\text{'b}0011$ while remaining $G-1$ gates stay golden ($4\text{'b}1100$). Summarized across all $G$ faults by mean, standard deviation ($\text{std}$), minimum, maximum, and count of zero-impact locked gates ($\#\{i : \text{BC}_i\% = 0\}$).
  - **T4 (Fixed Random Wrong-Key Pattern):** Deterministic pattern `Random(f"gatelock:fixed-pattern:{bench}:{seed}:{g}").getrandbits(2*g)` applied via `fixed_i` key pins. Reports $\text{T4 VC}\%$ and $\text{T4 BC}\%$.

---

## 4. Generalization-Gap Calculations

For every primary fault-response metric $M \in \{\text{T2 VC}\%, \text{T2 BC}\%, \text{T3 Mean VC}\%, \text{T3 Mean BC}\%, \text{T4 VC}\%, \text{T4 BC}\%\}$, generalization stability is quantified using both signed differences (direction of optimism/pessimism) and absolute gaps (magnitude of split divergence):

- **Signed Train-to-Test Gap:** $\Delta_{\text{train}-\text{test}}(M) = M(D_{\text{train}}) - M(D_{\text{test}})$
- **Absolute Train-to-Test Gap:** $|\Delta_{\text{train}-\text{test}}(M)| = |M(D_{\text{train}}) - M(D_{\text{test}})|$
- **Signed Validation-to-Test Gap:** $\Delta_{\text{val}-\text{test}}(M) = M(D_{\text{val}}) - M(D_{\text{test}})$
- **Absolute Validation-to-Test Gap:** $|\Delta_{\text{val}-\text{test}}(M)| = |M(D_{\text{val}}) - M(D_{\text{test}})|$
- **Tuning-Visible Train-to-Val Gap:** $\Delta_{\text{train}-\text{val}}(M) = M(D_{\text{train}}) - M(D_{\text{val}})$

Positive $\Delta_{\text{train}-\text{test}} > 0$ indicates that a selector's training corruption overstates its held-out test performance (overfitting to `train` stimuli). Effective generalization-aware selection should achieve lower $|\Delta_{\text{train}-\text{test}}|$ and higher held-out $M(D_{\text{test}})$ or lower zero-impact gate counts at matched $G$.

---

## 5. Statistical Reporting and Reproducibility Requirements

1. **Seed Reporting:**
   - Report exact point metrics for frozen `seed = 1` random baseline, deterministic greedy, and deterministic generalization-aware selectors at each $G \in \{8, 16, 32, 64\}$.
   - Report mean $\pm$ sample standard deviation and `[min, max]` envelope across all 5 random seeds (`{1, 2, 3, 4, 5}`) in secondary variability tables.
2. **Deterministic Tie-Breaking:**
   - All candidate gate sets are sorted by canonical netlist topological order (`source_gate_index` from `bench.parse()`).
   - If two candidate gates produce equal objective scores within numerical tolerance $\epsilon = 10^{-12}$, the gate with the smaller `source_gate_index` is always selected.
3. **Configuration Tracking:**
   - All approved settings reside in [novelty_v1.json](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/novelty_v1/config/novelty_v1.json) alongside SHA-256 digests in `split_manifest.json`.

---

## 6. Synthesis-Based Resource Comparison Methodology

Consistent software-only logic-resource comparisons execute Yosys (`0.71+140`) with an identical command flow for every circuit:

```yosys
read_verilog -sv <sources...>
hierarchy -check -top <top>
proc
flatten
opt -full
synth -top <top>
stat
```

- **Metadata Exclusion Rule:** Yosys emits `$scopeinfo` metadata cells during hierarchical SystemVerilog flattening. Every resource table MUST record both `raw_total_cells` and `scopeinfo_cells_excluded`, and calculate **net logic cells** as:
  $$\text{logic\_cells} = \text{raw\_total\_cells} - \text{\$scopeinfo}$$
- **Three Structural Views Per Configuration:** Because `gl_key2.sv` assigns constant parameter `INIT = 4'b1100` in the activated `_top` module (`k1 = row[1]`, `k2 = row[0]`), Yosys `opt -full` folds the active key logic away cleanly back down to the unlocked baseline cell count. Therefore, Yosys synthesis characterizes three complementary views relative to `<bench>_orig`:
  1. `<bench>_g<G>_top`: Activated production netlist (verifies constant-key logic collapse after `opt -full`).
  2. `<bench>_g<G>_open`: Locked combinational netlist with unconstrained external `key_i` ports (isolated gate-locking combinational cell overhead).
  3. `<bench>_g<G>_activity_fixture`: Full parameterized RTL with unconstrained `init_i` key-memory muxes (`gl_key2` + locked gates, representing full pre-constant hardware footprint).

Vivado, XSim, FPGA bitstream generation, and physical routing remain intentionally out of scope (`SKIPPED`) under the approved software-only protocol; historical Task G/H Vivado results remain preserved unchanged as external archival context only.

---

## 7. Functional and Formal Verification Acceptance Criteria

Every evaluated configuration must satisfy all criteria before entering comparative plots or tables:

1. **Sequential Icarus RTL Functional Pass (`--jobs 1`):**
   - Zero Windows driver instability (`compile_exit = 0`, `sim_exit = 0`) using sequential single-job invocation.
   - `T1`: zero corrupted vectors and zero corrupted bits on `train`, `val`, and `test`.
   - **Python-to-RTL Exact Cross-Check:** `0` bit/vector integer discrepancy between packed SystemVerilog `vvp` output (`T1`, `T2`, all $G$ `T3` injections, and seeded `T4`) and Python bit-parallel `model_corruption.evaluate()`.
2. **Yosys Formal Combinational Equivalence (`sat -verify -prove mismatch 0`):**
   - `open_bench`: `<bench>_g<G>_locked.bench` $\equiv$ `<bench>_g<G>_open.sv` across all $2^{n_{\text{pi}} + 2G}$ input+key assignments.
   - `activated`: `<bench>_orig.sv` $\equiv$ `<bench>_g<G>_top.sv` across all $2^{n_{\text{pi}}}$ primary inputs.
   - `single_fault_fixture`: `<bench>_g<G>_top #(.INITS)` $\equiv$ `<bench>_g<G>_activity_fixture (.init_i)` across all $2^{n_{\text{pi}}}$ primary inputs for all $G$ single-fault configurations.

---

## 8. Study Limitations and Scope Boundaries

1. **Security Non-Claim:** Fault-response metrics ($\text{VC}\%$, $\text{BC}\%$, output entropy, single-fault coverage, and generalization gap) measure functional output corruption under fixed/wrong key patterns; **they do not measure or establish resistance against SAT attacks, SMT key recovery, removal attacks, structural ML attacks, or brute-force security.** Any security claims in downstream tasks require direct security experiments.
2. **Software-Only Hardware Proxy:** Yosys generic `logic_cells` (`$_AND_`, `$_NAND_`, `$_OR_`, `$_NOR_`, `$_ORNOT_`, `$_XOR_`, `$_MUX_`, etc.) provide deterministic, reproducible technology-independent complexity comparisons, not FPGA slice/LUT packing, critical-path timing closure, or power dissipation.
3. **Finite Monte Carlo Precision:** With $N = 5,000$ vectors in `val` and `test` ($10,000$ in `train`), Monte Carlo proportions have worst-case binomial standard error $\approx \sqrt{0.25 / 5000} \approx 0.71\%$ ($\pm 1.39\%$ at 95% confidence), setting a baseline statistical noise floor when comparing close methods.
4. **Historical Greedy Absence:** Because `c880_greedy_select.py` is absent from the active repository, Task M's greedy comparator reflects a clean specification rather than an unverified reconstruction.

---

## 9. Pending Methodology Decisions (Requiring Sign-Off Prior to Selector Implementation)

The following two algorithmic choices were **not** pre-specified in Task L and must be explicitly approved before implementing Methods 2 and 3 in Task M:

| Decision ID | Topic | Options Under Consideration | Recommended Default |
|---|---|---|---|
| **L-D1** | Exact Greedy Baseline Objective (Method 2) | (A) Cumulative incremental greedy under `T2` all-bad corruption maximizing marginal `BC%` (or `VC%`) at each step $t=1\dots G$ on `train`; vs. (B) Static top-$G$ ranking under single-fault `T3` `BC%` on `train`. | Option (A) incremental `T2 BC%` (captures gate interaction & saturating cones), with deterministic tie-breaking by `source_gate_index`. |
| **L-D2** | Generalization-Aware Objective Formulation (Method 3) | Divide `train` into $K=5$ disjoint folds ($2,000$ vectors each) and maximize fold-regularized incremental score $\mu_{\text{score}} - \lambda \sigma_{\text{score}} + \alpha H_{\text{norm}}(\text{PO})$ (or worst-fold $\min_k \text{score}_k$), tuning $\lambda, \alpha$ on `val_vectors.mem`. | Tune $(\lambda, \alpha)$ strictly on `val_vectors.mem` over a small documented grid, keeping `test_vectors.mem` locked until final evaluation. |
| **L-D3** | Secondary Benchmark Scaling (`c880`, `c1908`) | Apply identical `10,000` / `5,000` / `5,000` disjoint split protocol to `c880` and `c1908` in Phase 2 after C432 comparator validation. | Same `10k / 5k / 5k` split protocol + historical `vectors.mem` secondary cross-check. |
