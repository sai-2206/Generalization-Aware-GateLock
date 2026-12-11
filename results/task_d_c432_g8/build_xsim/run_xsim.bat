@echo off
cd /d "C:\HST\GateLock_Antigravity\GateLock_Base_Paper\results\task_d_c432_g8\build_xsim"
call C:\Users\thali\Vivado\2023.2\settings64.bat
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
call xsim tb_c432_g8_snap -wdb c432_g8.wdb -runall -testplusarg "vectors=C:/HST/GateLock_Antigravity/GateLock_Base_Paper/generated/c432/vectors.mem" -testplusarg "wave=c432_g8.vcd" -log xsim.log
if %ERRORLEVEL% NEQ 0 (
    echo XSIM_FAILED with %ERRORLEVEL%
    exit /b %ERRORLEVEL%
)
echo === XSIM COMPLETE ===
