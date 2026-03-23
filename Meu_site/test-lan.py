#!/usr/bin/env python
"""
Script de Teste de Conectividade LAN
Verifica se o sistema está pronto para rodar em LAN
"""

import socket
import subprocess
import sys
import os
from pathlib import Path

def get_local_ip():
    """Detecta o IP local da máquina"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "127.0.0.1"

def check_port_available(port):
    """Verifica se uma porta está disponível"""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    result = sock.connect_ex(('127.0.0.1', port))
    sock.close()
    return result != 0

def check_file_exists(path):
    """Verifica se um arquivo existe"""
    return Path(path).exists()

def run_checks():
    """Executa todos os checks"""
    print("\n" + "="*50)
    print("  VERIFICAÇÃO DE SISTEMA LAN")
    print("="*50 + "\n")
    
    local_ip = get_local_ip()
    print(f"✓ IP Local detectado: {local_ip}\n")
    
    all_ok = True
    
    # Verificar estrutura de diretórios
    print("📁 Estrutura de Diretórios:")
    dirs = {
        'backend': './backend',
        'frontend': './frontend',
        'venv': './.venv'
    }
    
    for name, path in dirs.items():
        exists = check_file_exists(path)
        status = "✓" if exists else "✗"
        print(f"  {status} {name}: {path}")
        if not exists:
            all_ok = False
    
    print()
    
    # Verificar arquivos importantes
    print("📄 Arquivos de Configuração:")
    files = {
        'Django Settings': './backend/notes_app/settings.py',
        'API Config': './frontend/src/config/api.js',
        'Requirements': './backend/requirements.txt',
        'Package.json': './frontend/package.json',
    }
    
    for name, path in files.items():
        exists = check_file_exists(path)
        status = "✓" if exists else "✗"
        print(f"  {status} {name}: {path}")
        if not exists:
            all_ok = False
    
    print()
    
    # Verificar portas disponíveis
    print("🔌 Verificação de Portas:")
    ports = {
        'Django': 8000,
        'Vite React': 5173
    }
    
    for name, port in ports.items():
        available = check_port_available(port)
        status = "✓" if available else "✗"
        availability = "Disponível" if available else "OCUPADA"
        print(f"  {status} Porta {port} ({name}): {availability}")
        if not available:
            all_ok = False
    
    print()
    
    # Verificar ambiente virtual
    print("🐍 Ambiente Virtual:")
    venv_path = Path('.venv/Scripts/python.exe') if sys.platform == 'win32' else Path('.venv/bin/python')
    venv_exists = venv_path.exists()
    status = "✓" if venv_exists else "✗"
    print(f"  {status} .venv encontrado")
    if not venv_exists:
        all_ok = False
    
    print()
    
    # Resultado final
    print("="*50)
    if all_ok:
        print("✓ TUDO OK! Pronto para iniciar em LAN")
        print()
        print("🚀 Próximos passos:")
        print(f"   1. Windows: start-lan.bat")
        print(f"   2. PowerShell: .\\start-lan.ps1")
        print(f"   3. Linux/Mac: bash start-lan.sh")
        print()
        print(f"📱 URL para celular/outro PC:")
        print(f"   http://{local_ip}:5173")
    else:
        print("✗ Alguns problemas detectados!")
        print("  Verifique os itens com ✗ acima")
    
    print("="*50 + "\n")
    
    return all_ok

if __name__ == '__main__':
    os.chdir(Path(__file__).parent)
    success = run_checks()
    sys.exit(0 if success else 1)