@echo off
cd /d "%~dp0"
echo A abrir servidor local...
start "TheoryTestServer" cmd /k "cd /d %~dp0 && python -m http.server 8765"
timeout /t 2 /nobreak >nul
start http://localhost:8765/index.html
echo Feche a janela "TheoryTestServer" quando terminar.
