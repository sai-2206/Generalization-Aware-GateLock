"""Conventional fixed-key SAT attack evaluation for GateLock.

Implements the standard distinguishing-input methodology from Subramanyan et al.
using the generated open locked BENCH netlist and original benchmark as oracle.
Runs all 12 configurations: C432/C880/C1908 × G={8,16,32,64}.

The attacker model uses a single fixed external key shared across all input
observations. The oracle provides functional outputs only — no access to the
key LUT contents or gate-selection metadata.
"""
import argparse
import csv
import hashlib
import json
import os
import sys
import time
from pathlib import Path

# Project root
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts"))
from bench import parse, sha, candidates, LOGIC
from generate import TERMS

try:
    from pysat.solvers import Solver
    from pysat.formula import CNF
    PYSAT_AVAILABLE = True
except ImportError:
    PYSAT_AVAILABLE = False


# ---------------------------------------------------------------------------
# CNF Encoder for combinational BENCH circuits
# ---------------------------------------------------------------------------

class BENCHEncoder:
    """Encode a BENCH circuit into CNF clauses with Tseitin transformation."""

    def __init__(self):
        self._next_var = 1
        self._vars = {}

    def var(self, name):
        """Get or create a SAT variable for a named net."""
        if name not in self._vars:
            self._vars[name] = self._next_var
            self._next_var += 1
        return self._vars[name]

    def fresh(self):
        """Create a fresh anonymous variable."""
        v = self._next_var
        self._next_var += 1
        return v

    @property
    def num_vars(self):
        return self._next_var - 1

    def encode_gate(self, op, output_var, input_vars):
        """Return CNF clauses for gate_output = OP(inputs) using Tseitin."""
        clauses = []
        y = output_var

        if op == "BUF":
            a = input_vars[0]
            clauses.append([-a, y])
            clauses.append([a, -y])

        elif op == "NOT":
            a = input_vars[0]
            clauses.append([a, y])
            clauses.append([-a, -y])

        elif op == "AND":
            # y = AND(a1, a2, ...) → y ↔ (a1 ∧ a2 ∧ ...)
            clauses.append([-y] + input_vars)
            for a in input_vars:
                clauses.append([y, -a])

        elif op == "NAND":
            # y = ¬AND(inputs)
            clauses.append([y] + input_vars)
            for a in input_vars:
                clauses.append([-y, -a])

        elif op == "OR":
            # y = OR(inputs) → y ↔ (a1 ∨ a2 ∨ ...)
            clauses.append([y] + [-a for a in input_vars])
            for a in input_vars:
                clauses.append([-y, a])

        elif op == "NOR":
            # y = ¬OR(inputs)
            clauses.append([-y] + [-a for a in input_vars])
            for a in input_vars:
                clauses.append([y, a])

        elif op == "XOR":
            # For 2-input XOR: y = a ⊕ b
            if len(input_vars) == 2:
                a, b = input_vars
                clauses.append([-y, -a, -b])
                clauses.append([-y, a, b])
                clauses.append([y, -a, b])
                clauses.append([y, a, -b])
            else:
                # Chain: reduce pairwise
                prev = input_vars[0]
                for inp in input_vars[1:]:
                    t = self.fresh()
                    clauses.append([-t, -prev, -inp])
                    clauses.append([-t, prev, inp])
                    clauses.append([t, -prev, inp])
                    clauses.append([t, prev, -inp])
                    prev = t
                clauses.append([-y, prev])
                clauses.append([y, -prev])

        elif op == "XNOR":
            if len(input_vars) == 2:
                a, b = input_vars
                clauses.append([y, -a, -b])
                clauses.append([y, a, b])
                clauses.append([-y, -a, b])
                clauses.append([-y, a, -b])
            else:
                prev = input_vars[0]
                for inp in input_vars[1:]:
                    t = self.fresh()
                    clauses.append([-t, -prev, -inp])
                    clauses.append([-t, prev, inp])
                    clauses.append([t, -prev, inp])
                    clauses.append([t, prev, -inp])
                    prev = t
                # XNOR = NOT XOR
                clauses.append([y, prev])
                clauses.append([-y, -prev])

        return clauses

    def encode_circuit(self, circuit, prefix, npi, include_keys=True):
        """Encode a BENCH circuit into CNF.

        Returns (clauses, input_vars, output_vars, key_vars).
        input_vars are the primary data inputs (first npi).
        key_vars are the remaining inputs (keyinput*).
        """
        clauses = []
        # Create variables for all inputs
        input_vars = []
        key_vars = []
        for i, name in enumerate(circuit.inputs):
            v = self.var(f"{prefix}_{name}")
            if i < npi:
                input_vars.append(v)
            else:
                key_vars.append(v)

        # Encode all gates
        for gate in circuit.gates:
            out_v = self.var(f"{prefix}_{gate.output}")
            in_vs = [self.var(f"{prefix}_{a}") for a in gate.args]
            clauses.extend(self.encode_gate(gate.op, out_v, in_vs))

        # Output variables
        output_vars = [self.var(f"{prefix}_{name}") for name in circuit.outputs]

        return clauses, input_vars, output_vars, key_vars


