@echo off
call "C:\Users\thali\Vivado\2023.2\settings64.bat"
if errorlevel 1 exit /b 125
call "C:\Users\thali\Vivado\2023.2\bin\xelab.bat" "-mt" "2" "-debug" "typical" "power_tb" "-s" "power_snapshot"
exit /b %errorlevel%
