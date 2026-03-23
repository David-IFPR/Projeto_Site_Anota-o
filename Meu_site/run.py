#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🚀 SCRIPT DE INICIALIZAÇÃO - SISTEMA DE ANOTAÇÕES v2.0
=====================================================
Inicia Backend Django + Frontend React em paralelo
- Auto-detecta IP local para acesso em rede
- Modo: LAN (Rede Local)
- Design: Glassmorphism Moderno
- Suporta: Windows, Linux, macOS

Uso: python run.py
Ctrl+C para parar todos os serviços
"""

import os
import sys
import subprocess
import time
import socket
import platform
from pathlib import Path

__version__ = "2.0"

def get_local_ip():
    """Detecta o IP local da máquina usando socket"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        # Conecta a um servidor externo (sem necessidade de resposta)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception as e:
        print(f"⚠️  Erro ao detectar IP: {e}")
        return "127.0.0.1"


def print_header(text, char="="):
    """Imprime um cabeçalho formatado"""
    width = 80
    print(f"\n{char * width}")
    print(f"  {text}")
    print(f"{char * width}\n")

def print_section(text, icon="→"):
    """Imprime uma seção formatada"""
    print(f"\n{'─' * 80}")
    print(f"  {icon} {text}")
    print(f"{'─' * 80}\n")

def print_info(text):
    """Imprime uma linha informativa"""
    print(f"  ℹ️  {text}")

def print_success(text):
    """Imprime uma linha de sucesso"""
    print(f"  ✅ {text}")

def print_error(text):
    """Imprime uma linha de erro"""
    print(f"  ❌ {text}")

def print_warning(text):
    """Imprime um aviso"""
    print(f"  ⚠️  {text}")

def get_os_name():
    """Obtém o nome do SO"""
    return platform.system()

def check_environment():
    """Verifica se o ambiente está pronto"""
    print_header("🔍 VERIFICANDO AMBIENTE", "=")
    
    print("Checando componentes necessários:\n")
    
    # Verificações críticas
    checks = {
        "📁 Backend": Path("./backend").exists(),
        "📁 Frontend": Path("./frontend").exists(),
        "🐍 Virtual Env": Path("./.venv").exists(),
    }
    
    all_ok = True
    for name, exists in checks.items():
        status = "✅" if exists else "❌"
        print(f"  {status} {name}")
        if not exists:
            all_ok = False
    
    # Verificação não-crítica
    if Path("./frontend/node_modules").exists():
        print("  ✅ 📦 Frontend Dependencies")
    else:
        print_warning("node_modules não encontrado - pode ser necessário npm install")
    
    print()
    
    if not all_ok:
        print_error("Ambiente incompleto!")
        print_info("Certifique-se que existem: backend/, frontend/ e .venv/")
        sys.exit(1)
    
    print_success("Ambiente verificado com sucesso!")
    print_info("Sistema pronto para iniciar!")

def get_python_executable():
    """Obtém o caminho correto do Python no venv"""
    if sys.platform == "win32":
        return ".venv\\Scripts\\python.exe"
    else:
        return ".venv/bin/python"

def get_npm_executable():
    """Obtém o caminho correto do npm"""
    if sys.platform == "win32":
        return "npm.cmd"
    else:
        return "npm"

def start_backend(python_exe):
    """Inicia o servidor Django backend"""
    print_section("⚙️  Iniciando Backend Django (Port 8000)", "📊")
    
    cmd = [
        python_exe,
        "manage.py",
        "runserver",
        "0.0.0.0:8000"
    ]
    
    try:
        # NÃO redireciona stdout/stderr - deixa aparecer naturalmente
        # No Windows, abre em nova janela com CREATE_NEW_CONSOLE
        creationflags = subprocess.CREATE_NEW_CONSOLE if sys.platform == "win32" else 0
        
        process = subprocess.Popen(
            cmd,
            cwd="backend",
            creationflags=creationflags
        )
        print_success("Backend iniciado!")
        print_info("API disponível em http://0.0.0.0:8000")
        print_info("Verifique o console/janela do backend para logs")
        return process
    except Exception as e:
        print_error(f"Erro ao iniciar backend: {e}")
        return None

def start_frontend(npm_exe):
    """Inicia o servidor React frontend"""
    print_section("🎨 Iniciando Frontend React (Port 5173)", "🖼️")
    
    cmd = [
        npm_exe,
        "run",
        "dev",
        "--",
        "--host",
        "0.0.0.0"
    ]
    
    try:
        # NÃO redireciona stdout/stderr - deixa aparecer naturalmente
        # No Windows, abre em nova janela com CREATE_NEW_CONSOLE
        creationflags = subprocess.CREATE_NEW_CONSOLE if sys.platform == "win32" else 0
        
        process = subprocess.Popen(
            cmd,
            cwd="frontend",
            creationflags=creationflags
        )
        print_success("Frontend iniciado!")
        print_info("Interface disponível em http://0.0.0.0:5173")
        print_info("Versão: Refatorada com Glassmorphism ✨")
        print_info("Verifique o console/janela do frontend para logs")
        return process
    except Exception as e:
        print_error(f"Erro ao iniciar frontend: {e}")
        return None

