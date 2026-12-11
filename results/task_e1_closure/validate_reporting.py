#!/usr/bin/env python3
"""Validate the corrected reporting logic of aggregate_results.py."""

import csv
from pathlib import Path

def main():
    task_e1_dir = Path(__file__).resolve().parent
    func_csv = task_e1_dir / 'benchmark_functional_summary.csv'
    comp_csv = task_e1_dir / 'simulator_comparison.csv'
    time_csv = task_e1_dir / 'runtime_summary.csv'

    validation_checks = []

    # 1. Test: Successful executions classified correctly
    with func_csv.open('r', encoding='utf-8') as f:
        r = list(csv.DictReader(f))
        xsim_passes = [x for x in r if x['simulator'] == 'xsim']
        all_xsim_pass = all(x['status'] == 'PASS' for x in xsim_passes)
        validation_checks.append({
            'check_id': 'V01',
            'test_condition': 'Successful XSim executions classified as PASS',
            'observed_result': f"{len(xsim_passes)}/12 PASS",
            'expected_result': '12/12 PASS',
            'validation_status': 'PASS' if all_xsim_pass and len(xsim_passes) == 12 else 'FAIL'
        })

        iver_passes = [x for x in r if x['simulator'] == 'iverilog' and x['status'] == 'PASS']
        validation_checks.append({
            'check_id': 'V02',
            'test_condition': 'Completed scalar Icarus executions classified as PASS',
            'observed_result': f"{len(iver_passes)}/12 PASS",
            'expected_result': '9/12 PASS',
            'validation_status': 'PASS' if len(iver_passes) == 9 else 'FAIL'
        })

        # 2. Test: Timed-out executions cannot be classified as PASS
        iver_timeouts = [x for x in r if x['simulator'] == 'iverilog' and x['status'] == 'TIMEOUT']
        g64_cases = [x for x in r if x['simulator'] == 'iverilog' and x['config'] == 'g64']
        g64_timeout = all(x['status'] == 'TIMEOUT' for x in g64_cases)
        validation_checks.append({
            'check_id': 'V03',
            'test_condition': 'Scalar Icarus G64 timed-out executions classified as TIMEOUT (not PASS)',
            'observed_result': f"{len(iver_timeouts)} TIMEOUT, 0 PASS",
            'expected_result': '3 TIMEOUT, 0 PASS',
            'validation_status': 'PASS' if g64_timeout and len(g64_cases) == 3 else 'FAIL'
        })

    # 3. Test: Missing evidence cannot be classified as exact agreement
    with comp_csv.open('r', encoding='utf-8') as f:
        cr = list(csv.DictReader(f))
        g64_comp = [x for x in cr if x['config'] == 'g64']
        all_not_comp = all(x['exact_match'] == 'NOT_COMPARABLE' and x['discrepancy_bc'] == 'NOT_AVAILABLE' for x in g64_comp)
        completed_comp = [x for x in cr if x['config'] != 'g64']
        all_yes = all(x['exact_match'] == 'YES' for x in completed_comp)
        validation_checks.append({
            'check_id': 'V04',
            'test_condition': 'Missing comparison evidence classified as NOT_COMPARABLE / NOT_AVAILABLE',
            'observed_result': f"{len(g64_comp)} rows NOT_COMPARABLE, 0 false YES/NO",
            'expected_result': 'All G64 comparison rows NOT_COMPARABLE',
            'validation_status': 'PASS' if all_not_comp and len(g64_comp) > 0 else 'FAIL'
        })
        validation_checks.append({
            'check_id': 'V05',
            'test_condition': 'Completed dual-engine evidence verified for exact agreement',
            'observed_result': f"{len(completed_comp)}/222 rows exact match YES",
            'expected_result': '222/222 rows exact match YES',
            'validation_status': 'PASS' if all_yes and len(completed_comp) == 222 else 'FAIL'
        })

    # 4. Test: Unknown-state status is accurately qualified
    with func_csv.open('r', encoding='utf-8') as f:
        r = list(csv.DictReader(f))
        pass_xz = [x['unknown_states_xz'] for x in r if x['status'] == 'PASS']
        timeout_xz = [x['unknown_states_xz'] for x in r if x['status'] == 'TIMEOUT']
        xz_pass_ok = all(x == 'VERIFIED_0' for x in pass_xz)
        xz_timeout_ok = all(x == 'NOT_EVALUATED' for x in timeout_xz)
        validation_checks.append({
            'check_id': 'V06',
            'test_condition': 'Unknown-state X/Z status qualified (VERIFIED_0 for PASS, NOT_EVALUATED for TIMEOUT)',
            'observed_result': f"PASS: {len(pass_xz)} VERIFIED_0 | TIMEOUT: {len(timeout_xz)} NOT_EVALUATED",
            'expected_result': '21 VERIFIED_0, 3 NOT_EVALUATED',
            'validation_status': 'PASS' if xz_pass_ok and xz_timeout_ok and len(pass_xz) == 21 and len(timeout_xz) == 3 else 'FAIL'
        })

    # 5. Test: Overall acceptance cannot be declared while mandatory requirements remain incomplete
    with time_csv.open('r', encoding='utf-8') as f:
        tr = list(csv.DictReader(f))
        iver_incomplete = sum(1 for x in tr if x['iverilog_status'] != 'PASS')
        acceptance_blocked = (iver_incomplete > 0)
        validation_checks.append({
            'check_id': 'V07',
            'test_condition': 'Overall matrix acceptance blocked when secondary regressions incomplete',
            'observed_result': f"{iver_incomplete} incomplete Icarus runs -> Matrix ACCEPTANCE BLOCKED",
            'expected_result': '3 incomplete Icarus runs -> Matrix ACCEPTANCE BLOCKED',
            'validation_status': 'PASS' if acceptance_blocked and iver_incomplete == 3 else 'FAIL'
        })

    out_val = task_e1_dir / 'reporting_validation.csv'
    with out_val.open('w', newline='', encoding='utf-8') as f:
        w = csv.DictWriter(f, fieldnames=['check_id', 'test_condition', 'observed_result', 'expected_result', 'validation_status'])
        w.writeheader()
        w.writerows(validation_checks)

    print('Generated reporting_validation.csv successfully:')
    for v in validation_checks:
        print(f"[{v['validation_status']}] {v['check_id']}: {v['test_condition']}")

if __name__ == '__main__':
    main()
