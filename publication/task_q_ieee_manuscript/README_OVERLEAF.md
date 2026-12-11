# Overleaf Compilation Instructions (`GateLock_IEEE_Overleaf.zip`)

Because no local LaTeX installation (`pdflatex` / `bibtex` / `IEEEtran.cls`) is present on this host workstation, compile the manuscript using **Overleaf** (or any workstation with TeX Live + `IEEEtran`).

## 1. Upload & Compiler Settings
1. Open Overleaf and choose **New Project -> Upload Project**.
2. Upload `GateLock_IEEE_Overleaf.zip` (which contains `main.tex`, `references.bib`, and `figures/*.pdf` using strictly relative paths).
3. In **Menu -> Settings**, confirm:
   - **Compiler:** `pdfLaTeX`
   - **Main document:** `main.tex`
   - **TeX Live version:** 2023 or newer (includes standard `IEEEtran.cls`, `booktabs`, `balance`, `cite`).
4. Click **Recompile**.

## 2. Six-Page & Quality Verification Checklist After Compiling
Once compiled in Overleaf, verify all of the following before exporting `GateLock_Novelty_IEEE_Paper.pdf`:
1. **Exact Page Count:** Confirm the PDF is **6 pages** cleanly (`Pages: 6`). Do **not** alter `\documentclass[conference]{IEEEtran}` font sizes (`10pt`) or margins; if minor whitespace adjustment (`±2–4` lines) is ever needed, adjust table/figure float placement (`[t]` / `[t!]`) cleanly.
2. **Column Balancing:** Confirm Page 6 columns are visually balanced via `\balance` above `\bibliography{references}`.
3. **Citations & Cross-References:** Confirm all 18 references (`[1]`–`[18]`) resolve with zero `[?]` or `??` markers.
4. **Author Block Placeholders:** Replace `Author Placeholder 1..4`, `[Department and Institution Placeholder]`, and placeholder emails before final submission.
5. **Download PDF:** Save the compiled PDF from Overleaf as `GateLock_Novelty_IEEE_Paper.pdf` into `publication/task_q_ieee_manuscript/`.
