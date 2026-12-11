# Overleaf Compilation Instructions (Task Q1 Refined Package)

Upload `GateLock_IEEE_Refined_Overleaf.zip` to Overleaf (`Menu -> New Project -> Upload Project`) and compile with **pdfLaTeX** (`IEEEtran` conference format, **TeX Live 2023+**).

## Author & Layout Verification Checklist
1. Confirm the centered shared IEEE author block displays all three authors (`T. Chakri`, `M. K V N P Sai Dinesh`, `T. Sree R Vikas Gowd`), shared Electronics and Communication Department, Amrita Vishwa Vidyapeetham Bengaluru address, and all three complete email addresses without clipping or margin overflow.
2. Confirm exact **6-page** total length (`Pages: 6`) and balanced Page 6 columns via `\balance`.
3. Confirm `Table I`, `Table II` (`table*`), `Table III`, all 6 figures (`fig_arch_gatelock.pdf`, `fig_meth_workflow.pdf`, `fig01_t2_bit_corruption.pdf`, `fig03_held_out_subset_variability.pdf`, `fig04_generalization_gap.pdf`, `fig08_yosys_resource_overhead.pdf`), and all 12 numbered IEEE references (`[1]`–`[12]`, including 4 Amrita papers) render with zero overlaps, overflow, or unresolved `[?]` markers.
4. No local LaTeX compiler (`pdflatex`/`bibtex`) is installed on this Windows host; final PDF page-count and visual layout confirmation must be performed after Overleaf compilation.
