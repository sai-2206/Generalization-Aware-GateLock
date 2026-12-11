@echo off
call "C:\Users\thali\Vivado\2023.2\settings64.bat"
if errorlevel 1 exit /b 125
call "C:\Users\thali\Vivado\2023.2\bin\vivado.bat" "-mode" "batch" "-source" "part.tcl"
exit /b %errorlevel%
