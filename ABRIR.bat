@echo off
setlocal
cd /d "%~dp0"
py -3.12 -c "import sys" >nul 2>&1
if not errorlevel 1 (
    py -3.12 Banco_Questoes_Railway\iniciar.py %*
    goto fim
)
py -3 -c "import sys" >nul 2>&1
if not errorlevel 1 (
    py -3 Banco_Questoes_Railway\iniciar.py %*
    goto fim
)
python -c "import sys" >nul 2>&1
if not errorlevel 1 (
    python Banco_Questoes_Railway\iniciar.py %*
    goto fim
)
echo Instale Python 3.12 de 64 bits: https://www.python.org/downloads/
pause
exit /b 1
:fim
set "resultado=%errorlevel%"
if not "%resultado%"=="0" pause
exit /b %resultado%
