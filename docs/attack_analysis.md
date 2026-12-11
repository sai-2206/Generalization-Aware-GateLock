# Published security analysis

The paper's Table V reports the following observations. They are transcribed publication data, with “UNSAT Model” in each output column. The reproduction records no new benchmark-wide key-recovery outcomes. [GateLock, Table V](https://doi.org/10.1109/TVLSI.2023.3340350)

| Benchmark | 16-bit iterations | 16-bit seconds | 32-bit iterations | 32-bit seconds |
| --- | ---: | ---: | ---: | ---: |
| C432 | 8 | 0.023494 | 5 | 0.19515 |
| C880 | 2 | 0.022509 | 1 | 0.011458 |
| C1908 | 1 | 0.017569 | 1 | 0.016471 |

All technique comparisons below are literature only. The paper discusses its proposed explanations in Sec. III and Sec. IV-C(3), and gives the cited original attack literature in [10], [25]–[28], [33]–[37] and [39]. [GateLock, Table I and references](https://doi.org/10.1109/TVLSI.2023.3340350)

| Technique | Objective | Applicability concern raised by the paper | Status |
| --- | --- | --- | --- |
| Key sensitization | Observe the effect of individual key inputs at outputs | Two related keys affect each replacement and the valid mapping is input-dependent | NOT EXPERIMENTALLY TESTED |
| Removal | Detect and remove distinctive locking circuitry | The paper relies on dispersed replacement and the absence of a dedicated point-function block | NOT EXPERIMENTALLY TESTED |
| App-SAT | Produce an approximately correct function | The paper argues against its low-error premise. This baseline samples error for specified workloads only | NOT EXPERIMENTALLY TESTED |
| Double-DIP | Reduce effective candidate ambiguity | The paper discusses approaches tailored to point functions and low corruption | NOT EXPERIMENTALLY TESTED |
| Bypass | Recover working behavior by compensating for residual errors | The authors argue that dispersed corruptions undermine sparse-error assumptions | NOT EXPERIMENTALLY TESTED |
| Signature-based SAT | Infer key information from repeatable circuit signatures | The authors contrast GateLock's local replacement with point-function structures. This RTL still discloses uniform cells and wiring | NOT EXPERIMENTALLY TESTED |
| Bit-flipping | Distinguish locking structures by key effects | The authors contrast the proposed gate replacement with separable protection blocks | NOT EXPERIMENTALLY TESTED |
| FALL | Use functional and structural evidence about locking logic | The paper discusses prior stripped-function locking and claims mitigation in Table I. No independent evidence for this baseline | NOT EXPERIMENTALLY TESTED |
| IFS/KBM | Infer flip signals or key-bit mapping | The paper contrasts its scheme with CAS-Lock and lists mitigation in Table I. Uniform local mapping changes what an informed observer already knows | NOT EXPERIMENTALLY TESTED |

## Combinatorial comparison

Let b = 2^k. Paper Eq. 3 sums the ordered choices of lengths 1 through b as b!/(b−i)!. With r = b−i, the r limits are 0 through b−1. The printed Eq. 4 starts at 1 and omits a term of exactly b!. The script reports both totals after adding b and labels the finite-key model separately. For k=2, the printed expression gives 44 and the corrected expression gives 68. All eight recomputed printed totals match Table VI at the displayed precision. [GateLock, Eqs. 1–7 and Table VI](https://doi.org/10.1109/TVLSI.2023.3340350)

For b below 256 the script sums exact integer permutations. For b ≥ 256 it uses the first Stirling correction and log10 remainder bound 1/(360 b³ ln(10)). Replacing the finite reciprocal-factorial sums with e−1 and e, and dropping additive b at those scales, contributes less than 10^−100 in log10 units. Decimal arithmetic uses 80 significant digits. The CSV's remainder bound concerns truncation of the approximation. Arithmetic precision and displayed rounding are separate. At 128 external key bits, log10 of the modeled permutation total is a number roughly on the order of 10^40. This is a logarithm in an assumed model. The model does not supply a lower bound for recovering the hardware function or make SAT iterations comparable in cost to permutation checks. The regular local-LUT structure has the much smaller known-address table space described in [threat_model.md](threat_model.md). [GateLock, Sec. IV-C and Table VI](https://doi.org/10.1109/TVLSI.2023.3340350)

