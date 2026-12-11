@echo off
call "C:\Users\thali\Vivado\2023.2\settings64.bat"
if errorlevel 1 exit /b 125
call "C:\Users\thali\Vivado\2023.2\bin\xvlog.bat" "-sv" "C:\Users\thali\OneDrive\Desktop\Hardware_Security_Trust\GateLock_Base_Paper\results\preflight\corrected-native\timescale-0-smoke.sv" "C:\Users\thali\OneDrive\Desktop\Hardware_Security_Trust\GateLock_Base_Paper\verification\tb\tb_smoke.sv"
exit /b %errorlevel%
