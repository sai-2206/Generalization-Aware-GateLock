@echo off
call "S:\VLSI_Tools\oss-cad-suite\environment.bat"
if errorlevel 1 exit /b 125
call "S:\VLSI_Tools\oss-cad-suite\bin\iverilog.exe" "-g2012" "-s" "tb_smoke" "-o" "smoke.vvp" "S:\HST\GateLock_Antigravity\GateLock_Base_Paper\verification\formal\smoke.sv" "S:\HST\GateLock_Antigravity\GateLock_Base_Paper\verification\tb\tb_smoke.sv"
exit /b %errorlevel%
