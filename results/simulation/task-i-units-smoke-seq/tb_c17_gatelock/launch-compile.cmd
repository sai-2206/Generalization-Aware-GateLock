@echo off
call "S:\VLSI_Tools\oss-cad-suite\environment.bat"
if errorlevel 1 exit /b 125
call "S:\VLSI_Tools\oss-cad-suite\bin\iverilog.exe" "-g2012" "-s" "tb_c17_gatelock" "-o" "sim.vvp" "S:/HST/GateLock_Antigravity/GateLock_Base_Paper/rtl/gates/locked_nand.sv" "S:/HST/GateLock_Antigravity/GateLock_Base_Paper/rtl/memory/key_mem.sv" "S:/HST/GateLock_Antigravity/GateLock_Base_Paper/rtl/c17/c17_gatelock_top.sv" "S:/HST/GateLock_Antigravity/GateLock_Base_Paper/rtl/c17/c17_locked.sv" "S:/HST/GateLock_Antigravity/GateLock_Base_Paper/rtl/c17/c17_orig.sv" "S:/HST/GateLock_Antigravity/GateLock_Base_Paper/verification/tb/tb_c17_gatelock.sv"
exit /b %errorlevel%
