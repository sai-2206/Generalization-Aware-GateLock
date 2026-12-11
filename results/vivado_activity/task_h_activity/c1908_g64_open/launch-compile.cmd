@echo off
call "C:\Users\thali\Vivado\2023.2\settings64.bat"
if errorlevel 1 exit /b 125
call "C:\Users\thali\Vivado\2023.2\bin\xvlog.bat" "-sv" "C:/HST/GateLock_Antigravity/GateLock_Base_Paper/rtl/gates/locked_and.sv" "C:/HST/GateLock_Antigravity/GateLock_Base_Paper/rtl/gates/locked_nand.sv" "C:/HST/GateLock_Antigravity/GateLock_Base_Paper/rtl/gates/locked_or.sv" "C:/HST/GateLock_Antigravity/GateLock_Base_Paper/rtl/gates/locked_nor.sv" "C:/HST/GateLock_Antigravity/GateLock_Base_Paper/rtl/gates/locked_xor.sv" "C:/HST/GateLock_Antigravity/GateLock_Base_Paper/rtl/gates/locked_xnor.sv" "C:/HST/GateLock_Antigravity/GateLock_Base_Paper/results/vivado_activity/task_h_activity/c1908_g64_open/timescale-6-c1908_g64_open.sv" "C:/HST/GateLock_Antigravity/GateLock_Base_Paper/vivado/activity/c1908_g64_open/power_tb.sv"
exit /b %errorlevel%
