#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
🚀 SISTEMA DE ANOTAÇÕES - STARTUP COMPLETO v2.1
================================================
Script melhorado para inicializar backend Django + Frontend React
- Auto-detecta IP local
- Gerencia dependências
- Limpa cache
- Aplica migrações automáticas
- Modo: LAN (Rede Local)

Uso: python run_complete.py
Ctrl+C para parar todos os serviços

Novo em v2.1:
✨ Aplicação automática de migrações
✨ Limpeza de cache antes de rodar
✨ Melhor gerenciamento de processos
✨ Suporte a variáveis de ambiente
"""

import os
import sys
import subprocess
import time
import socket
import platform
import shutil
from pathlib import Path
from datetime import datetime

__version__ = "2.1"

# ==================== CONFIGURAÇÃO ====================

PROJECT_ROOT = Path(__file__).parent.absolute()
BACKEND_DIR = PROJECT_ROOT / "backend"
FRONTEND_DIR = PROJECT_ROOT / "frontend"
VENV_PATH = PROJECT_ROOT / ".venv"

# Portas
BACKEND_PORT = 8000
FRONTEND_PORT = 5173
BACKEND_HOST = "0.0.0.0"
FRONTEND_HOST = "0.0.0.0"

# Cores para terminal
class Colors:
    HEADER = '\033[95m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'

# ==================== UTILIDADES ====================

def get_local_ip():
    """Detecta o IP local da máquina"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception as e:
        print(f"⚠️  Erro ao detectar IP: {e}")
        return "127.0.0.1"

def print_header(text, char="=", color=Colors.BOLD):
    """Imprime cabeçalho formatado"""
    width = 80
    print(f"{color}")
    print(f"{char * width}")
    print(f"  {text}")
    print(f"{char * width}")
    print(f"{Colors.ENDC}\n")

def print_section(text, icon="→"):
    """Imprime seção"""
    print(f"\n{Colors.CYAN}{'─' * 80}")
    print(f"  {icon} {text}")
    print(f"{'─' * 80}{Colors.ENDC}\n")

def print_success(text):
    """Imprime sucesso"""
    print(f"  {Colors.GREEN}✅ {text}{Colors.ENDC}")

def print_error(text):
    """Imprime erro"""
    print(f"  {Colors.RED}❌ {text}{Colors.ENDC}")

def print_warning(text):
    """Imprime aviso"""
    print(f"  {Colors.YELLOW}⚠️  {text}{Colors.ENDC}")

def print_info(text):
    """Imprime informação"""
    print(f"  {Colors.BLUE}ℹ️  {text}{Colors.ENDC}")

def print_command(cmd):
    """Imprime comando que será executado"""
    print(f"  {Colors.YELLOW}>> {' '.join(cmd)}{Colors.ENDC}")

def get_python_exe():
    """Retorna o caminho do Python no venv"""
    if sys.platform == "win32":
        return str(VENV_PATH / "Scripts" / "python.exe")
    else:
        return str(VENV_PATH / "bin" / "python")

def get_pip_exe():
    """Retorna o caminho do pip"""
    if sys.platform == "win32":
        return str(VENV_PATH / "Scripts" / "pip.exe")
    else:
        return str(VENV_PATH / "bin" / "pip")

def get_npm_exe():
    """Retorna caminho do npm"""
    if sys.platform == "win32":
        result = subprocess.run(["where", "npm"], capture_output=True, text=True)
    else:
        result = subprocess.run(["which", "npm"], capture_output=True, text=True)
    
    npm_path = result.stdout.strip()
    return npm_path if npm_path else "npm"

# ==================== VERIFICAÇÕES ====================

def check_environment():
    """Verifica se ambiente está pronto"""
    print_header("🔍 VERIFICANDO AMBIENTE", char="=", color=Colors.BLUE)
    
    print("Checando componentes necessários:\n")
    
    checks = {
        "📁 Backend": BACKEND_DIR.exists(),
        "📁 Frontend": FRONTEND_DIR.exists(),
        "🐍 Virtual Env": VENV_PATH.exists(),
    }
    
    all_ok = True
    for name, exists in checks.items():
        status = f"{Colors.GREEN}✅{Colors.ENDC}" if exists else f"{Colors.RED}❌{Colors.ENDC}"
        print(f"  {status} {name}")
        if not exists:
            all_ok = False
    
    if FRONTEND_DIR / "node_modules" in list(FRONTEND_DIR.glob("node_modules")):
        print(f"  {Colors.GREEN}✅{Colors.ENDC} 📦 Frontend Dependencies")
    else:
        print_warning("node_modules não encontrado - npm install será executado")
    
    print()
    
    if not all_ok:
        print_error("Ambiente incompleto!")
        print_info("Certifique-se que existem: backend/, frontend/ e .venv/")
        return False
    
    print_success("Ambiente verificado com sucesso!")
    return True

