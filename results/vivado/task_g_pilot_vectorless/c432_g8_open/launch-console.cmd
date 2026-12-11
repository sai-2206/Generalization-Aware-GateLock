@echo off
call "C:\Users\thali\Vivado\2023.2\settings64.bat"
if errorlevel 1 exit /b 125
call "C:\Users\thali\Vivado\2023.2\bin\vivado.bat" "-mode" "batch" "-source" "C:/HST/GateLock_Antigravity/GateLock_Base_Paper/vivado/tcl/run_core.tcl" "-tclargs" "C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/vivado/task_g_pilot_vectorless/c432_g8_open/input.txt" "C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/vivado/task_g_pilot_vectorless/c432_g8_open"
exit /b %errorlevel%
