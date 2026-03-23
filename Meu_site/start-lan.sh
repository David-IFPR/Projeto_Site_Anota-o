#!/bin/bash
# Iniciar Sistema de Anotações em LAN
# Script para Linux/Mac

echo ""
echo "========================================"
echo "  SISTEMA DE ANOTACOES - INICIALIZAR"
echo "========================================"
echo ""

# Detectar IP local
if [[ "$OSTYPE" == "linux-gnu"* ]]; then
    IP=$(hostname -I | awk '{print $1}')
else
    # macOS
    IP=$(ifconfig | grep "inet " | grep -v 127.0.0.1 | awk '{print $2}' | head -1)
fi

echo "Seu IP Local: $IP"
echo ""
echo "URLS:"
echo "- Backend:  http://$IP:8000"
echo "- Frontend: http://$IP:5173"
echo ""
echo "========================================"
echo ""

# Ativar ambiente virtual
source .venv/bin/activate

# Iniciar backend em novo terminal
echo "Iniciando Backend Django..."
(cd backend && python manage.py runserver 0.0.0.0:8000) &
BACKEND_PID=$!

# Aguardar um pouco
sleep 2

# Iniciar frontend em novo terminal
echo "Iniciando Frontend React..."
(cd frontend && npm run dev -- --host 0.0.0.0) &
FRONTEND_PID=$!

echo ""
echo "========================================"
echo "Sistema iniciado com sucesso!"
echo ""
echo "Acesse via celular/outro PC:"
echo "http://$IP:5173"
echo ""
echo "PIDs dos processos:"
echo "- Backend:  $BACKEND_PID"
echo "- Frontend: $FRONTEND_PID"
echo ""
echo "Para parar: kill $BACKEND_PID $FRONTEND_PID"
echo "========================================"
echo ""

# Aguardar entrada
read -p "Pressione Enter para sair (isso encerrará ambos os servidores)..."

# Parar processos
kill $BACKEND_PID $FRONTEND_PID

echo "Servidores pausados."