# Base-Paper Baseline vs. Comparative Methodologies Summary

**Project:** GateLock Base-Paper Reproduction & Generalization-Aware Gate Selection Novelty Study  
**Scope:** Software-only comparative synthesis across `c432`, `c880`, and `c1908` ($G \in \{8, 16, 32, 64\}$)

---

## 1. Side-by-Side Methodology Comparison

| Dimension | Base-Paper Reproduction (`random_frozen_seed1`) | Greedy Reference (`greedy_ref`) | Proposed Generalization-Aware (`gen_aware`) |
|---|---|---|---|
| **Origin & Status** | Canonical Task A–J baseline (`seed=1`, frozen) | New clean `novelty_v1` implementation (distinct from unavailable archived `c880_greedy_select.py`) | New `novelty_v1` methodology tuned strictly on C432 `val` & frozen across `c432, c880, c1908` |
| **Eligible Gate Pool** | 2-input `{AND, NAND, OR, NOR, XOR, XNOR}` via `bench.candidates()` | Identical (`c432`: `101`, `c880`: `255`, `c1908`: `378`) | Identical |
| **Locking Hardware Architecture** | `locked_<kind>.sv` + `gl_key2.sv` (4-bit LUT per locked gate, $2G$ external keys, $4G$ memory bits) | Identical | Identical |
| **Nested Prefix Property** | Nested shuffle (`S_8 ⊂ S_16 ⊂ S_32 ⊂ S_64`) | Inherently nested incremental selection (`t=1..64`) | Inherently nested incremental selection (`t=1..64`) |
| **Data Usage Policy** | Input-independent PRNG (`gatelock:select:<bench>:1`) | `train_vectors.mem` (`10,000` vectors) only | `train` (`10,000` as `5 × 2,000` folds); C432 `val` (`5,000`) used once to freeze $(\lambda, \alpha) = (5.0, 1.0)$; `test` held out |
| **Selection Criterion** | Uniform random permutation | $\max_g \text{T2 BC}\%(S_{t-1} \cup \{g\}, D_{\text{train}})$ | $\max_g [\mu_{\text{BC}} - \lambda \sigma_{\text{BC}} + \alpha H_{\text{norm}}(\text{PO})]$ |
| **Deterministic Tie-Breaking** | Deterministic PRNG seed | Lowest canonical `source_gate_index` ($\epsilon = 10^{-12}$) | Lowest canonical `source_gate_index` ($\epsilon = 10^{-12}$) |

---

## 2. Quantitative Summary on Held-Out Test ($N = 5,000$ Vectors)

Exact percentage-point (`pp`) differences are reported separately from relative percentage (`%`) differences in [final_comparative_results.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/task_o_final_closure/final_comparative_results.csv).

### 2.1 T2 All-Bad Bit Corruption (`T2 BC%`) vs. Frozen Random (`seed = 1`)

| Benchmark | $G$ | `random_seed1` | `greedy_ref` (`pp diff` / `rel %`) | `gen_aware` (`pp diff` / `rel %`) | `gen_aware` vs `greedy_ref` (`pp` / `rel %`) |
|---|---:|---:|---|---|---|
| `c432` | `8` | `26.5143%` | `40.3686%` (`+13.8543 pp` / `+52.25%`) | `42.1829%` (`+15.6686 pp` / `+59.09%`) | `+1.8143 pp` / `+4.49%` |
| `c432` | `16` | `29.6400%` | `40.7629%` (`+11.1229 pp` / `+37.53%`) | `45.5029%` (`+15.8629 pp` / `+53.52%`) | `+4.7400 pp` / `+11.63%` |
| `c432` | `32` | `36.6743%` | `40.7771%` (`+4.1028 pp` / `+11.19%`) | `45.2200%` (`+8.5457 pp` / `+23.30%`) | `+4.4429 pp` / `+10.90%` |
| `c432` | `64` | `37.5000%` | `42.0057%` (`+4.5057 pp` / `+12.02%`) | `41.3714%` (`+3.8714 pp` / `+10.32%`) | `-0.6343 pp` / `-1.51%` |
| `c880` | `8` | `12.0262%` | `33.4431%` (`+21.4169 pp` / `+178.09%`) | `33.4431%` (`+21.4169 pp` / `+178.09%`) | `0.0000 pp` / `0.00%` |
| `c880` | `16` | `8.9077%` | `48.0662%` (`+39.1585 pp` / `+439.60%`) | `47.9115%` (`+39.0038 pp` / `+437.87%`) | `-0.1547 pp` / `-0.32%` |
| `c880` | `32` | `15.3223%` | `53.7669%` (`+38.4446 pp` / `+250.91%`) | `53.6992%` (`+38.3769 pp` / `+250.46%`) | `-0.0677 pp` / `-0.13%` |
| `c880` | `64` | `28.5954%` | `54.5492%` (`+25.9538 pp` / `+90.76%`) | `54.9954%` (`+26.4000 pp` / `+92.32%`) | `+0.4462 pp` / `+0.82%` |
| `c1908` | `8` | `20.8984%` | `36.1352%` (`+15.2368 pp` / `+72.91%`) | `36.1064%` (`+15.2080 pp` / `+72.77%`) | `-0.0288 pp` / `-0.08%` |
| `c1908` | `16` | `23.0920%` | `68.0248%` (`+44.9328 pp` / `+194.58%`) | `68.0272%` (`+44.9352 pp` / `+194.59%`) | `+0.0024 pp` / `0.00%` |
| `c1908` | `32` | `30.9496%` | `95.7144%` (`+64.7648 pp` / `+209.26%`) | `95.6800%` (`+64.7304 pp` / `+209.15%`) | `-0.0344 pp` / `-0.04%` |
| `c1908` | `64` | `38.2768%` | `95.5544%` (`+57.2776 pp` / `+149.64%`) | `95.5904%` (`+57.3136 pp` / `+149.73%`) | `+0.0360 pp` / `+0.04%` |

### 2.2 Resource & Secondary Metric Comparison (`T3`, `T4`, Subset Std, Yosys)
- **Resource Overhead (`_open` vs `_orig`, `$scopeinfo` excluded):** `gen_aware` uses `156–295` logic cells (`+27.87%` to `+141.80%`) on `c432`, `270–419` (`+5.06%` to `+63.04%`) on `c880`, and `224–347` (`+9.27%` to `+69.27%`) on `c1908` — closely aligned with `greedy_ref` and `random_frozen_seed1` (and lower than `random_frozen_seed1`'s `+82.93%` at `c1908 G=64`).
- **T4 Fixed Pattern Trade-Off:** On `c432`, `greedy_ref` outperforms `gen_aware` across all $G$ (`+1.77` to `+15.36 pp`), whereas on `c1908`, `gen_aware` outperforms `greedy_ref` across all $G$ (`+1.10` to `+7.70 pp`), highlighting benchmark-dependent sensitivity to fixed partial keys.
- **Generalization Stability:** On `c432`, `gen_aware` lowers held-out 5-subset `T2 BC%` std across all $G$ (`0.2283–0.5460 pp` vs `greedy_ref` `0.4963–0.6456 pp`). On `c880` and `c1908`, natural multi-output averaging already keeps `|train - test|` tiny (`<= 0.23 pp`) across all methods.
