@echo off
call "C:\VLSI_Tools\oss-cad-suite\environment.bat"
if errorlevel 1 exit /b 125
call "C:\VLSI_Tools\oss-cad-suite\bin\vvp.exe" "sim.vvp"
exit /b %errorlevel%
