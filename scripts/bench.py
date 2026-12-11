"""Strict parser for the combinational BENCH subset used by this project."""
from collections import defaultdict, deque
from dataclasses import dataclass
import hashlib
from pathlib import Path
import re

NAME = r"[A-Za-z0-9_][A-Za-z0-9_]*"
PORT = re.compile(rf"(INPUT|OUTPUT)\s*\(\s*({NAME})\s*\)", re.I)
GATE = re.compile(rf"({NAME})\s*=\s*([A-Za-z]+)\s*\(\s*(.*?)\s*\)")
LOGIC = ("AND", "NAND", "OR", "NOR", "XOR", "XNOR")
ALIASES = {"INV": "NOT", "BUFF": "BUF"}

@dataclass(frozen=True)
class Gate:
    line: int
    output: str
    op: str
    args: tuple[str, ...]

@dataclass(frozen=True)
class Circuit:
    inputs: tuple[str, ...]
    outputs: tuple[str, ...]
    source_gates: tuple[Gate, ...]
    gates: tuple[Gate, ...]

def sha(path: Path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def parse(path: Path, *, allow_key_ports=False):
    inputs, outputs, source = [], [], []
    drivers = {}
    def fail(line, why):
        raise ValueError(f"{path}:{line}: {why}")
    for line_no, raw in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
        line = raw.split("#", 1)[0].strip()
        if not line:
            continue
        match = PORT.fullmatch(line)
        if match:
            direction, name = match.groups()
            ports = inputs if direction.upper() == "INPUT" else outputs
            if name in ports:
                fail(line_no, f"duplicate port {name}")
            ports.append(name)
            if ports is outputs:
                continue
            if name in drivers:
                fail(line_no, f"duplicate driver {name}")
            drivers[name] = None
            if not allow_key_ports and re.fullmatch(r"keyinput[0-9]+", name, re.I):
                fail(line_no, f"reserved key name {name}")
            continue
        match = GATE.fullmatch(line)
        if not match:
            fail(line_no, f"unsupported syntax {line!r}")
        name, op, args_text = match.groups()
        op = ALIASES.get(op.upper(), op.upper())
        args = tuple(arg.strip() for arg in args_text.split(","))
        if (not all(re.fullmatch(NAME, arg) for arg in args)
                or not (op in LOGIC and len(args) >= 2 or op in {"NOT", "BUF"} and len(args) == 1)):
            fail(line_no, f"invalid operator or arity for {name}")
        if name in drivers:
            fail(line_no, f"duplicate driver {name}")
        if re.fullmatch(r"keyinput[0-9]+", name, re.I):
            fail(line_no, f"reserved key name {name}")
        gate = Gate(line_no, name, op, args)
        source.append(gate)
        drivers[name] = gate
    if not inputs or not outputs:
        fail(0, "expected input and output declarations")
    users = defaultdict(list)
    remaining = {}
    for gate in source:
        for name in set(gate.args):
            if name not in drivers:
                fail(gate.line, f"undefined net {name}")
            if drivers[name] is not None:
                users[name].append(gate)
        remaining[gate] = len({name for name in gate.args if drivers[name] is not None})
    for name in outputs:
        if name not in drivers:
            fail(0, f"undriven output {name}")
    queue = deque(gate for gate in source if remaining[gate] == 0)
    ordered = []
    while queue:
        gate = queue.popleft()
        ordered.append(gate)
        for user in users[gate.output]:
            remaining[user] -= 1
            if remaining[user] == 0:
                queue.append(user)
    if len(ordered) != len(source):
        fail(0, "combinational cycle")
    return Circuit(tuple(inputs), tuple(outputs), tuple(source), tuple(ordered))

def candidates(circuit):
    return [gate for gate in circuit.source_gates if gate.op in LOGIC and len(gate.args) == 2]

