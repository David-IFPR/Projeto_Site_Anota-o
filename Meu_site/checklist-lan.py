#!/usr/bin/env python3
"""
Checklist Interativo para Inicialização em LAN
Verifica tudo antes de iniciar
"""

import os
import sys
from pathlib import Path

def print_header(text):
    print(f"\n{'='*60}")
    print(f"  {text}")
    print(f"{'='*60}\n")

def print_item(status, text, details=""):
    emoji = "✅" if status else "❌"
    print(f"{emoji} {text}")
    if details:
        print(f"   └─ {details}")

def check_item():
    """Retorna input do usuário (Y/N)"""
    response = input("   → Confirmado? (S/n): ").strip().lower()
    return response != 'n'

def main():
    print_header("🚀 CHECKLIST DE INICIALIZAÇÃO LAN")
    
    all_ok = True
    
    # Seção 1: Verificações Automáticas
    print("1️⃣  VERIFICAÇÕES AUTOMÁTICAS")
    print("-" * 60)
    
    checks = {
        'Backend': './backend',
        'Frontend': './frontend',
        'Ambiente Virtual': './.venv'
    }
    
    for name, path in checks.items():
        exists = Path(path).exists()
        print_item(exists, f"{name} instalado: {path}")
        if not exists:
            all_ok = False
            print("   ⚠️  ERRO: Pasta não encontrada!")
    
    # Seção 2: Verificar Node.js
    print("\n2️⃣  DEPENDÊNCIAS DO SISTEMA")
    print("-" * 60)
    
    nodejs_ok = os.system("node --version > nul 2>&1" if sys.platform == "win32" else "node --version > /dev/null 2>&1") == 0
    print_item(nodejs_ok, "Node.js instalado")
    if not nodejs_ok:
        print("   ⚠️  ERRO: Node.js não encontrado. Instale em https://nodejs.org/")
        all_ok = False
    
    python_ok = os.system("python --version > nul 2>&1" if sys.platform == "win32" else "python --version > /dev/null 2>&1") == 0
    print_item(python_ok, "Python instalado")
    if not python_ok:
        print("   ⚠️  ERRO: Python não encontrado")
        all_ok = False
    
    # Seção 3: Verificar Dependências Instaladas
    print("\n3️⃣  DEPENDÊNCIAS DO PROJETO")
    print("-" * 60)
    
    backend_ok = Path('./backend/requirements.txt').exists()
    print_item(backend_ok, "Backend requirements.txt existe")
    
    frontend_ok = Path('./frontend/package.json').exists()
    print_item(frontend_ok, "Frontend package.json existe")
    
    # Seção 4: Checklist Manual
    print("\n4️⃣  CHECKLIST MANUAL")
    print("-" * 60)
    
    manual_checks = [
        ("Executou: python manage.py migrate", check_item()),
        ("Executou: npm install (no frontend)", check_item()),
        ("Firewall permite portas 8000 e 5173", check_item()),
        ("Está no mesmo WiFi para testar LAN", check_item()),
    ]
    
    for check, result in manual_checks:
        print_item(result, check)
        if not result:
            all_ok = False
    
    # Resultado Final
    print_header("📊 RESULTADO")
    
    if all_ok:
        print("✅ TUDO PRONTO! Você pode iniciar os servidores!\n")
        print("Próximos passos:")
        print("1. Windows: start-lan.bat")
        print("2. PowerShell: .\\start-lan.ps1")
        print("3. Linux/Mac: bash start-lan.sh")
        print("\nOu manualmente:")
        print("Terminal 1: cd backend && python manage.py runserver 0.0.0.0:8000")
        print("Terminal 2: cd frontend && npm run dev -- --host 0.0.0.0")
    else:
        print("❌ ALGUNS PROBLEMAS ENCONTRADOS")
        print("\nVerifique os itens com ❌ acima e execute o comando apropriado:")
        print("\nBackend:")
        print("  cd backend")
        print("  pip install -r requirements.txt")
        print("  python manage.py migrate")
        print("\nFrontend:")
        print("  cd frontend")
        print("  npm install")
    
    print("\n" + "="*60 + "\n")
    
    return all_ok

if __name__ == '__main__':
    os.chdir(Path(__file__).parent)
    success = main()
    sys.exit(0 if success else 1)