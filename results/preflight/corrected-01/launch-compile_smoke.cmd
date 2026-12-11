@echo off
call "C:\VLSI_Tools\oss-cad-suite\environment.bat"
if errorlevel 1 exit /b 125
call "C:\VLSI_Tools\oss-cad-suite\bin\iverilog.exe" "-g2012" "-s" "tb_smoke" "-o" "smoke.vvp" "C:\Users\thali\OneDrive\Desktop\Hardware_Security_Trust\GateLock_Base_Paper\verification\formal\smoke.sv" "C:\Users\thali\OneDrive\Desktop\Hardware_Security_Trust\GateLock_Base_Paper\verification\tb\tb_smoke.sv"
exit /b %errorlevel%
