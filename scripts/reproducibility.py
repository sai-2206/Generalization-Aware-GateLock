"""Validate parser failures, all matrix manifests and byte-for-byte deterministic output."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from bench import parse, sha
from generate import main as regenerate, ROOT

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--run-id", required=True)
    args = p.parse_args()
    if not args.run_id.replace("-", "").replace("_", "").isalnum():
        p.error("Invalid run ID")
    out = ROOT / "results/generation" / args.run_id
    out.mkdir(parents=True)
    with TemporaryDirectory(dir=out) as tmp:
        sample = Path(tmp) / "sample.bench"
        header = "INPUT(a)\nINPUT(b)\nOUTPUT(y)\n"
        bad = {"unknown_syntax":"y <- NAND(a,b)", "unknown_op":"y=FROB(a,b)",
               "not_arity":"y=NOT(a,b)", "logic_arity":"y=XOR(a)", "undefined":"y=AND(a,c)",
               "duplicate_driver":"y=AND(a,b)\ny=OR(a,b)", "cycle":"y=NOT(z)\nz=NOT(y)",
               "duplicate_input":"INPUT(a)\ny=BUF(b)", "duplicate_output":"OUTPUT(y)\ny=BUF(a)",
               "reserved_key":"INPUT(KeyInput9)\ny=BUF(a)", "trailing_syntax":"y=BUF(a) ..."}
        diagnostics = []
        for check, lines in bad.items():
            sample.write_text(header + lines, encoding="utf-8")
            try:
                parse(sample)
            except ValueError as e:
                diagnostics.append((check, str(e).split("sample.bench:")[-1]))
            else:
                raise AssertionError(f"Parser accepted {check}")
        sample.write_text(header + "y=AND(n,b)\nn=INV(a)\n", encoding="utf-8")
        assert [g.output for g in parse(sample).gates] == ["n", "y"]
    paths = sorted(p for dirname in ("generated", "manifests") for p in (ROOT / dirname).rglob("*") if p.is_file())
    before = {path.relative_to(ROOT).as_posix(): sha(path) for path in paths}
    import sys
    existing = json.loads((ROOT / "generated/c432/g08/ports.json").read_text())
    sys.argv = [sys.argv[0], "--seed", str(existing["seed"]), "--vectors", str(existing["vector_count"])]
    regenerate()
    current = sorted(p for dirname in ("generated", "manifests") for p in (ROOT / dirname).rglob("*") if p.is_file())
    assert before == {path.relative_to(ROOT).as_posix(): sha(path) for path in current}
    for name in ("c432", "c880", "c1908"):
        manifests = [json.loads((ROOT / f"generated/{name}/g{n:02}/selection.json").read_text())
                     for n in (8, 16, 32, 64)]
        assert len({row["output"] for row in manifests[-1]["selected"]}) == 64
        for m in manifests:
            g = m["gates"]
            assert m["selected"] == manifests[-1]["selected"][:g]
            assert (m["external_key_bits"], m["logical_memory_bits"]) == (2*g, 4*g)
    data = {"status":"PASS", "invalid_parser_cases":diagnostics, "deterministic_hashes":before,
            "nested_selection_benchmarks": ["c432", "c880", "c1908"]}
    (out / "checks.json").write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    print(f"PASS: 11 parser rejections, 1 topological sort and {len(before)} byte-identical files.")

if __name__ == "__main__":
    main()

