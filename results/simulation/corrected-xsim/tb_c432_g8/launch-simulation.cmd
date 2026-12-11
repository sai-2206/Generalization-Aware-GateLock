@echo off
call "C:\Users\thali\Vivado\2023.2\settings64.bat"
if errorlevel 1 exit /b 125
call "C:\Users\thali\Vivado\2023.2\bin\xsim.bat" "tb_c432_g8" "-tclbatch" "waves.tcl" "-wdb" "sample.wdb" "-testplusarg" "vectors=C:\Users\thali\OneDrive\Desktop\Hardware_Security_Trust\GateLock_Base_Paper\generated\c432\vectors.mem"
exit /b %errorlevel%
