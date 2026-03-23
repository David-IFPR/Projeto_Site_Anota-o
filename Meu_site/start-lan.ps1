# Iniciar Sistema de Anotações em LAN
# Script PowerShell para Windows

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "  SISTEMA DE ANOTACOES - INICIALIZAR" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

# Detectar IP local
$IP = (Get-NetIPAddress -AddressFamily IPv4 | Where-Object {$_.InterfaceAlias -notmatch "Loopback"} | Select-Object -First 1).IPAddress

Write-Host "Seu IP Local: $IP" -ForegroundColor Yellow
Write-Host "`nURLS:" -ForegroundColor Green
Write-Host "- Backend:  http://$($IP):8000" -ForegroundColor Green
Write-Host "- Frontend: http://$($IP):5173" -ForegroundColor Green
Write-Host "`n========================================`n" -ForegroundColor Cyan

# Ativar ambiente virtual
& ".\.venv\Scripts\Activate.ps1"

# Iniciar backend em nova janela
Write-Host "Iniciando Backend Django..." -ForegroundColor Yellow
$backendProcess = Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd backend; & `$pwd\.\.venv\Scripts\python.exe manage.py runserver 0.0.0.0:8000" -PassThru

# Aguardar um pouco
Start-Sleep -Seconds 2

# Iniciar frontend em nova janela
Write-Host "Iniciando Frontend React..." -ForegroundColor Yellow
$frontendProcess = Start-Process powershell -ArgumentList "-NoExit", "-Command", "cd frontend; npm run dev -- --host 0.0.0.0" -PassThru

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "Sistema iniciado com sucesso!" -ForegroundColor Green
Write-Host "`nAcesse via celular/outro PC:" -ForegroundColor Yellow
Write-Host "http://$($IP):5173" -ForegroundColor Cyan
Write-Host "`nPortas abertas:" -ForegroundColor Yellow
Write-Host "- 8000 (Django)" -ForegroundColor Green
Write-Host "- 5173 (Vite React)" -ForegroundColor Green
Write-Host "`n========================================`n" -ForegroundColor Cyan

# Aguardar saída
Read-Host "Pressione Enter para sair"

# Parar processos
Stop-Process -Id $backendProcess.Id -Force -ErrorAction SilentlyContinue
Stop-Process -Id $frontendProcess.Id -Force -ErrorAction SilentlyContinue