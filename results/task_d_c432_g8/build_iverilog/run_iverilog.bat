@echo off
cd /d "C:\HST\GateLock_Antigravity\GateLock_Base_Paper\results\task_d_c432_g8\build_iverilog"
call C:\VLSI_Tools\oss-cad-suite\environment.bat
echo === RUNNING IVERILOG COMPILE ===
iverilog -g2012 -s tb_c432_g8 -o tb_c432_g8.vvp -c files.f > iverilog_compile.log 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo IVERILOG_COMPILE_FAILED with %ERRORLEVEL%
    exit /b %ERRORLEVEL%
)
echo === RUNNING VVP SIMULATION ===
vvp tb_c432_g8.vvp +vectors="C:/HST/GateLock_Antigravity/GateLock_Base_Paper/generated/c432/vectors.mem" +wave=c432_g8.vcd > vvp_sim.log 2>&1
if %ERRORLEVEL% NEQ 0 (
    echo VVP_SIM_FAILED with %ERRORLEVEL%
    exit /b %ERRORLEVEL%
)
echo === IVERILOG SIMULATION COMPLETE ===
