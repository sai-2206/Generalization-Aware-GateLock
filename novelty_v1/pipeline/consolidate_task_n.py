#!/usr/bin/env python3
"""Consolidate C432 (Task M reuse), C880, and C1908 Task N evidence into unified deliverables."""

from __future__ import annotations

import csv
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "novelty_v1" / "pipeline"))

import check_baseline_freeze as freeze_mod  # noqa: E402
import dataset_gen as ds_mod  # noqa: E402

NOVELTY_CFG = ROOT / "novelty_v1" / "config" / "novelty_v1.json"
FROZEN_M = ROOT / "novelty_v1" / "config" / "task_m_frozen.json"
PRE_FREEZE_JSON = ROOT / "results" / "novelty_v1" / "pre_task_n_baseline_integrity.json"
TASK_M_DIR = ROOT / "results" / "task_m_c432_comparison"
TASK_N_PREP_LOG = ROOT / "results" / "task_n_full_comparison" / "logs" / "run_task_n_prep.log"
TASK_N_DIR = ROOT / "results" / "task_n_full_comparison"


def _read_csv(path: Path) -> list[dict]:
    with path.open("r", encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def _write_csv(path: Path, fieldnames: list[str], rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)


def main() -> int:
    t0 = time.monotonic()
    cfg = json.loads(NOVELTY_CFG.read_text(encoding="utf-8"))
    frozen_m = json.loads(FROZEN_M.read_text(encoding="utf-8"))

    # 1. Re-verify dataset integrity across c432, c880, c1908 (read-only) with fixed width labels
    ds_checks = []
    for bname in ("c432", "c880", "c1908"):
        mb = ds_mod.verify_c432_splits(cfg, bench_name=bname, generate=False)
        if not mb["all_checks_passed"]:
            raise RuntimeError(f"Dataset integrity check failed for {bname}")
        for r in mb["integrity_checks"]:
            ds_checks.append({"benchmark": bname, **r})
    _write_csv(TASK_N_DIR / "dataset_integrity.csv", list(ds_checks[0].keys()), ds_checks)

    c880_dir = ROOT / "results" / "novelty_v1" / "task_n_c880"
    c1908_dir = ROOT / "results" / "novelty_v1" / "task_n_c1908"

    # 2. Consolidate comparative_metrics.csv
    comp_rows = _read_csv(TASK_M_DIR / "comparative_metrics.csv")
    comp_rows.extend(_read_csv(c880_dir / "comparative_metrics.csv"))
    comp_rows.extend(_read_csv(c1908_dir / "comparative_metrics.csv"))
    _write_csv(TASK_N_DIR / "comparative_metrics.csv", list(comp_rows[0].keys()), comp_rows)

    # 3. Consolidate generalization_summary.csv
    gen_rows = _read_csv(TASK_M_DIR / "generalization_summary.csv")
    gen_rows.extend(_read_csv(c880_dir / "generalization_summary.csv"))
    gen_rows.extend(_read_csv(c1908_dir / "generalization_summary.csv"))
    _write_csv(TASK_N_DIR / "generalization_summary.csv", list(gen_rows[0].keys()), gen_rows)

    # 4. Consolidate random_seed_variability.csv (add benchmark="c432" for Task M rows)
    seed_rows = []
    for r in _read_csv(TASK_M_DIR / "random_seed_variability.csv"):
        seed_rows.append({"benchmark": "c432", **r})
    seed_rows.extend(_read_csv(c880_dir / "random_seed_variability.csv"))
    seed_rows.extend(_read_csv(c1908_dir / "random_seed_variability.csv"))
    _write_csv(TASK_N_DIR / "random_seed_variability.csv", list(seed_rows[0].keys()), seed_rows)

    # 5. Consolidate functional_verification_summary.csv (preserving Task M seed3/g16 FAIL_COMPILE)
    func_rows = []
    for r in _read_csv(TASK_M_DIR / "functional_verification_summary.csv"):
        func_rows.append({"benchmark": "c432", **r})
    func_rows.extend(_read_csv(c880_dir / "functional_verification_summary.csv"))
    func_rows.extend(_read_csv(c1908_dir / "functional_verification_summary.csv"))
    _write_csv(TASK_N_DIR / "functional_verification_summary.csv", list(func_rows[0].keys()), func_rows)

    # 6. Consolidate formal_verification_summary.csv
    formal_rows = []
    for r in _read_csv(TASK_M_DIR / "formal_verification_summary.csv"):
        formal_rows.append({"benchmark": "c432", **r})
    formal_rows.extend(_read_csv(c880_dir / "formal_verification_summary.csv"))
    formal_rows.extend(_read_csv(c1908_dir / "formal_verification_summary.csv"))
    _write_csv(TASK_N_DIR / "formal_verification_summary.csv", list(formal_rows[0].keys()), formal_rows)

    # 7. Consolidate yosys_resource_summary.csv
    yosys_rows = _read_csv(TASK_M_DIR / "yosys_resource_summary.csv")
    yosys_rows.extend(_read_csv(c880_dir / "yosys_resource_summary.csv"))
    yosys_rows.extend(_read_csv(c1908_dir / "yosys_resource_summary.csv"))
    _write_csv(TASK_N_DIR / "yosys_resource_summary.csv", list(yosys_rows[0].keys()), yosys_rows)

    # 8. Consolidate execution_runtime_summary.csv
    run_rows = []
    for r in _read_csv(TASK_M_DIR / "execution_runtime_summary.csv"):
        run_rows.append({"benchmark": "c432", **r, "provenance": "reused_from_task_m"})
    for r in _read_csv(c880_dir / "execution_runtime_summary.csv"):
        run_rows.append({**r, "provenance": "new_task_n"})
    for r in _read_csv(c1908_dir / "execution_runtime_summary.csv"):
        run_rows.append({**r, "provenance": "new_task_n"})
    _write_csv(TASK_N_DIR / "execution_runtime_summary.csv", list(run_rows[0].keys()), run_rows)

    # 9. Build full_comparison_manifest.csv for all 36 primary configurations
    manifest_rows = []
    for bname in ("c432", "c880", "c1908"):
        for method_id in ("random_frozen_seed1", "greedy_ref", "gen_aware"):
            for g in (8, 16, 32, 64):
                cfg_id = f"{bname}_g{g}"
                m_sub = [r for r in comp_rows if r["benchmark"] == bname and r["method"] == method_id and int(r["g"]) == g]
                f_sub = [r for r in func_rows if r["benchmark"] == bname and r["method"] == method_id and r["config"] == cfg_id]
                fo_sub = [r for r in formal_rows if r["benchmark"] == bname and r["method"] == method_id and r["config"] == cfg_id]
                y_sub = [r for r in yosys_rows if r["benchmark"] == bname and r["method"] == method_id and int(r["g"]) == g]

                rtl_ok = sum(1 for r in f_sub if r["rtl_status"] == "PASS" and r["python_rtl_match"] == "MATCH")
                fo_ok = sum(1 for r in fo_sub if r["status"] == "PASS_EQUIVALENT")
                yo_ok = sum(1 for r in y_sub if r["status"] == "PASS")
                all_ok = (len(m_sub) == 4) and (rtl_ok == 12) and (fo_ok == 3) and (yo_ok == 3)

                manifest_rows.append(
                    {
                        "config_id": f"{bname}_{method_id}_g{g}",
                        "benchmark": bname,
                        "method": method_id,
                        "g": g,
                        "parameters": (
                            f"seed=1"
                            if method_id == "random_frozen_seed1"
                            else "lambda=0.0; alpha=0.0"
                            if method_id == "greedy_ref"
                            else f"lambda={frozen_m['gen_aware']['lambda']}; alpha={frozen_m['gen_aware']['alpha']}; folds={frozen_m['gen_aware']['num_folds']}"
                        ),
                        "splits_python_evaluated": len(m_sub),
                        "rtl_sim_py_match": f"{rtl_ok}/{len(f_sub)}",
                        "formal_equiv_pass": f"{fo_ok}/{len(fo_sub)}",
                        "yosys_synth_pass": f"{yo_ok}/{len(y_sub)}",
                        "overall_status": "VERIFIED_COMPLETE" if all_ok else "PARTIAL_OR_FAILED",
                        "evidence_source": "reused_from_task_l_m" if bname == "c432" else "new_task_n",
                    }
                )
    _write_csv(TASK_N_DIR / "full_comparison_manifest.csv", list(manifest_rows[0].keys()), manifest_rows)

    # 10. Baseline freeze pre + post (68/68)
    pre_data = json.loads(PRE_FREEZE_JSON.read_text(encoding="utf-8"))
    post_data = freeze_mod.verify_manifest(ROOT / cfg["baseline_freeze_manifest"], "post_execution")
    integrity_rows = pre_data["rows"] + post_data["rows"]
    _write_csv(TASK_N_DIR / "baseline_integrity.csv", list(integrity_rows[0].keys()), integrity_rows)

    summary = {
        "completed_utc": datetime.now(timezone.utc).isoformat(),
        "consolidate_seconds": round(time.monotonic() - t0, 4),
        "pre_freeze_match": f"{pre_data['matched']}/{pre_data['total']}",
        "post_freeze_match": f"{post_data['matched']}/{post_data['total']}",
        "dataset_checks_pass": f"{sum(1 for r in ds_checks if r['status'] == 'PASS')}/{len(ds_checks)}",
        "primary_configs_complete": f"{sum(1 for r in manifest_rows if r['overall_status'] == 'VERIFIED_COMPLETE')}/{len(manifest_rows)}",
        "functional_rtl_pass": f"{sum(1 for r in func_rows if r['rtl_status'] == 'PASS')}/{len(func_rows)}",
        "functional_py_rtl_match": f"{sum(1 for r in func_rows if r['python_rtl_match'] == 'MATCH')}/{len(func_rows)}",
        "formal_equiv_pass": f"{sum(1 for r in formal_rows if r['status'] == 'PASS_EQUIVALENT')}/{len(formal_rows)}",
        "yosys_synth_pass": f"{sum(1 for r in yosys_rows if r['status'] == 'PASS')}/{len(yosys_rows)}",
    }
    (ROOT / "results" / "novelty_v1" / "task_n_consolidated_summary.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
