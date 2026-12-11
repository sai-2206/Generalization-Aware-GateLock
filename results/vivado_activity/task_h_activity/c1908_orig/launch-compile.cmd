@echo off
call "C:\Users\thali\Vivado\2023.2\settings64.bat"
if errorlevel 1 exit /b 125
call "C:\Users\thali\Vivado\2023.2\bin\xvlog.bat" "-sv" "C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/vivado_activity/task_h_activity/c1908_orig/timescale-0-c1908_orig.sv" "C:/HST/GateLock_Antigravity/GateLock_Base_Paper/vivado/activity/c1908_orig/power_tb.sv"
exit /b %errorlevel%
