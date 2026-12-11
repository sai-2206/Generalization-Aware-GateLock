"""Recompute the paper's combinatorial model and the missing r=0 term."""
import argparse
import csv
from decimal import Decimal, localcontext
from math import factorial
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PUBLISHED = ("44", "3.60E+13", "2.18E+89", "1.47E+507", "9.31E+2639",
             "6.26E+13019", "2.07E+61936", "8.87E+287193")
PI = Decimal("3.141592653589793238462643383279502884197169399375105820974944592307816406286208998628")

def small_counts(b):
    # Sum b!/(b-i)! as integers, progressing from P(b,1).
    term = b
    corrected = b
    for i in range(1, b):
        term *= b-i
        corrected += term
    return b + corrected - factorial(b), b + corrected

def large_logs(b):
    x = Decimal(b)
    half = Decimal("0.5")
    ln10 = Decimal(10).ln()
    main = (x + half)*x.ln() - x + half*(2*PI).ln() + 1/(12*x)
    e = Decimal(1).exp()
    # Bounds in log units. For b >= 256 the excluded tail and additive b
    # together contribute less than 10^-100 in log10 space.
    error = 1/(360*x**3*ln10) + Decimal("1e-100")
    return (main + (e-1).ln())/ln10, (main+1)/ln10, error

def logs(b):
    if b < 256:
        return *(Decimal(c).log10() for c in small_counts(b)), Decimal(0)
    return large_logs(b)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-id", required=True)
    args = ap.parse_args()
    if not args.run_id.replace("-", "").replace("_", "").isalnum():
        ap.error("Invalid run ID")
    out = ROOT / "results/theory" / args.run_id
    out.mkdir(parents=True)
    with localcontext() as ctx:
        ctx.prec = 80
        with (out / "table_vi.csv").open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(("k","n","SARLock","ASB","TTLock","CAS","SAS","paper_displayed_total",
                             "printed_formula_total_3sig","corrected_total_3sig","log10_printed_total",
                             "log10_corrected_total","log10_printed_PC","log10_corrected_PC","print_matches_3sig"))
            for n, displayed in enumerate(PUBLISHED, 1):
                k, b = 2*n, 1 << (2*n)
                published, corrected, _ = logs(b)
                def sci(log):
                    exp = int(log)
                    return f"{(Decimal(10)**(log-exp)):.2f}E+{exp}"
                if b < 256:
                    print_pc, corrected_pc = (Decimal(v-b).log10() for v in small_counts(b))
                else:
                    print_pc, corrected_pc = published, corrected
                shown = str(small_counts(b)[0]) if b < 10 else sci(published)
                writer.writerow((k,n,b,1<<n,b,1<<n,((1<<n)+8)//2,displayed,shown,
                                 str(small_counts(b)[1]) if b < 10 else sci(corrected),
                                 f"{published:.12f}",f"{corrected:.12f}",f"{print_pc:.12f}",
                                 f"{corrected_pc:.12f}",Decimal(shown)==Decimal(displayed)))
        main_rows = []
        with (out / "large_keys.csv").open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(("fixed_key_bits","fixed_key_space","anti_sat_model","logical_memory_bits",
                             "known_address_table_space","log10_fixed","log10_total_printed",
                             "log10_total_corrected","stirling_truncation_bound_log10"))
            for k in (16,32,64,128):
                b = 1 << k
                printed, corrected, err = logs(b)
                fixed = Decimal(b).log10()
                writer.writerow((k,b,1<<(k//2),2*k,1<<(2*k),f"{fixed:.12f}",
                                 f"{printed:.30f}",f"{corrected:.30f}",f"{err:.3E}"))
                main_rows.append((k, fixed, printed, corrected))
    import os
    os.environ.setdefault("MPLCONFIGDIR", str(out / "matplotlib_cache"))
    import matplotlib
    matplotlib.use("Agg")
    import os
    os.environ.setdefault("MPLCONFIGDIR", str(out / "matplotlib_cache"))
    import matplotlib.pyplot as plt
    x, fixed, printed, corrected = zip(*main_rows)
    fig, ax = plt.subplots(figsize=(8, 4.5), layout="constrained")
    ax.semilogy(x, fixed, "o-", label="Fixed-key space")
    ax.semilogy(x, corrected, "s-", label="Corrected GateLock permutation model")
    ax.semilogy(x, printed, "k+", label="Printed GateLock model")
    ax.set(xlabel="External key width (bits)", ylabel="log₁₀(count), logarithmic axis", xticks=x)
    ax.grid(True, alpha=0.25)
    ax.legend()
    fig.savefig(out / "theoretical_search_spaces.png", dpi=160)
    plt.close(fig)
    print(out)

if __name__ == "__main__":
    main()