def clean_cache():
    """Limpa cache do projeto"""
    print_section("🧹 Limpando Cache", "🧹")
    
    # Limpar __pycache__
    for pycache_dir in BACKEND_DIR.rglob("__pycache__"):
        try:
            shutil.rmtree(pycache_dir)
            print_info(f"Removido: {pycache_dir.relative_to(PROJECT_ROOT)}")
        except Exception as e:
            print_warning(f"Erro ao remover {pycache_dir}: {e}")
    
    print_success("Cache limpo com sucesso!")

def apply_migrations():
    """Aplica migrações do Django"""
    print_section("🗄️  Aplicando Migrações", "🗄️")
    
    python_exe = get_python_exe()
    
    try:
        print_info("Aplicando migrações do Django...")
        print_command([python_exe, "manage.py", "migrate"])
        
        result = subprocess.run(
            [python_exe, "manage.py", "migrate"],
            cwd=str(BACKEND_DIR),
            capture_output=True,
            text=True,
            timeout=60
        )
        
        if result.returncode == 0:
            print_success("Migrações aplicadas com sucesso!")
            return True
        else:
            print_warning(f"Aviso nas migrações:\n{result.stderr}")
            return True  # Continuar mesmo com aviso
    except Exception as e:
        print_warning(f"Erro ao aplicar migrações: {e}")
        return True  # Continuar mesmo com erro

def install_frontend_deps():
    """Instala dependências do frontend"""
    print_section("📦 Verificando Dependências Frontend", "📦")
    
    npm_exe = get_npm_exe()
    
    if (FRONTEND_DIR / "node_modules").exists():
        print_success("node_modules já existe!")
        return True
    
    try:
        print_info("Instalando dependências com npm...")
        print_command([npm_exe, "install"])
        
        result = subprocess.run(
            [npm_exe, "install"],
            cwd=str(FRONTEND_DIR),
            capture_output=False,
            timeout=300
        )
        
        if result.returncode == 0:
            print_success("Dependências instaladas!")
            return True
        else:
            print_error("Erro ao instalar dependências!")
            return False
    except Exception as e:
        print_error(f"Erro: {e}")
        return False

# ==================== INICIALIZAÇÃO ====================

def start_backend(python_exe):
    """Inicia servidor Django backend"""
    print_section("⚙️  Iniciando Backend Django", "📊")
    
    cmd = [
        python_exe,
        "manage.py",
        "runserver",
        f"{BACKEND_HOST}:{BACKEND_PORT}"
    ]
    
    try:
        print_command(cmd)
        print_info(f"Backend rodará em http://{BACKEND_HOST}:{BACKEND_PORT}")
        
        # No Windows, abre em nova janela
        creationflags = subprocess.CREATE_NEW_CONSOLE if sys.platform == "win32" else 0
        
        process = subprocess.Popen(
            cmd,
            cwd=str(BACKEND_DIR),
            creationflags=creationflags
        )
        
        print_success("Backend iniciado!")
        return process
    except Exception as e:
        print_error(f"Erro ao iniciar backend: {e}")
        return None

def start_frontend(npm_exe):
    """Inicia servidor React frontend"""
    print_section("🎨 Iniciando Frontend React", "🖼️")
    
    cmd = [
        npm_exe,
        "run",
        "dev"
    ]
    
    try:
        print_command(cmd)
        print_info(f"Frontend rodará em http://{FRONTEND_HOST}:{FRONTEND_PORT}")
        
        # No Windows, abre em nova janela
        creationflags = subprocess.CREATE_NEW_CONSOLE if sys.platform == "win32" else 0
        
        process = subprocess.Popen(
            cmd,
            cwd=str(FRONTEND_DIR),
            creationflags=creationflags
        )
        
        print_success("Frontend iniciado!")
        return process
    except Exception as e:
        print_error(f"Erro ao iniciar frontend: {e}")
        return None

