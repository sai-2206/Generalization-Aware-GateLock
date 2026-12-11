@echo off
call "C:\VLSI_Tools\oss-cad-suite\environment.bat"
if errorlevel 1 exit /b 125
call "C:\VLSI_Tools\oss-cad-suite\bin\vvp.exe" "sim.vvp" "+vectors=C:/HST/GateLock_Antigravity/GateLock_Base_Paper/generated/c1908/vectors.mem" "+wave=sample.vcd"
exit /b %errorlevel%
