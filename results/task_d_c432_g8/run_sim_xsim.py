import os
import subprocess
import time

base_dir = r"C:\HST\GateLock_Antigravity\GateLock_Base_Paper"
build_dir = os.path.join(base_dir, "results", "task_d_c432_g8", "build_xsim")
os.makedirs(build_dir, exist_ok=True)

prj_path = os.path.join(build_dir, "tb_c432_g8.prj")
sources = [
    "rtl/gates/locked_and.sv",
    "rtl/gates/locked_nand.sv",
    "rtl/gates/locked_or.sv",
    "rtl/gates/locked_nor.sv",
    "rtl/gates/locked_xor.sv",
    "rtl/gates/locked_xnor.sv",
    "rtl/memory/gl_key2.sv",
    "generated/c432/c432_orig.sv",
    "generated/c432/g08/c432_g8_open.sv",
    "generated/c432/g08/c432_g8_top.sv",
    "generated/c432/g08/c432_g8_activity_fixture.sv",
    "generated/c432/g08/tb_c432_g8.sv",
]

with open(prj_path, "w") as f:
    for s in sources:
        sp = os.path.join(base_dir, s).replace("\\", "/")
        f.write(f'sv xil_defaultlib "{sp}"\n')

vec_file = os.path.join(base_dir, "generated", "c432", "vectors.mem").replace("\\", "/")

bat_content = f"""@echo off
cd /d "{build_dir}"
call C:\\Users\\thali\\Vivado\\2023.2\\settings64.bat
echo === RUNNING XVLOG ===
call xvlog -sv -prj tb_c432_g8.prj -log xvlog.log
if %ERRORLEVEL% NEQ 0 (
    echo XVLOG_FAILED with %ERRORLEVEL%
    exit /b %ERRORLEVEL%
)
echo === RUNNING XELAB ===
call xelab -debug typical -relax -L xil_defaultlib xil_defaultlib.tb_c432_g8 -snapshot tb_c432_g8_snap -timescale 1ns/1ps -log xelab.log
if %ERRORLEVEL% NEQ 0 (
    echo XELAB_FAILED with %ERRORLEVEL%
    exit /b %ERRORLEVEL%
)
echo === RUNNING XSIM ===
call xsim tb_c432_g8_snap -wdb c432_g8.wdb -runall -testplusarg "vectors={vec_file}" -testplusarg "wave=c432_g8.vcd" -log xsim.log
if %ERRORLEVEL% NEQ 0 (
    echo XSIM_FAILED with %ERRORLEVEL%
    exit /b %ERRORLEVEL%
)
echo === XSIM COMPLETE ===
"""

bat_path = os.path.join(build_dir, "run_xsim.bat")
with open(bat_path, "w") as f:
    f.write(bat_content)

print("Launching Vivado XSim simulation...")
t0 = time.time()
res = subprocess.run(["cmd.exe", "/c", bat_path], cwd=build_dir, capture_output=True, text=True)
t1 = time.time()

print(f"Exit code: {res.returncode}, Duration: {t1-t0:.2f}s")
print("STDOUT:")
print(res.stdout)
if res.stderr:
    print("STDERR:")
    print(res.stderr)
