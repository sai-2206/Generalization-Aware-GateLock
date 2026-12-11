
call "C:\Users\thali\Vivado\2023.2\settings64.bat"
cd /d "C:\HST\GateLock_Antigravity\GateLock_Base_Paper\results\task_b_regression\build_xsim"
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
