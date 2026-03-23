@echo off
REM Script para iniciar a aplicação com run.py
REM Duplo clique para executar

setlocal enabledelayedexpansion

echo.
echo ========================================
echo   SISTEMA DE ANOTACOES
echo   Iniciando via run.py
echo ========================================
echo.

cd /d "%~dp0"

REM Verificar se Python está instalado
python --version > nul 2>&1
if errorlevel 1 (
    echo.
    echo ERROR: Python nao encontrado!
    echo.
    echo Instale Python em: https://www.python.org/
    echo.
    pause
    exit /b 1
)

echo Iniciando aplicacao...
echo.

REM Executar run.py
python run.py

if errorlevel 1 (
    echo.
    echo ERROR ao executar run.py
    pause
    exit /b 1
)

pause