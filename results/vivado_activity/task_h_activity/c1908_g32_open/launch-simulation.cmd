@echo off
call "C:\Users\thali\Vivado\2023.2\settings64.bat"
if errorlevel 1 exit /b 125
call "C:\Users\thali\Vivado\2023.2\bin\xsim.bat" "power_snapshot" "-tclbatch" "C:/HST/GateLock_Antigravity/GateLock_Base_Paper/vivado/tcl/xsim_activity.tcl" "-testplusarg" "vectors=C:/HST/GateLock_Antigravity/GateLock_Base_Paper/generated/c1908/vectors.mem" "-testplusarg" "keys=C:/HST/GateLock_Antigravity/GateLock_Base_Paper/vivado/activity/c1908_g32_open/keys.mem"
exit /b %errorlevel%