def display_urls(local_ip):
    """Exibe as URLs de acesso"""
    print_header("📱 URLS DE ACESSO", "#")
    
    os_name = get_os_name()
    
    print(f"  🖥️  Sistema: {os_name}")
    print(f"  🌐 IP Local: {local_ip}\n")
    
    print("  BACKEND (API REST):")
    print(f"    • Local: http://127.0.0.1:8000")
    print(f"    • Rede:  http://{local_ip}:8000\n")
    
    print("  FRONTEND (Interface Web):")
    print(f"    • Local: http://127.0.0.1:5173")
    print(f"    • Rede:  http://{local_ip}:5173\n")
    
    print("  📱 EM OUTRO DISPOSITIVO (Mesma WiFi):")
    print(f"    ➜ Abra no navegador: http://{local_ip}:5173\n")

def main():
    """Função principal - Orquestra a inicialização"""
    
    # Mover para diretório raiz do projeto
    script_dir = Path(__file__).parent.absolute()
    os.chdir(script_dir)
    
    # Banner principal
    print_header(f"🚀 SISTEMA DE ANOTAÇÕES v{__version__}", "=")
    print("  Modo: LAN (Rede Local)")
    print("  Backend: Django REST Framework")
    print("  Frontend: React + Vite (Refatorado)")
    print("  Design: Glassmorphism Moderno\n")
    
    # Verificar ambiente
    check_environment()
    
    # Detectar IP local
    local_ip = get_local_ip()
    print_info(f"IP Local: {local_ip}")
    
    time.sleep(1)
    
    # Exibir URLs
    display_urls(local_ip)
    
    # Obter executáveis corretos
    python_exe = get_python_executable()
    npm_exe = get_npm_executable()
    
    print_section("⚡ INICIANDO SERVIDORES", "🔥")
    print_info("Esperando recursos carregarem...")
    
    # Iniciar backend
    backend_process = start_backend(python_exe)
    
    # Aguardar backend iniciar
    time.sleep(3)
    
    # Iniciar frontend
    frontend_process = start_frontend(npm_exe)
    
    # Aguardar frontend iniciar
    time.sleep(3)
    
    # Verificação final
    if backend_process and frontend_process:
        print_header("✅ SISTEMA INICIADO COM SUCESSO!", "=")
        
        print("  📊 STATUS DOS SERVIÇOS:")
        print(f"     ✅ Backend Django rodando em http://{local_ip}:8000")
        print(f"     ✅ Frontend React rodando em http://{local_ip}:5173\n")
        
        print("  🌐 ACESSE A APLICAÇÃO:")
        print(f"     🖥️  Computador: http://localhost:5173")
        print(f"     📱 Rede Local: http://{local_ip}:5173\n")
        
        print("  ⚡ RECURSOS DISPONÍVEIS:")
        print("     ✨ Glassmorphism em todos os cards")
        print("     🎨 Tema claro/escuro")
        print("     📱 Responsivo (desktop/tablet/mobile)")
        print("     🔐 Autenticação JWT")
        print("     📝 CRUD completo de notas\n")
        
        print("  💡 DICAS:")
        print("     • Pressione Ctrl+C para parar todos os serviços")
        print("     • Verifique o console do navegador (F12) em caso de erro")
        print("     • URLs estão configuradas automaticamente\n")
        
        try:
            # Loop de manutenção
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print_header("🛑 ENCERRANDO SERVIÇOS", "=")
            
            # Parar processos
            if backend_process:
                print_info("Encerrando Backend...")
                backend_process.terminate()
                time.sleep(1)
                if backend_process.poll() is None:
                    backend_process.kill()
            
            if frontend_process:
                print_info("Encerrando Frontend...")
                frontend_process.terminate()
                time.sleep(1)
                if frontend_process.poll() is None:
                    frontend_process.kill()
            
            print_success("Todos os serviços foram encerrados")
            print_info("Até logo! 👋")
            print()
    else:
        print_error("Erro ao iniciar um ou ambos os serviços")
        print_info("Verifique as dependências e tente novamente")
        
        if backend_process:
            backend_process.terminate()
        if frontend_process:
            frontend_process.terminate()
        
        sys.exit(1)

if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print_error(f"Erro fatal: {e}")
        sys.exit(1)