# TASK Q — Complete IEEE Research Manuscript Preparation Report

**Status:** MANUSCRIPT & OVERLEAF SOURCE PACKAGE COMPLETE (`68/68` frozen baseline artifacts preserved; local PDF compilation pending Overleaf / TeX installation)  
**Target Directory:** [publication/task_q_ieee_manuscript](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/publication/task_q_ieee_manuscript)

---

## 1. Manuscript Summary

- **Title:** *Generalization-Aware Fault-Impact-Based Gate Selection for Input-Dependent Logic Locking*
- **Document Class:** `\documentclass[conference]{IEEEtran}` (`10pt` standard IEEE conference double-column format, standard margins, `\usepackage{balance}` on final column)
- **Sections Included:** Abstract, Keywords (`6` terms), **I. Introduction**, **II. Related Work** (`II-A`, `II-B`), **III. Baseline GateLock Architecture** (`III-A`, `III-B`), **IV. Proposed Methodology** (`IV-A`–`IV-C`), **V. Experimental Setup**, **VI. Results and Discussion** (`VI-A`–`VI-G`), **VII. Limitations and Future Scope**, **VIII. Conclusion**, and **References** (`18` entries).
- **Author Placeholders:** Clean placeholder block (`Author Placeholder 1..4`, `[Department and Institution Placeholder]`, placeholder emails) without invented names or acknowledgments.
- **Visual Assets (`figures/`):**
  1. [fig_arch_gatelock.pdf](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/publication/task_q_ieee_manuscript/figures/fig_arch_gatelock.pdf) (original reproduced GateLock diagram matching `gl_key2`, 6 primitives, and 3 RTL wrappers)
  2. [fig_meth_workflow.pdf](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/publication/task_q_ieee_manuscript/figures/fig_meth_workflow.pdf) (original comparative & validation-isolated methodology workflow)
  3. [fig01_t2_bit_corruption.pdf](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/publication/task_q_ieee_manuscript/figures/fig01_t2_bit_corruption.pdf)
  4. [fig03_held_out_subset_variability.pdf](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/publication/task_q_ieee_manuscript/figures/fig03_held_out_subset_variability.pdf)
  5. [fig04_generalization_gap.pdf](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/publication/task_q_ieee_manuscript/figures/fig04_generalization_gap.pdf)
  6. [fig08_yosys_resource_overhead.pdf](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/publication/task_q_ieee_manuscript/figures/fig08_yosys_resource_overhead.pdf)
- **Tables (`3`):** Table I (Benchmark characteristics & pools), Table II (Held-out test summary & 12-pair win/tie/loss), and Table III (Programmatic verification & retry accounting).

---

## 2. Reference & Amrita Institutional Verification

- **Total Verified References:** `18` (`100%` cited in [main.tex](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/publication/task_q_ieee_manuscript/main.tex), `0` uncited, `0` missing BibTeX keys).
- **Mandatory Amrita Vishwa Vidyapeetham References (`5 >= 4` required, 2021–2025):**
  1. `[14]` N. Bysani, V. Mallela, M. A. Siddiqui, S. Agrawal (*ICICACS 2025*, DOI `10.1109/ICICACS65178.2025.10967711`) — IDKLL vs. SARLock comparative study.
  2. `[15]` M. I. Shiny, M. Nirmala Devi (*Mobile Networks and Applications*, vol. 27, no. 3, pp. 1000–1018, 2022, DOI `10.1007/s11036-021-01857-8`) — scan & logic locking obfuscation.
  3. `[16]` E. Roshan, V. G. Nishanth, N. Mohankumar (*IEEE IEMCON 2021*, DOI `10.1109/IEMCON53756.2021.9623118`) — Y86 processor logic locking.
  4. `[17]` S. K. Tiwari, S. R. Ramesh (*IEEE INDICON 2023*, pp. 85–90, DOI `10.1109/INDICON59947.2023.10440804`) — path-delay hardware Trojan detection.
  5. `[18]` M. Gowtham, K. S. Harsha, J. Nikhil, M. S. Eswar, S. R. Ramesh (*IEEE ICCES 2021*, pp. 1451–1456, DOI `10.1109/ICCES51350.2021.9489081`) — ML-based netlist hardware Trojan detection.
- Full verification details are recorded in [reference_verification.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/publication/task_q_ieee_manuscript/reference_verification.csv) and [amrita_reference_verification.csv](file:///S:/HST/GateLock_Antigravity/GateLock_Base_Paper/publication/task_q_ieee_manuscript/amrita_reference_verification.csv).

---

## 3. Static Audit & Local Compilation Status

| Check Item | Verification Result | Notes |
|---|---|---|
| LaTeX Compiler Availability | NOT INSTALLED | Checked `where pdflatex xelatex bibtex latexmk tectonic`, `C:\texlive`, `MiKTeX`; no software installed per constraint |
| Static `main.tex` / `references.bib` Audit | PASS | Zero backticks, zero absolute paths, `18/18` citations resolved, `0` missing labels, `6/6` relative figure PDFs present |
| Quantitative & Nuance Audit | PASS | Every claim mapped to evidence in `manuscript_claim_evidence.csv` (incl. C1908 `G=32` `95.6800%` peak vs `G=64` `95.5904%`, `155/156` RTL vs `620/624` cross-checks, `30.2400%` C432 `seed=3 G=16` Python metric, `6W/1T/5L` non-universal trade-off, generic Yosys vs physical PPA boundary) |
| Overleaf Package (`GateLock_IEEE_Overleaf.zip`) | READY | Contains `main.tex`, `references.bib`, and `figures/*.pdf` only; zero host-specific paths |
| Compiled PDF (`GateLock_Novelty_IEEE_Paper.pdf`) & 6-Page / Visual Column Check | PENDING OVERLEAF COMPILE | Upload `GateLock_IEEE_Overleaf.zip` to Overleaf (`pdfLaTeX`), verify 6 pages and balanced Page 6 columns, and export PDF |
| Post-Task Q Frozen Baseline Check | PASS (`68/68`) | Verified via `check_baseline_freeze.py --phase post_task_q` |