def evaluate_circuit(circuit, npi, input_values, key_values=None):
    """Evaluate a combinational circuit on a given input/key assignment.

    input_values: dict mapping input name to bool
    key_values: dict mapping key input name to bool (or None for original)
    Returns: dict mapping output name to bool.
    """
    vals = {}
    for i, name in enumerate(circuit.inputs):
        if i < npi:
            vals[name] = input_values.get(name, False)
        elif key_values is not None:
            vals[name] = key_values.get(name, False)

    for gate in circuit.gates:
        args = [vals[a] for a in gate.args]
        if gate.op == "BUF":
            vals[gate.output] = args[0]
        elif gate.op == "NOT":
            vals[gate.output] = not args[0]
        elif gate.op == "AND":
            vals[gate.output] = all(args)
        elif gate.op == "NAND":
            vals[gate.output] = not all(args)
        elif gate.op == "OR":
            vals[gate.output] = any(args)
        elif gate.op == "NOR":
            vals[gate.output] = not any(args)
        elif gate.op == "XOR":
            r = False
            for a in args:
                r = r ^ a
            vals[gate.output] = r
        elif gate.op == "XNOR":
            r = False
            for a in args:
                r = r ^ a
            vals[gate.output] = not r

    return {name: vals[name] for name in circuit.outputs}


def oracle_query(original_circuit, npi, data_bits):
    """Query the original circuit oracle with a data input vector.

    data_bits: integer encoding of the PI vector (LSB = first input).
    Returns: integer encoding of the output vector.
    """
    vals = {}
    for i, name in enumerate(original_circuit.inputs):
        vals[name] = bool((data_bits >> i) & 1)

    result = evaluate_circuit(original_circuit, npi, vals)
    out = 0
    for i, name in enumerate(original_circuit.outputs):
        if result[name]:
            out |= (1 << i)
    return out


