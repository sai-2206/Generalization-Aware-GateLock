@echo off
call "C:\Users\thali\Vivado\2023.2\settings64.bat"
if errorlevel 1 exit /b 125
call "C:\Users\thali\Vivado\2023.2\bin\xsim.bat" "tb_c1908_g64" "-tclbatch" "waves.tcl" "-wdb" "sample.wdb" "-testplusarg" "vectors=C:/HST/GateLock_Antigravity/GateLock_Base_Paper/generated/c1908/vectors.mem"
exit /b %errorlevel%
