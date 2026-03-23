# 🚀 run.py - Iniciar Toda a Aplicação

Script Python para iniciar Backend (Django) + Frontend (React) com um único comando.

## 📋 O que faz

- ✅ Verifica se o ambiente está pronto
- ✅ Detecta IP local automaticamente
- ✅ Inicia Backend Django na porta 8000
- ✅ Inicia Frontend React na porta 5173
- ✅ Exibe URLs de acesso (local e LAN)
- ✅ Gerencia ambos os processos

## 🚀 Como usar

### Windows
```bash
python run.py
```

### Linux/Mac
```bash
python3 run.py
```

### Com ambiente virtual ativado (opcional)
```bash
.venv\Scripts\python.exe run.py  # Windows
source .venv/bin/activate && python run.py  # Linux/Mac
```

## 📱 URLs Exibidas

Após iniciar, você verá:

```
🖥️  Backend (API):
    http://127.0.0.1:8000
    http://192.168.1.100:8000

💻 Frontend:
    http://127.0.0.1:5173
    http://192.168.1.100:5173

📱 Celular/Outro PC:
    http://192.168.1.100:5173
```

## 🛑 Parar os servidores

Pressione `Ctrl+C` no terminal

## ❌ Se não funcionar

### Python não reconhecido
```bash
# Verifique se está ativado o venv
python --version
```

### npm não encontrado
Instale Node.js: https://nodejs.org/

### Porta já em uso
```bash
# Windows
netstat -ano | findstr :8000
netstat -ano | findstr :5173

# Linux
lsof -i :8000
lsof -i :5173
```

## 📝 Logs

O script mostra:
- ✅ Verificação de ambiente
- ✅ IP local detectado
- ✅ URLs de acesso
- ✅ Status dos servidores

## 🎯 Diferenças

| Método | Vantagem |
|--------|----------|
| `run.py` | Tudo em um comando |
| `start-lan.bat` | GUI (Windows) |
| `start-lan.ps1` | Colorido (PowerShell) |
| Manual | Controle total |

## 💡 Dica

Crie um atalho para executar rapidamente:

### Windows
1. Crie `run.bat`:
```batch
@echo off
cd /d "%~dp0"
python run.py
pause
```

2. Crie atalho que execute `run.bat`

### Linux/Mac
```bash
chmod +x run.py
ln -s run.py /usr/local/bin/my-notes
# Depois: my-notes
```

---

**Pronto!** Execute `python run.py` e acesse seu sistema!