def display_info(local_ip):
    """Exibe informações de acesso"""
    print_header("📱 URLS DE ACESSO", "#", color=Colors.GREEN)
    
    os_name = platform.system()
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    print(f"  🖥️  Sistema: {os_name}")
    print(f"  🌐 IP Local: {local_ip}")
    print(f"  ⏰ Hora: {timestamp}\n")
    
    print("  📊 BACKEND (API REST):")
    print(f"     • Local: http://127.0.0.1:{BACKEND_PORT}")
    print(f"     • Rede:  http://{local_ip}:{BACKEND_PORT}\n")
    
    print("  🎨 FRONTEND (Interface Web):")
    print(f"     • Local: http://127.0.0.1:{FRONTEND_PORT}")
    print(f"     • Rede:  http://{local_ip}:{FRONTEND_PORT}\n")
    
    print("  📱 EM OUTRO DISPOSITIVO (Mesma WiFi/Rede):")
    print(f"     ➜ Abra no navegador: http://{local_ip}:{FRONTEND_PORT}\n")
    
    print("  💻 ENDPOINTS IMPORTANTES:")
    print(f"     • Criar Conta: http://{local_ip}:{FRONTEND_PORT}/register")
    print(f"     • Login: http://{local_ip}:{FRONTEND_PORT}/login")
    print(f"     • API Docs: http://{local_ip}:{BACKEND_PORT}/api/\n")

# ==================== MAIN ====================

def main():
    """Função principal"""
    
    # Banner
    print_header(f"🚀 SISTEMA DE ANOTAÇÕES v{__version__}", char="=", color=Colors.BOLD)
    print(f"  Modo: LAN (Rede Local)")
    print(f"  Backend: Django REST Framework + SQLite")
    print(f"  Frontend: React + Vite (Refatorado)")
    print(f"  Design: Glassmorphism Moderno ✨\n")
    
    # Mudar para diretório raiz
    os.chdir(PROJECT_ROOT)
    
    # 1. Verificar ambiente
    if not check_environment():
        print_error("Ambiente não pronto!")
        sys.exit(1)
    
    # 2. Limpar cache
    clean_cache()
    time.sleep(1)
    
    # 3. Detectar IP
    local_ip = get_local_ip()
    print_info(f"IP Local Detectado: {local_ip}")
    time.sleep(1)
    
    # 4. Aplicar migrações
    apply_migrations()
    time.sleep(1)
    
    # 5. Instalar dependências frontend
    if not install_frontend_deps():
        print_warning("Continuando mesmo com erro nas dependências...")
    time.sleep(1)
    
    # 6. Exibir URLs
    display_info(local_ip)
    
    # 7. Obter executáveis
    python_exe = get_python_exe()
    npm_exe = get_npm_exe()
    
    print_section("⚡ INICIANDO SERVIDORES", "🔥")
    
    # 8. Iniciar backend
    backend_process = start_backend(python_exe)
    time.sleep(3)
    
    # 9. Iniciar frontend
    frontend_process = start_frontend(npm_exe)
    time.sleep(3)
    
    # 10. Verificação final
    if backend_process and frontend_process:
        print_header("✅ SISTEMA INICIADO COM SUCESSO!", char="=", color=Colors.GREEN)
        
        print(f"  📊 STATUS DOS SERVIÇOS:")
        print(f"     {Colors.GREEN}✅{Colors.ENDC} Backend Django rodando em http://{local_ip}:{BACKEND_PORT}")
        print(f"     {Colors.GREEN}✅{Colors.ENDC} Frontend React rodando em http://{local_ip}:{FRONTEND_PORT}\n")
        
        print(f"  🌐 ACESSE AGORA:")
        print(f"     🖥️  Local: http://localhost:{FRONTEND_PORT}")
        print(f"     📱 Rede:  http://{local_ip}:{FRONTEND_PORT}\n")
        
        print(f"  ⚡ RECURSOS:")
        print(f"     ✨ Glassmorphism em todos os cards")
        print(f"     🎨 Tema claro/escuro (CORRIGIDO!)")
        print(f"     📱 Responsivo (desktop/tablet/mobile)")
        print(f"     🔐 Autenticação JWT")
        print(f"     📝 CRUD completo de notas")
        print(f"     🌐 Acessível em toda a rede LAN\n")
        
        print(f"  💡 DICAS:")
        print(f"     • Pressione {Colors.YELLOW}Ctrl+C{Colors.ENDC} para parar todos os serviços")
        print(f"     • Use {Colors.YELLOW}F12{Colors.ENDC} no navegador para ver console (erros)")
        print(f"     • Se não conectar, ping http://{local_ip}:{BACKEND_PORT}/api/\n")
        
        try:
            # Loop de manutenção
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            print_header("🛑 ENCERRANDO SERVIÇOS", char="=", color=Colors.YELLOW)
            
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
            
            print_success("Todos os serviços foram encerrados!")
            print_info("Até logo! 👋\n")
    else:
        print_error("Erro ao iniciar um ou ambos os serviços!")
        print_info("Verifique os logs acima")
        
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
        import traceback
        traceback.print_exc()
        sys.exit(1)
