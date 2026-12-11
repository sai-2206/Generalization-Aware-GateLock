"""Build the deterministic baseline design, simulation fixtures and manifests."""
import argparse
from collections import Counter
import json
from pathlib import Path
import random
import sys

from bench import LOGIC, candidates, parse, sha

ROOT = Path(__file__).resolve().parents[1]
GATE_SOURCES = [f"rtl/gates/locked_{kind.lower()}.sv" for kind in LOGIC]
MEMORY = "rtl/memory/gl_key2.sv"
XDC = "vivado/constraints/core.xdc"
# Sum-of-products transcribed from the Fig. 3 circuits. Formal checks independently
# compare the primitive BENCH expansion with the canonical named-port RTL.
TERMS = dict(zip(LOGIC, (
    ("k2 !a", "k2 b", "!k1 a !b"), ("!k1 !a", "!k1 b", "k2 a !b"),
    ("k2 !b", "k2 a", "!k1 !a b"), ("!k1 a", "!k1 !b", "k2 !a b"),
    ("!k1 b", "k2 !b", "k1 !a !b"), ("!k1 !b", "k2 b", "!k2 a !b"),
)))

def write(path, string):
    p = ROOT / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(string, encoding="utf-8", newline="\n")

def dump(path, data):
    write(path, json.dumps(data, indent=2) + "\n")

def header(name, npi, npo, key_port=""):
    return f"module {name}(input wire [{npi-1}:0] data_i{key_port}, output wire [{npo-1}:0] data_o);"

def original_expression(gate, nets):
    args = [nets[a] for a in gate.args]
    if gate.op in {"NOT", "BUF"}:
        return ("~" if gate.op == "NOT" else "") + args[0]
    op, inv = {"AND": ("&", ""), "NAND": ("&", "~"), "OR": ("|", ""),
               "NOR": ("|", "~"), "XOR": ("^", ""), "XNOR": ("^", "~")}[gate.op]
    return inv + "(" + f" {op} ".join(args) + ")"

def rtl(circuit, top, selected=(), mode="original"):
    npi, npo = len(circuit.inputs), len(circuit.outputs)
    g = len(selected)
    selected_indices = {gate.output: i for i, gate in enumerate(selected)}
    nets = {name: f"data_i[{i}]" for i, name in enumerate(circuit.inputs)}
    nets.update({gate.output: f"n_{gate.output}" for gate in circuit.gates})
    extra = {"original": "", "open": f", input wire [{2*g-1}:0] key_i",
             "active": f", input wire [{4*g-1}:0] init_i"}[mode]
    body = [header(top, npi, npo, extra)]
    if mode == "active":
        body.append(f"  wire [{2*g-1}:0] key_i;")
    for gate in circuit.gates:
        y = nets[gate.output]
        body.append(f"  wire {y};")
        i = selected_indices.get(gate.output)
        if i is None:
            body.append(f"  assign {y} = {original_expression(gate, nets)};")
            continue
        a, b = (nets[arg] for arg in gate.args)
        if mode == "active":
            # Use the same LUT equation as gl_key2 with runtime INIT for the fault bench.
            # The production wrapper supplies a constant; the actual T3 settings are proven against production RTL.
            body.append(f"  assign {{key_i[{2*i}],key_i[{2*i+1}]}} = {a} ? init_i[{4*i+2} +: 2] : init_i[{4*i} +: 2];")
        yport = LOGIC.index(gate.op) + 1
        body.append(f"  locked_{gate.op.lower()} lock_{i} (.A({a}), .B({b}), "
                    f".K1(key_i[{2*i}]), .K2(key_i[{2*i+1}]), .Y{yport}({y}));")
    body += [f"  assign data_o[{i}] = {nets[name]};" for i, name in enumerate(circuit.outputs)]
    return "\n".join(body + ["endmodule", ""])