def sat_attack(benchmark_name, g, original_bench_path, locked_bench_path,
               timeout_s=300, run_dir=None):
    """Run the conventional fixed-key SAT attack on a single configuration.

    Returns a result dict with status, DIPs, timing, etc.
    """
    if not PYSAT_AVAILABLE:
        return {"status": "BLOCKED", "reason": "PySAT not available"}

    start_time = time.monotonic()

    # Parse circuits
    original = parse(Path(original_bench_path))
    locked = parse(Path(locked_bench_path), allow_key_ports=True)

    npi = len(original.inputs)
    npo = len(original.outputs)
    nkey = len(locked.inputs) - npi  # Should be 2*g

    assert nkey == 2 * g, f"Expected {2*g} key inputs, got {nkey}"

    # DIP trace
    dip_trace = []
    iterations = 0
    solver_time_total = 0.0

    # Encode two copies of the locked circuit with SHARED key but different data
    enc = BENCHEncoder()

    # Shared key variables
    key_vars = [enc.var(f"shared_key_{i}") for i in range(nkey)]

    # We build an incremental solver
    solver = Solver(name="minisat22", bootstrap_with=[])

    # Encode the locked circuit once with copy prefix "C1" and "C2"
    # Both share the same key variables
    def add_locked_copy(prefix):
        """Add a copy of the locked circuit, using the shared key vars."""
        clauses = []
        input_vars = []
        for i, name in enumerate(locked.inputs):
            v = enc.var(f"{prefix}_{name}")
            if i < npi:
                input_vars.append(v)
            else:
                # Key variable — tie to shared key
                ki = i - npi
                # Enforce: prefix_keyinput_i == shared_key_i
                clauses.append([-v, key_vars[ki]])
                clauses.append([v, -key_vars[ki]])

        for gate in locked.gates:
            out_v = enc.var(f"{prefix}_{gate.output}")
            in_vs = [enc.var(f"{prefix}_{a}") for a in gate.args]
            clauses.extend(enc.encode_gate(gate.op, out_v, in_vs))

        output_vars = [enc.var(f"{prefix}_{name}") for name in locked.outputs]
        return clauses, input_vars, output_vars

    c1_clauses, c1_data, c1_out = add_locked_copy("C1")
    c2_clauses, c2_data, c2_out = add_locked_copy("C2")

    for cl in c1_clauses + c2_clauses:
        solver.add_clause(cl)

    # Tie data inputs together (same DIP candidate)
    # Actually in the DIP search, we look for an input where C1(key, x) != C2(key, x)
    # but that's wrong — in the standard SAT attack, we have TWO candidate keys.
    # Let me re-approach this correctly.

    # Standard SAT attack (Subramanyan et al.):
    # 1. Maintain accumulated key constraints from previous DIPs
    # 2. Find a DIP: an input x such that there exist two key candidates k1,k2
    #    satisfying all previous constraints, but C(x, k1) != C(x, k2)
    # 3. Query oracle for f(x), add constraint: C(x, k) = f(x) for the shared key
    # 4. Repeat until no DIP exists

    # So we need: two copies of the key, one copy of data
    solver = Solver(name="minisat22", bootstrap_with=[])
    enc = BENCHEncoder()

    # Two key copies
    key1_vars = [enc.var(f"key1_{i}") for i in range(nkey)]
    key2_vars = [enc.var(f"key2_{i}") for i in range(nkey)]

    # Data input (shared)
    data_vars = [enc.var(f"data_{i}") for i in range(npi)]

    def encode_locked_with_key(prefix, key_v):
        """Encode locked circuit with given data_vars and key variables."""
        clauses = []
        for i, name in enumerate(locked.inputs):
            v = enc.var(f"{prefix}_{name}")
            if i < npi:
                # Tie to shared data
                clauses.append([-v, data_vars[i]])
                clauses.append([v, -data_vars[i]])
            else:
                ki = i - npi
                clauses.append([-v, key_v[ki]])
                clauses.append([v, -key_v[ki]])

        for gate in locked.gates:
            out_v = enc.var(f"{prefix}_{gate.output}")
            in_vs = [enc.var(f"{prefix}_{a}") for a in gate.args]
            clauses.extend(enc.encode_gate(gate.op, out_v, in_vs))

        output_vars = [enc.var(f"{prefix}_{name}") for name in locked.outputs]
        return clauses, output_vars

    c1_clauses, c1_out = encode_locked_with_key("L1", key1_vars)
    c2_clauses, c2_out = encode_locked_with_key("L2", key2_vars)

    for cl in c1_clauses + c2_clauses:
        solver.add_clause(cl)

    # Mismatch: at least one output differs between L1 and L2
    # XOR each pair of outputs, OR the results
    mismatch_vars = []
    for i in range(npo):
        xv = enc.fresh()
        # xv = c1_out[i] XOR c2_out[i]
        solver.add_clause([-xv, -c1_out[i], -c2_out[i]])
        solver.add_clause([-xv, c1_out[i], c2_out[i]])
        solver.add_clause([xv, -c1_out[i], c2_out[i]])
        solver.add_clause([xv, c1_out[i], -c2_out[i]])
        mismatch_vars.append(xv)

    # At least one mismatch
    solver.add_clause(mismatch_vars)

    # Main SAT attack loop
    while True:
        elapsed = time.monotonic() - start_time
        if elapsed > timeout_s:
            status = "TIMEOUT"
            break

        iterations += 1
        s_start = time.monotonic()
        sat_result = solver.solve()
        s_elapsed = time.monotonic() - s_start
        solver_time_total += s_elapsed

        if not sat_result:
            # No more distinguishing inputs — fixed key constraints are inconsistent
            # or the remaining candidates are indistinguishable
            status = "UNSAT_FIXED_KEY"
            break

        # Extract the DIP (data input that distinguishes two key candidates)
        model = solver.get_model()
        model_set = set(model)

        dip_value = 0
        for i in range(npi):
            if data_vars[i] in model_set:
                dip_value |= (1 << i)

        # Query the oracle
        oracle_output = oracle_query(original, npi, dip_value)

        dip_entry = {
            "iteration": iterations,
            "dip_value": dip_value,
            "dip_binary": format(dip_value, f"0{npi}b"),
            "oracle_output": oracle_output,
            "oracle_binary": format(oracle_output, f"0{npo}b"),
            "solver_seconds": round(s_elapsed, 6),
        }
        dip_trace.append(dip_entry)

        # Add constraint: for BOTH key candidates, C(dip, key) must equal oracle output
        # This is done by encoding a fresh copy of the locked circuit for this DIP
        # with fixed data inputs and constraining outputs to match oracle
        for key_prefix, key_v in [("K1", key1_vars), ("K2", key2_vars)]:
            pfx = f"DIP{iterations}_{key_prefix}"
            # Create fresh circuit encoding with the DIP fixed
            for i, name in enumerate(locked.inputs):
                v = enc.var(f"{pfx}_{name}")
                if i < npi:
                    # Fix data to DIP value
                    bit = (dip_value >> i) & 1
                    solver.add_clause([v] if bit else [-v])
                else:
                    ki = i - npi
                    solver.add_clause([-v, key_v[ki]])
                    solver.add_clause([v, -key_v[ki]])

            for gate in locked.gates:
                out_v = enc.var(f"{pfx}_{gate.output}")
                in_vs = [enc.var(f"{pfx}_{a}") for a in gate.args]
                for cl in enc.encode_gate(gate.op, out_v, in_vs):
                    solver.add_clause(cl)

            # Constrain outputs to match oracle
            for i, name in enumerate(locked.outputs):
                out_v = enc.var(f"{pfx}_{name}")
                bit = (oracle_output >> i) & 1
                solver.add_clause([out_v] if bit else [-out_v])

    total_time = time.monotonic() - start_time

    # If UNSAT, try to extract a candidate key from the last satisfying model
    # Actually when UNSAT, no model exists. Try one more solve without the mismatch clause
    # to find any remaining consistent key candidate.
    candidate_key = None
    validation_status = None
    counterexample = None

    if status == "UNSAT_FIXED_KEY":
        # Create a new solver with just key1 constraints to find a surviving candidate
        check_solver = Solver(name="minisat22", bootstrap_with=[])
        check_enc = BENCHEncoder()
        check_key = [check_enc.var(f"ck_{i}") for i in range(nkey)]

        # Replay all DIP constraints
        all_dip_solvable = True
        for dip in dip_trace:
            pfx = f"CHECK_{dip['iteration']}"
            for i, name in enumerate(locked.inputs):
                v = check_enc.var(f"{pfx}_{name}")
                if i < npi:
                    bit = (dip["dip_value"] >> i) & 1
                    check_solver.add_clause([v] if bit else [-v])
                else:
                    ki = i - npi
                    check_solver.add_clause([-v, check_key[ki]])
                    check_solver.add_clause([v, -check_key[ki]])

            for gate in locked.gates:
                out_v = check_enc.var(f"{pfx}_{gate.output}")
                in_vs = [check_enc.var(f"{pfx}_{a}") for a in gate.args]
                for cl in check_enc.encode_gate(gate.op, out_v, in_vs):
                    check_solver.add_clause(cl)

            for i, name in enumerate(locked.outputs):
                out_v = check_enc.var(f"{pfx}_{name}")
                bit = (dip["oracle_output"] >> i) & 1
                check_solver.add_clause([out_v] if bit else [-out_v])

        if check_solver.solve():
            check_model = set(check_solver.get_model())
            candidate_key = 0
            for i in range(nkey):
                if check_key[i] in check_model:
                    candidate_key |= (1 << i)

            # Independent global equivalence check against oracle
            # Test all possible PI values (or at least many)
            # For efficiency, use a SAT-based miter check
            miter_enc = BENCHEncoder()
            miter_solver = Solver(name="minisat22", bootstrap_with=[])

            # Encode original
            orig_clauses, orig_in, orig_out, _ = miter_enc.encode_circuit(
                original, "orig", npi, include_keys=False)
            for cl in orig_clauses:
                miter_solver.add_clause(cl)

            # Encode locked with candidate key fixed
            for i, name in enumerate(locked.inputs):
                v = miter_enc.var(f"locked_{name}")
                if i < npi:
                    # Tie to same data as original
                    miter_solver.add_clause([-v, orig_in[i]])
                    miter_solver.add_clause([v, -orig_in[i]])
                else:
                    ki = i - npi
                    bit = (candidate_key >> ki) & 1
                    miter_solver.add_clause([v] if bit else [-v])

            for gate in locked.gates:
                out_v = miter_enc.var(f"locked_{gate.output}")
                in_vs = [miter_enc.var(f"locked_{a}") for a in gate.args]
                for cl in miter_enc.encode_gate(gate.op, out_v, in_vs):
                    miter_solver.add_clause(cl)

            locked_out = [miter_enc.var(f"locked_{name}") for name in locked.outputs]

            # Mismatch
            xor_vars = []
            for i in range(npo):
                xv = miter_enc.fresh()
                miter_solver.add_clause([-xv, -orig_out[i], -locked_out[i]])
                miter_solver.add_clause([-xv, orig_out[i], locked_out[i]])
                miter_solver.add_clause([xv, -orig_out[i], locked_out[i]])
                miter_solver.add_clause([xv, orig_out[i], -locked_out[i]])
                xor_vars.append(xv)
            miter_solver.add_clause(xor_vars)

            if miter_solver.solve():
                validation_status = "RECOVERY_FAILED"
                # Extract counterexample
                m = set(miter_solver.get_model())
                ce_input = 0
                for i in range(npi):
                    if orig_in[i] in m:
                        ce_input |= (1 << i)
                counterexample = {
                    "input": ce_input,
                    "input_binary": format(ce_input, f"0{npi}b"),
                }
                status = "RECOVERY_FAILED"
            else:
                validation_status = "EQUIVALENT"
                status = "RECOVERED_EQUIVALENT"
            miter_solver.delete()
        else:
            # No consistent key remains
            validation_status = "NO_CANDIDATE"
        check_solver.delete()

    solver.delete()

    result = {
        "benchmark": benchmark_name,
        "gates": g,
        "external_key_bits": 2 * g,
        "seed": 1,
        "original_bench": str(original_bench_path),
        "locked_bench": str(locked_bench_path),
        "original_sha256": sha(Path(original_bench_path)),
        "locked_sha256": sha(Path(locked_bench_path)),
        "solver": "minisat22",
        "solver_library": "PySAT",
        "timeout_s": timeout_s,
        "wall_seconds": round(total_time, 6),
        "solver_seconds": round(solver_time_total, 6),
        "dips": iterations if status != "TIMEOUT" else iterations,
        "status": status,
        "candidate_key": candidate_key,
        "candidate_key_hex": hex(candidate_key) if candidate_key is not None else None,
        "validation": validation_status,
        "counterexample": counterexample,
    }

    # Save trace
    if run_dir:
        trace_file = run_dir / f"{benchmark_name}_g{g}_trace.json"
        trace_file.write_text(json.dumps({
            "config": {
                "benchmark": benchmark_name,
                "gates": g,
                "key_bits": 2 * g,
            },
            "dips": dip_trace,
            "result": result,
        }, indent=2) + "\n", encoding="utf-8")

    return result


