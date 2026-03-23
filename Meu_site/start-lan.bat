@echo off
REM Iniciar Sistema de Anotações em LAN
REM This script starts both Django backend and React frontend for LAN access

echo.
echo ========================================
echo   SISTEMA DE ANOTACOES - INICIALIZAR
echo ========================================
echo.

REM Detectar IP local
for /f "tokens=2 delims=:" %%A in ('ipconfig ^| find "IPv4"') do set IP=%%A
set IP=%IP: =%

echo Seu IP Local: %IP%
echo.
echo URLS:
echo - Backend:  http://%IP%:8000
echo - Frontend: http://%IP%:5173
echo.
echo ========================================
echo.

REM Ativar ambiente virtual
call .venv\Scripts\activate.bat

REM Iniciar backend em nova janela
echo Iniciando Backend Django...
start "Django Backend" cmd /k "cd backend && python manage.py runserver 0.0.0.0:8000"

REM Aguardar um pouco
timeout /t 2 /nobreak

REM Iniciar frontend em nova janela
echo Iniciando Frontend React...
start "React Frontend" cmd /k "cd frontend && npm run dev -- --host"

echo.
echo ========================================
echo Sistema iniciado com sucesso!
echo.
echo Acesse via celular/outro PC:
echo http://%IP%:5173
echo.
echo Pressione Ctrl+C em qualquer janela para parar
echo ========================================
echo.
pause