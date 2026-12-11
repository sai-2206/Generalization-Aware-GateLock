"""Launch AMD and OSS tools in separate initialized child processes."""
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import time

AMD = {"vivado", "xvlog", "xelab", "xsim"}
OSS = {"yosys", "iverilog", "vvp"}
_ROOT = Path(__file__).resolve().parents[1]

def _default_oss_root():
    cfg_path = _ROOT / "config/project.json"
    if cfg_path.is_file():
        try:
            cfg = json.loads(cfg_path.read_text(encoding="utf-8"))
            env_cfg = cfg.get("environment", {})
            if env_cfg.get("oss_cad_suite_root"):
                return env_cfg["oss_cad_suite_root"]
        except (OSError, json.JSONDecodeError):
            pass
    return r"S:\VLSI_Tools\oss-cad-suite"

def resolve(name):
    candidate = Path(name)
    stem = candidate.stem.casefold()
    if os.name != "nt" or stem not in AMD | OSS:
        exe = shutil.which(name)
        if not exe:
            raise FileNotFoundError(name)
        return Path(exe), None
    amd = stem in AMD
    root = Path(os.environ.get("GATELOCK_VIVADO_ROOT" if amd else "GATELOCK_OSS_ROOT",
              str(Path.home() / "Vivado/2023.2") if amd else _default_oss_root()))
    setup = root / ("settings64.bat" if amd else "environment.bat")
    exe = candidate.resolve() if candidate.is_absolute() else root / "bin" / (stem + (".bat" if amd else ".exe"))
    for path in (setup, exe):
        if not path.is_file():
            raise FileNotFoundError(str(path))
    if amd and (exe.suffix.casefold() != ".bat" or "unwrapped" in exe.parts):
        raise ValueError(f"Use a normal AMD batch launcher: {exe}")
    return exe, setup

def child_command(exe, setup, args, cwd, log):
    if setup is None:
        return [str(exe), *args], None
    if any(re.search(r'[\r\n"%!]', value) for value in [str(exe), str(setup), *args]):
        raise ValueError("Unsupported CMD quotation character in tool path or argument")
    env = dict(os.environ)
    env["PATH"] = os.pathsep.join(p for p in env.get("PATH", "").split(os.pathsep)
                                 if not re.search(r"vivado|oss-cad-suite", p, re.I))
    for key in tuple(env):
        if re.match(r"XILINX_(VIVADO|HLS|VITIS)|RDI_|YOSYSHQ_ROOT", key, re.I):
            env.pop(key)
    # Quotes also protect parentheses and ampersands in ordinary Windows paths.
    launch = cwd / f"launch-{log.stem}.cmd"
    command = " ".join(f'"{part}"' for part in (str(exe), *args))
    launch.write_text(f'@echo off\ncall "{setup}"\nif errorlevel 1 exit /b 125\n'
                      f'call {command}\nexit /b %errorlevel%\n', encoding="utf-8")
    return [os.environ.get("COMSPEC", "cmd.exe"), "/d", "/v:off", "/c", launch.name], env

def command(args, log, cwd, timeout):
    started = datetime.now(timezone.utc).isoformat()
    start = time.monotonic()
    cwd = Path(cwd).resolve()
    log = Path(log)
    args = list(map(str, args))
    code, exe, setup, failure = -1, None, None, None
    with log.open("w", encoding="utf-8") as out:
        print(repr(args), file=out, flush=True)
        try:
            exe, setup = resolve(args[0])
            cmd, env = child_command(exe, setup, args[1:], cwd, log)
            print(f"executable={exe} initialization={setup} cwd={cwd}", file=out, flush=True)
            options = {"creationflags": subprocess.CREATE_NEW_PROCESS_GROUP} if os.name == "nt" else {"start_new_session": True}
            with subprocess.Popen(cmd, cwd=cwd, env=env, stdin=subprocess.PIPE,
                                  stdout=out, stderr=subprocess.STDOUT, **options) as process:
                if process.stdin is not None:
                    process.stdin.close()
                try:
                    code = process.wait(timeout)
                except subprocess.TimeoutExpired:
                    if os.name == "nt":
                        subprocess.run(["taskkill.exe", "/PID", str(process.pid), "/T", "/F"],
                                       stdout=out, stderr=out, timeout=20, check=False)
                    else:
                        os.killpg(process.pid, signal.SIGKILL)
                    if process.poll() is None:
                        process.kill()
                    process.wait()
                    code, failure = None, "TIMEOUT"
                    print(f"TIMEOUT after {timeout} seconds", file=out)
            if code not in (0, None):
                failure = ("INITIALIZATION" if code == 125 else
                           "CRASH" if (code & 0xffffffff) >= 0xc0000000 else "TOOL_EXIT")
        except FileNotFoundError as error:
            failure = "MISSING_EXECUTABLE_OR_SETUP"
            print(error, file=out)
        except (OSError, ValueError, subprocess.SubprocessError) as error:
            failure = "LAUNCH_ERROR"
            print(error, file=out)
    elapsed = time.monotonic() - start
    info = {"argv": args, "executable": str(exe) if exe else None, "initialization": str(setup) if setup else None,
            "cwd": str(cwd), "started_utc": started, "seconds": round(elapsed, 3), "timeout_s": timeout,
            "exit_code": code, "failure": failure, "log_sha256": hashlib.sha256(log.read_bytes()).hexdigest()}
    log.with_suffix(log.suffix + ".json").write_text(json.dumps(info, indent=2) + "\n", encoding="utf-8")
    return code, elapsed