# Paper reference values for comparison
PAPER_TABLE_V = {
    ("c432", 16): {"iterations": 8, "seconds": 0.023494},
    ("c432", 32): {"iterations": 5, "seconds": 0.19515},
    ("c880", 16): {"iterations": 2, "seconds": 0.022509},
    ("c880", 32): {"iterations": 1, "seconds": 0.011458},
    ("c1908", 16): {"iterations": 1, "seconds": 0.017569},
    ("c1908", 32): {"iterations": 1, "seconds": 0.016471},
}


def run_matrix(run_id, timeout_s=300):
    """Run the full 12-case SAT attack matrix."""
    settings = json.loads((ROOT / "config/project.json").read_text())
    out = ROOT / "results" / "sat" / run_id
    out.mkdir(parents=True, exist_ok=True)

    results = []
    for name in settings["benchmarks"]:
        original_path = ROOT / f"benchmarks/original/{name}.bench"
        for g in settings["replacements"]:
            folder = ROOT / f"generated/{name}/g{g:02}"
            locked_path = folder / f"{name}_g{g}_locked.bench"

            if not locked_path.is_file():
                results.append({
                    "benchmark": name, "gates": g,
                    "external_key_bits": 2 * g,
                    "status": "BLOCKED",
                    "reason": f"Missing locked BENCH: {locked_path}",
                    "wall_seconds": 0, "solver_seconds": 0, "dips": 0,
                })
                continue

            print(f"Running SAT attack: {name} G={g} ({2*g}-bit key)...", flush=True)
            case_dir = out / f"{name}_g{g}"
            case_dir.mkdir(exist_ok=True)

            result = sat_attack(
                name, g,
                str(original_path), str(locked_path),
                timeout_s=timeout_s,
                run_dir=case_dir,
            )

            # Add paper reference comparison if available
            paper_ref = PAPER_TABLE_V.get((name, 2 * g))
            if paper_ref:
                result["paper_iterations"] = paper_ref["iterations"]
                result["paper_seconds"] = paper_ref["seconds"]
            else:
                result["paper_iterations"] = "N/A"
                result["paper_seconds"] = "N/A"

            results.append(result)
            print(f"  → {result['status']}: {result['dips']} DIPs, "
                  f"{result['wall_seconds']:.3f}s", flush=True)

    # Write summary CSV
    csv_keys = ["benchmark", "gates", "external_key_bits", "status", "dips",
                "wall_seconds", "solver_seconds", "candidate_key_hex",
                "validation", "paper_iterations", "paper_seconds",
                "timeout_s", "solver", "original_sha256", "locked_sha256"]
    with (out / "summary.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=csv_keys, extrasaction="ignore")
        writer.writeheader()
        for r in results:
            writer.writerow(r)

    # Write full JSON results
    (out / "results.json").write_text(
        json.dumps(results, indent=2, default=str) + "\n", encoding="utf-8")

    print(f"\nResults saved to: {out}")
    return results


def main():
    p = argparse.ArgumentParser(description="GateLock conventional fixed-key SAT attack")
    p.add_argument("--run-id", required=True, help="Unique run identifier")
    p.add_argument("--timeout", type=int, default=300, help="Per-case timeout in seconds")
    p.add_argument("--benchmark", help="Run only this benchmark (c432/c880/c1908)")
    p.add_argument("--gates", type=int, help="Run only this gate count")
    args = p.parse_args()

    if not args.run_id.replace("-", "").replace("_", "").isalnum():
        p.error("Invalid run ID")

    if not PYSAT_AVAILABLE:
        print("ERROR: PySAT is not installed. Install with: pip install python-sat", file=sys.stderr)
        sys.exit(1)

    if args.benchmark or args.gates:
        # Single case
        settings = json.loads((ROOT / "config/project.json").read_text())
        benchmarks = [args.benchmark] if args.benchmark else list(settings["benchmarks"])
        replacements = [args.gates] if args.gates else settings["replacements"]

        out = ROOT / "results" / "sat" / args.run_id
        out.mkdir(parents=True, exist_ok=True)

        for name in benchmarks:
            for g in replacements:
                original_path = ROOT / f"benchmarks/original/{name}.bench"
                locked_path = ROOT / f"generated/{name}/g{g:02}/{name}_g{g}_locked.bench"
                case_dir = out / f"{name}_g{g}"
                case_dir.mkdir(exist_ok=True)

                print(f"Running SAT attack: {name} G={g}...", flush=True)
                result = sat_attack(name, g, str(original_path), str(locked_path),
                                    timeout_s=args.timeout, run_dir=case_dir)
                print(f"  → {result['status']}: {result['dips']} DIPs, "
                      f"{result['wall_seconds']:.3f}s", flush=True)
    else:
        run_matrix(args.run_id, timeout_s=args.timeout)


if __name__ == "__main__":
    main()
