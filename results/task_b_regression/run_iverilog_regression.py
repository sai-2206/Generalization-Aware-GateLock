import os
import subprocess
import sys

build_dir = r"C:\HST\GateLock_Antigravity\GateLock_Base_Paper\results\task_b_regression\build_iverilog"
os.makedirs(build_dir, exist_ok=True)

rtl_files = [
    r"C:\HST\GateLock_Antigravity\GateLock_Base_Paper\rtl\gates\locked_and.sv",
    r"C:\HST\GateLock_Antigravity\GateLock_Base_Paper\rtl\gates\locked_nand.sv",
    r"C:\HST\GateLock_Antigravity\GateLock_Base_Paper\rtl\gates\locked_nor.sv",
    r"C:\HST\GateLock_Antigravity\GateLock_Base_Paper\rtl\gates\locked_or.sv",
    r"C:\HST\GateLock_Antigravity\GateLock_Base_Paper\rtl\gates\locked_xnor.sv",
    r"C:\HST\GateLock_Antigravity\GateLock_Base_Paper\rtl\gates\locked_xor.sv",
    r"C:\HST\GateLock_Antigravity\GateLock_Base_Paper\rtl\idkll_example\idkll_key_memory.sv",
    r"C:\HST\GateLock_Antigravity\GateLock_Base_Paper\rtl\idkll_example\idkll_locked.sv",
    r"C:\HST\GateLock_Antigravity\GateLock_Base_Paper\rtl\idkll_example\idkll_original.sv",
    r"C:\HST\GateLock_Antigravity\GateLock_Base_Paper\rtl\idkll_example\idkll_top.sv",
    r"C:\HST\GateLock_Antigravity\GateLock_Base_Paper\rtl\memory\gl_key2.sv",
    r"C:\HST\GateLock_Antigravity\GateLock_Base_Paper\rtl\memory\key_mem.sv",
    r"C:\HST\GateLock_Antigravity\GateLock_Base_Paper\verification\tb\tb_small.sv"
]

# File list for iverilog
flist_path = os.path.join(build_dir, "files.f")
with open(flist_path, "w") as fp:
    fp.write("\n".join(rtl_files) + "\n")

cmd_batch = f"""
call "C:\\VLSI_Tools\\oss-cad-suite\\environment.bat"
cd /d "{build_dir}"

echo === STEP 1: IVERILOG COMPILE ===
iverilog -g2012 -s tb_small -o tb_small.vvp -c files.f
set IVERILOG_ERR=%ERRORLEVEL%
echo IVERILOG_EXIT_CODE=%IVERILOG_ERR%

echo === STEP 2: VVP SIMULATE ===
vvp tb_small.vvp > vvp.log 2>&1
set VVP_ERR=%ERRORLEVEL%
echo VVP_EXIT_CODE=%VVP_ERR%
type vvp.log
"""

bat_path = os.path.join(build_dir, "run_iverilog.bat")
with open(bat_path, "w") as fp:
    fp.write(cmd_batch)

proc = subprocess.run(
    ["cmd.exe", "/c", bat_path],
    cwd=build_dir,
    capture_output=True,
    text=True
)

full_log = os.path.join(build_dir, "iverilog_full_execution.log")
with open(full_log, "w") as fp:
    fp.write("STDOUT:\n" + proc.stdout + "\nSTDERR:\n" + proc.stderr + f"\nPROCESS_EXIT_CODE: {proc.returncode}\n")

print("Icarus Verilog Execution stdout:")
print(proc.stdout)
if proc.stderr:
    print("Icarus Verilog Execution stderr:")
    print(proc.stderr)
print(f"Overall exit code: {proc.returncode}")
