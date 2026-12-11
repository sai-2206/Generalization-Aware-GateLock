import os
import subprocess
import sys

build_dir = r"C:\HST\GateLock_Antigravity\GateLock_Base_Paper\results\task_b_regression\build_xsim"
os.makedirs(build_dir, exist_ok=True)

# Generate prj file
prj_path = os.path.join(build_dir, "tb_small.prj")
prj_lines = [
    'sv xil_defaultlib "C:/HST/GateLock_Antigravity/GateLock_Base_Paper/rtl/gates/locked_and.sv"',
    'sv xil_defaultlib "C:/HST/GateLock_Antigravity/GateLock_Base_Paper/rtl/gates/locked_nand.sv"',
    'sv xil_defaultlib "C:/HST/GateLock_Antigravity/GateLock_Base_Paper/rtl/gates/locked_nor.sv"',
    'sv xil_defaultlib "C:/HST/GateLock_Antigravity/GateLock_Base_Paper/rtl/gates/locked_or.sv"',
    'sv xil_defaultlib "C:/HST/GateLock_Antigravity/GateLock_Base_Paper/rtl/gates/locked_xnor.sv"',
    'sv xil_defaultlib "C:/HST/GateLock_Antigravity/GateLock_Base_Paper/rtl/gates/locked_xor.sv"',
    'sv xil_defaultlib "C:/HST/GateLock_Antigravity/GateLock_Base_Paper/rtl/idkll_example/idkll_key_memory.sv"',
    'sv xil_defaultlib "C:/HST/GateLock_Antigravity/GateLock_Base_Paper/rtl/idkll_example/idkll_locked.sv"',
    'sv xil_defaultlib "C:/HST/GateLock_Antigravity/GateLock_Base_Paper/rtl/idkll_example/idkll_original.sv"',
    'sv xil_defaultlib "C:/HST/GateLock_Antigravity/GateLock_Base_Paper/rtl/idkll_example/idkll_top.sv"',
    'sv xil_defaultlib "C:/HST/GateLock_Antigravity/GateLock_Base_Paper/rtl/memory/gl_key2.sv"',
    'sv xil_defaultlib "C:/HST/GateLock_Antigravity/GateLock_Base_Paper/rtl/memory/key_mem.sv"',
    'sv xil_defaultlib "C:/HST/GateLock_Antigravity/GateLock_Base_Paper/verification/tb/tb_small.sv"'
]
with open(prj_path, "w") as fp:
    fp.write("\n".join(prj_lines) + "\n")

# Run via cmd with Vivado settings
cmd_batch = f"""
call "C:\\Users\\thali\\Vivado\\2023.2\\settings64.bat"
cd /d "{build_dir}"
echo === STEP 1: XVLOG ===
call xvlog -sv -prj tb_small.prj -log xvlog.log
set XVLOG_ERR=%ERRORLEVEL%
echo XVLOG_EXIT_CODE=%XVLOG_ERR%

echo === STEP 2: XELAB ===
call xelab -debug typical -relax -L xil_defaultlib xil_defaultlib.tb_small -snapshot tb_small_snap -timescale 1ns/1ps -log xelab.log
set XELAB_ERR=%ERRORLEVEL%
echo XELAB_EXIT_CODE=%XELAB_ERR%

echo === STEP 3: XSIM ===
call xsim tb_small_snap -runall -log xsim.log
set XSIM_ERR=%ERRORLEVEL%
echo XSIM_EXIT_CODE=%XSIM_ERR%
"""

bat_path = os.path.join(build_dir, "run_xsim.bat")
with open(bat_path, "w") as fp:
    fp.write(cmd_batch)

proc = subprocess.run(
    ["cmd.exe", "/c", bat_path],
    cwd=build_dir,
    capture_output=True,
    text=True
)

full_log = os.path.join(build_dir, "xsim_full_execution.log")
with open(full_log, "w") as fp:
    fp.write("STDOUT:\n" + proc.stdout + "\nSTDERR:\n" + proc.stderr + f"\nPROCESS_EXIT_CODE: {proc.returncode}\n")

print("XSim Execution stdout:")
print(proc.stdout)
if proc.stderr:
    print("XSim Execution stderr:")
    print(proc.stderr)
print(f"Overall exit code: {proc.returncode}")
