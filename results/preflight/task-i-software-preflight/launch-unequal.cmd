@echo off
call "S:\VLSI_Tools\oss-cad-suite\environment.bat"
if errorlevel 1 exit /b 125
call "S:\VLSI_Tools\oss-cad-suite\bin\yosys.exe" "-s" "unequal.ys"
exit /b %errorlevel%
