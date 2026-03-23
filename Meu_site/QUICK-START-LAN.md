# INICIAR APLICAÇÃO EM LAN - INSTRUÇÕES RÁPIDAS

## 🚀 Forma Mais Fácil

### Windows (CMD)
```
start-lan.bat
```

### Windows (PowerShell)
```powershell
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process
.\start-lan.ps1
```

### Linux/Mac
```bash
bash start-lan.sh
```

---

## 📍 Descobrir IP Local

Após executar o script, ele mostrará seu IP.

Ou manualmente:

### Windows
```
ipconfig
```
Procure por "IPv4 Address" (exemplo: 192.168.1.100)

### Linux
```
ip addr
```

### Mac
```
ifconfig | grep inet
```

---

## 🌐 Acessar do Celular/Outro PC

Navegador: **http://SEU_IP:5173**

Exemplo: **http://192.168.1.100:5173**

---

## ⚙️ Inicialização Manual (Se Script Falhar)

### Terminal 1 - Backend
```bash
cd backend
python manage.py runserver 0.0.0.0:8000
```

### Terminal 2 - Frontend
```bash
cd frontend
npm run dev -- --host 0.0.0.0
```

---

## 🔓 Se Não Conectar (Firewall)

### Windows PowerShell (Admin)
```powershell
New-NetFirewallRule -DisplayName "Django 8000" -Direction Inbound -LocalPort 8000 -Protocol TCP -Action Allow
New-NetFirewallRule -DisplayName "Vite 5173" -Direction Inbound -LocalPort 5173 -Protocol TCP -Action Allow
```

### Linux
```bash
sudo ufw allow 8000
sudo ufw allow 5173
```

---

## ❌ Troubleshooting

| Problema | Solução |
|----------|---------|
| "Connection refused" | Abrir firewall (comandos acima) |
| Frontend não vê API | Usar IP correto na função `getAPIBaseURL()` |
| "Port already in use" | `netstat -ano \| findstr :8000` para Windows |
| CORS Error | Já está configurado em `settings.py` |

---

## 📋 Checklist

- [ ] Backend rodando (`http://IP:8000/api/`)
- [ ] Frontend rodando (`http://IP:5173`)
- [ ] Firewall liberado para portas 8000 e 5173
- [ ] Mesmo WiFi no celular/outro PC
- [ ] Ambiente virtual ativado

---

## 🎯 Exemplo Rápido

```powershell
# Terminal 1
cd backend
python manage.py runserver 0.0.0.0:8000

# Terminal 2 (novo)
cd frontend
npm run dev -- --host 0.0.0.0

# No celular:
# http://192.168.1.100:5173
```

Pronto! 🎉