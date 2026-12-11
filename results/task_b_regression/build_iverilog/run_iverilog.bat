
call "C:\VLSI_Tools\oss-cad-suite\environment.bat"
cd /d "C:\HST\GateLock_Antigravity\GateLock_Base_Paper\results\task_b_regression\build_iverilog"

echo === STEP 1: IVERILOG COMPILE ===
iverilog -g2012 -s tb_small -o tb_small.vvp -c files.f
set IVERILOG_ERR=%ERRORLEVEL%
echo IVERILOG_EXIT_CODE=%IVERILOG_ERR%

echo === STEP 2: VVP SIMULATE ===
vvp tb_small.vvp > vvp.log 2>&1
set VVP_ERR=%ERRORLEVEL%
echo VVP_EXIT_CODE=%VVP_ERR%
type vvp.log