def active_rtl(circuit, top, selected):
    npi, npo, g = len(circuit.inputs), len(circuit.outputs), len(selected)
    indices = {gate.output: i for i, gate in enumerate(selected)}
    nets = {name: f"data_i[{i}]" for i, name in enumerate(circuit.inputs)}
    nets.update({gate.output: f"n_{gate.output}" for gate in circuit.gates})
    body = [f"module {top} #(parameter [{4*g-1}:0] INITS = {{{g}{{4'b1100}}}}) (",
            f"    input wire [{npi-1}:0] data_i, output wire [{npo-1}:0] data_o);",
            f"  wire [{2*g-1}:0] key;"]
    for gate in circuit.gates:
        y = nets[gate.output]
        body.append(f"  wire {y};")
        if gate.output not in indices:
            body.append(f"  assign {y} = {original_expression(gate, nets)};")
            continue
        i = indices[gate.output]
        a, b = (nets[arg] for arg in gate.args)
        body.append(f"  gl_key2 #(.INIT(INITS[{4*i} +: 4])) mem_{i} (.a({a}), .k1(key[{2*i}]), .k2(key[{2*i+1}]));")
        body.append(f"  locked_{gate.op.lower()} lock_{i} (.A({a}), .B({b}), .K1(key[{2*i}]), "
                    f".K2(key[{2*i+1}]), .Y{LOGIC.index(gate.op)+1}({y}));")
    body += [f"  assign data_o[{i}] = {nets[name]};" for i, name in enumerate(circuit.outputs)]
    return "\n".join(body + ["endmodule", ""])

def locked_bench(circuit, selected):
    occupied = set(circuit.inputs) | {gate.output for gate in circuit.gates}
    serial = 0
    def fresh():
        nonlocal serial
        while True:
            name = f"gl_internal_{serial}"
            serial += 1
            if name not in occupied:
                occupied.add(name)
                return name
    indices = {gate.output: i for i, gate in enumerate(selected)}
    rows = [f"INPUT({name})" for name in circuit.inputs]
    rows += [f"INPUT(keyinput{i})" for i in range(2*len(selected))]
    rows += [f"OUTPUT({name})" for name in circuit.outputs]
    for gate in circuit.gates:
        if gate.output not in indices:
            rows.append(f"{gate.output} = {gate.op}({', '.join(gate.args)})")
            continue
        i = indices[gate.output]
        terms = []
        ls = dict(zip(("a", "b", "k1", "k2"), (*gate.args, f"keyinput{2*i}", f"keyinput{2*i+1}")))
        for term in TERMS[gate.op]:
            operands = []
            for token in term.split():
                if token.startswith("!"):
                    inv = fresh()
                    rows.append(f"{inv} = NOT({ls[token[1:]]})")
                    operands.append(inv)
                else:
                    operands.append(ls[token])
            product = fresh()
            rows.append(f"{product} = AND({', '.join(operands)})")
            terms.append(product)
        rows.append(f"{gate.output} = OR({', '.join(terms)})")
    return "\n".join(rows) + "\n"

