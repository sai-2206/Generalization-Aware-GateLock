@echo off
call "C:\Users\thali\Vivado\2023.2\settings64.bat"
if errorlevel 1 exit /b 125
call "C:\Users\thali\Vivado\2023.2\bin\xvlog.bat" "-sv" "C:\Users\thali\OneDrive\Desktop\Hardware_Security_Trust\GateLock_Base_Paper\rtl\gates\locked_nand.sv" "C:\Users\thali\OneDrive\Desktop\Hardware_Security_Trust\GateLock_Base_Paper\rtl\memory\key_mem.sv" "C:\Users\thali\OneDrive\Desktop\Hardware_Security_Trust\GateLock_Base_Paper\rtl\c17\c17_gatelock_top.sv" "C:\Users\thali\OneDrive\Desktop\Hardware_Security_Trust\GateLock_Base_Paper\rtl\c17\c17_locked.sv" "C:\Users\thali\OneDrive\Desktop\Hardware_Security_Trust\GateLock_Base_Paper\rtl\c17\c17_orig.sv" "C:\Users\thali\OneDrive\Desktop\Hardware_Security_Trust\GateLock_Base_Paper\verification\tb\tb_c17_gatelock.sv"
exit /b %errorlevel%
