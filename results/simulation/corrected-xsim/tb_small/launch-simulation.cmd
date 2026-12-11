@echo off
call "C:\Users\thali\Vivado\2023.2\settings64.bat"
if errorlevel 1 exit /b 125
call "C:\Users\thali\Vivado\2023.2\bin\xsim.bat" "tb_small" "-tclbatch" "waves.tcl" "-wdb" "sample.wdb"
exit /b %errorlevel%