def one_config(name, mode, top, sources, tb, simulation_sources, part, period, target):
    return {"benchmark": name, "mode": mode, "top": top, "sources": sources,
            "simulation_top": tb, "simulation_sources": simulation_sources,
            "constraints": [XDC], "part": part, "period_ns": period, "gates": target}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int)
    ap.add_argument("--vectors", type=int)
    args = ap.parse_args()
    settings = json.loads((ROOT / "config/project.json").read_text(encoding="utf-8"))
    seed = settings["seed"] if args.seed is None else args.seed
    count = settings["vectors"] if args.vectors is None else args.vectors
    if count < 20000:
        ap.error("--vectors must be at least 20000")
    configs = []
    info = {}
    for name, dimensions in settings["benchmarks"].items():
        path = ROOT / f"benchmarks/original/{name}.bench"
        circuit = parse(path)
        npi, npo = len(circuit.inputs), len(circuit.outputs)
        pool = candidates(circuit)
        if [npi, npo] != dimensions or len(pool) < max(settings["replacements"]):
            raise ValueError(f"{name}: invalid benchmark dimensions or candidate pool")
        info[name] = {"inputs": npi, "outputs": npo, "assignments": len(circuit.gates),
                      "eligible": len(pool), "eligible_by_type": dict(sorted(Counter(g.op for g in pool).items())),
                      "bench_sha256": sha(path)}
        random.Random(f"gatelock:select:{name}:{seed}").shuffle(pool)
        rng = random.Random(f"gatelock:vectors:{name}:{seed}")
        vect = [0, (1 << npi)-1] + [rng.getrandbits(npi) for _ in range(count-2)]
        vector_path = f"generated/{name}/vectors.mem"
        write(vector_path, "".join(f"{v:0{npi}b}\n" for v in vect))
        orig = f"generated/{name}/{name}_orig.sv"
        write(orig, rtl(circuit, f"{name}_orig"))
        for g in settings["replacements"]:
            selected = pool[:g]
            folder = f"generated/{name}/g{g:02}"
            top = f"{name}_g{g}"
            opened, activated = f"{folder}/{top}_open.sv", f"{folder}/{top}_top.sv"
            fixture = f"{folder}/{top}_activity_fixture.sv"
            bench = f"{folder}/{top}_locked.bench"
            simtop = f"tb_{top}"
            tb = f"{folder}/{simtop}.sv"
            simulation = [*GATE_SOURCES, MEMORY, orig, opened, activated, fixture, tb]
            write(opened, rtl(circuit, f"{top}_open", selected, "open"))
            write(activated, active_rtl(circuit, f"{top}_top", selected))
            write(fixture, rtl(circuit, f"{top}_activity_fixture", selected, "active"))
            write(bench, locked_bench(circuit, selected))
            write(tb, simulation_tb(name, g, npi, npo, count, vector_path, seed))
            dump(f"{folder}/selection.json", {
                "benchmark": name, "seed": seed, "python": sys.version.split()[0],
                "rng_seed": f"gatelock:select:{name}:{seed}", "source_sha256": sha(path),
                "gates": g, "external_key_bits": 2*g, "logical_memory_bits": 4*g,
                "selected": [{"index": i, "source_line": gate.line,
                              "source_gate_index": circuit.source_gates.index(gate),
                              "output": gate.output, "op": gate.op, "a": gate.args[0], "b": gate.args[1],
                              "k1": 2*i, "k2": 2*i+1} for i, gate in enumerate(selected)],
            })
            dump(f"{folder}/ports.json", {"data_i_lsb_first": circuit.inputs, "data_o_lsb_first": circuit.outputs,
                 "key_i_lsb_first": [f"keyinput{i}" for i in range(2*g)],
                 "vectors": vector_path, "vector_count": count, "seed": seed,
                 "vector_sha256": sha(ROOT / vector_path),
                 "compile_sha256": {s: sha(ROOT / s) for s in simulation}})
            write(f"{folder}/source_list.txt", "\n".join(simulation) + "\n")
            common = (settings["part"], settings["period_ns"])
            if g == settings["replacements"][0]:
                configs.append(one_config(name, "original", f"{name}_orig", [orig], simtop, simulation,
                                          *common, 0))
            configs.append(one_config(name, "open", f"{top}_open", [*GATE_SOURCES, opened], simtop,
                                      simulation, *common, g))
            configs.append(one_config(name, "activated", f"{top}_top", [*GATE_SOURCES, MEMORY, activated], simtop,
                                      simulation, *common, g))
    dump("manifests/benchmarks.json", info)
    dump("manifests/vivado.json", configs)
    print(json.dumps(info, indent=2))

def simulation_tb(name, g, npi, npo, count, vector_path, seed):
    top = f"{name}_g{g}"
    width = 2*g
    rng = random.Random(f"gatelock:fixed-pattern:{name}:{seed}:{g}")
    alternating = sum(1 << i for i in range(0, width, 2))
    template = (ROOT / "verification/tb/benchmark.sv.in").read_text(encoding="utf-8")
    substitutions = {"TOP": top, "NAME": name, "G": g, "PI": npi, "PO": npo,
                     "N": count, "PATH": vector_path, "ALT": f"{width}'h{alternating:x}",
                     "RANDOM": f"{width}'h{rng.getrandbits(width):x}"}
    for key, value in substitutions.items():
        template = template.replace(f"@{key}@", str(value))
    return template

if __name__ == "__main__":
    main()

