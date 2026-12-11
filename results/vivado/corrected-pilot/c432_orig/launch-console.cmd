@echo off
call "C:\Users\thali\Vivado\2023.2\settings64.bat"
if errorlevel 1 exit /b 125
call "C:\Users\thali\Vivado\2023.2\bin\vivado.bat" "-mode" "batch" "-source" "C:\Users\thali\OneDrive\Desktop\Hardware_Security_Trust\GateLock_Base_Paper\vivado\tcl\run_core.tcl" "-tclargs" "C:\Users\thali\OneDrive\Desktop\Hardware_Security_Trust\GateLock_Base_Paper\results\vivado\corrected-pilot\c432_orig\input.txt" "C:\Users\thali\OneDrive\Desktop\Hardware_Security_Trust\GateLock_Base_Paper\results\vivado\corrected-pilot\c432_orig"
exit /b %errorlevel%
