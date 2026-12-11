@echo off
call "S:\VLSI_Tools\oss-cad-suite\environment.bat"
if errorlevel 1 exit /b 125
call "S:\VLSI_Tools\oss-cad-suite\bin\iverilog.exe" "-g2012" "-o" "sim.vvp" "c1908_orig_lifted.sv" "c1908_g64_lifted.sv" "tb_packed.sv"
exit /b %errorlevel%
