@echo off
call "C:\Users\thali\Vivado\2023.2\settings64.bat"
if errorlevel 1 exit /b 125
call "C:\Users\thali\Vivado\2023.2\bin\xelab.bat" "-mt" "2" "-debug" "typical" "tb_c1908_g64" "-s" "tb_c1908_g64"
exit /b %errorlevel%
