@echo off
call "C:\VLSI_Tools\oss-cad-suite\environment.bat"
if errorlevel 1 exit /b 125
call "C:\VLSI_Tools\oss-cad-suite\bin\iverilog.exe" "-g2012" "-s" "tb_c432_g16" "-o" "sim.vvp" "packed.sv"
exit /b %errorlevel%
