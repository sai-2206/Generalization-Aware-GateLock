"""Inventory the supplied archive and stage only allowlisted source candidates."""
import argparse
import csv
import hashlib
from pathlib import Path, PurePosixPath
import stat
import zipfile
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]
PREFIX = "Gate_LOCK_HST/"
CLAUDE = "Gate_Lock_claude/"
VIVADO = "Gate_lock/Gate_lock.srcs/sources_1/"
GATES = ("and", "nand", "or", "nor", "xor", "xnor")
REUSE = {VIVADO + f"new/locked_{kind}.sv": f"rtl/gates/locked_{kind}.sv" for kind in GATES}
REUSE.update({CLAUDE + f"c17/{name}.sv": f"rtl/c17/{name}.sv"
              for name in ("c17_orig", "c17_locked", "c17_gatelock_top")})
REUSE.update({
    CLAUDE + "c17/key_mem.sv": "rtl/memory/key_mem.sv",
    CLAUDE + "locked/gl_key2.sv": "rtl/memory/gl_key2.sv",
    CLAUDE + "c432.bench": "benchmarks/original/c432.bench",
    CLAUDE + "c880.bench": "benchmarks/original/c880.bench",
    CLAUDE + "locked/c432_orig.sv": "reference/rtl/c432_orig.sv",
    CLAUDE + "locked/c880_orig.sv": "reference/rtl/c880_orig.sv",
})
MODIFIED = {
    CLAUDE + "c17/tb_c17_gatelock.sv": "verification/tb/tb_c17_gatelock.sv",
    CLAUDE + "gatelock_locker.py": "scripts/generate.py",
}

def digest(data):
    return hashlib.sha256(data).hexdigest()

def safe_member(info):
    p = PurePosixPath(info.filename)
    if (p.is_absolute() or ".." in p.parts or "\\" in info.filename
            or any(":" in part or part.rstrip(" .") != part for part in p.parts)
            or stat.S_ISLNK(info.external_attr >> 16)):
        raise ValueError(f"Unsafe archive entry: {info.filename}")
    return p

def purpose(path, is_dir):
    if is_dir:
        return "directory"
    if any(part in {".Xil", "xsim.dir"} or part.endswith((".runs", ".sim", ".cache", ".hw"))
           for part in path.parts):
        return "generated/cache"
    if path.suffix == ".bench":
        return "benchmark"
    if path.suffix in {".sv", ".v"}:
        return "testbench" if path.name.startswith("tb") or any("sim_1" == p for p in path.parts) else "source"
    if path.suffix in {".py", ".tcl", ".bat", ".sh", ".ps1"}:
        return "script"
    if path.suffix in {".log", ".rpt", ".csv", ".md", ".wdb", ".vcd", ".txt"}:
        return "report or documentation"
    return "project metadata or ancillary"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--import-sources", action="store_true")
    args = ap.parse_args()
    archive = ROOT.parent / "Gate_LOCK_HST (2).zip"
    rows = []
    counts = Counter()
    with zipfile.ZipFile(archive) as z:
        names = set()
        hashes = {}
        infos = z.infolist()
        for info in infos:
            p = safe_member(info)
            if str(p).casefold() in names or not info.filename.startswith(PREFIX):
                raise ValueError(f"Unexpected or duplicate member: {p}")
            names.add(str(p).casefold())
            sha = "" if info.is_dir() else digest(z.read(info))
            hashes[info.filename] = sha
        canonical = {hashes[PREFIX + member]: member for member in REUSE}
        for info in infos:
            p = PurePosixPath(info.filename)
            member = info.filename.removeprefix(PREFIX)
            sha = hashes[info.filename]
            category = purpose(p, info.is_dir())
            counts[category] += 1
            target = REUSE.get(member, MODIFIED.get(member, ""))
            if member in REUSE:
                disposition = "REUSE"
                reason = "Canonical byte-for-byte source"
                if args.import_sources:
                    data = z.read(info)
                    staged = ROOT / "staging" / member
                    staged.parent.mkdir(parents=True, exist_ok=True)
                    staged.write_bytes(data)
                    dest = ROOT / target
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    if dest.exists() and dest.read_bytes() != data:
                        raise ValueError(f"Refusing to overwrite a changed source: {dest}")
                    dest.write_bytes(data)
            elif member in MODIFIED:
                disposition = "MODIFY"
                reason = "Baseline role retained with a new implementation"
            else:
                disposition = "ARCHIVE ONLY"
                if sha in canonical:
                    reason = f"Byte-identical to {canonical[sha]}"
                    category += " (duplicate)"
                else:
                    reason = "Retained in supplied archive"
            verified = ("HASH_MATCH" if target and (ROOT / target).is_file()
                        and digest((ROOT / target).read_bytes()) == sha else
                        "REWRITTEN" if disposition == "MODIFY" and (ROOT / target).is_file() else "")
            rows.append((info.filename, sha, category, disposition, target, reason, verified))
    supplied = {
        "c1908 (1).bench": "benchmarks/original/c1908.bench",
        "c1908 (1).v": "reference/rtl/c1908.v",
    }
    for name, target in supplied.items():
        incoming = (ROOT.parent / name).read_bytes()
        dest = ROOT / target
        if args.import_sources:
            dest.parent.mkdir(parents=True, exist_ok=True)
            if dest.exists() and dest.read_bytes() != incoming:
                raise ValueError(f"Refusing to overwrite a changed source: {dest}")
            dest.write_bytes(incoming)
        rows.append((name, digest(incoming), purpose(Path(name), False), "REUSE", target,
                     "User-supplied original", "HASH_MATCH" if dest.exists() and
                     dest.read_bytes() == incoming else ""))
    docs = ROOT / "docs"
    docs.mkdir(exist_ok=True)
    with (docs / "reuse_manifest.csv").open("w", newline="", encoding="utf-8") as f:
        out = csv.writer(f)
        out.writerow(("source", "sha256", "purpose", "disposition", "destination", "rationale", "verification"))
        out.writerows(rows)
    spec = ROOT.parent / "GateLock_Implementation_Specification.md"
    (docs / spec.name).write_bytes(spec.read_bytes())
    with (ROOT / "reference" / "inputs.sha256").open("w", encoding="utf-8") as f:
        for path in [archive, spec, *sorted(ROOT.parent.glob("*.pdf")),
                     *(ROOT.parent / name for name in supplied)]:
            with path.open("rb") as src:
                print(f"{hashlib.file_digest(src, 'sha256').hexdigest()}  {path.name}", file=f)
    print(f"Archive members: {len(infos)}. Files: {len(infos) - counts['directory']}. {dict(counts)}")

if __name__ == "__main__":
    main()

