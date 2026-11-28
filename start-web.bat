@echo off
rem Chay web GomOrder + tu dong mo trinh duyet — go "start-web" hoac double-click file nay.
cd /d "%~dp0"
echo [GomOrder] Dang khoi dong server tren http://localhost:8000 ...
start "" http://localhost:8000/pro
python web.py
pause
