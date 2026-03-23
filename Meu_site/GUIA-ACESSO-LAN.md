# 🌐 Guia Completo: Acessar o Sistema em Rede Local (LAN)

## 📱 Objetivo
Permitir acesso ao sistema de anotações de qualquer dispositivo na mesma rede WiFi (celular, tablet, outro PC).

---

## 🚀 QUICK START (Rápido)

### Windows PowerShell
```powershell
# Na pasta raiz do projeto (Meu_site)
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process
.\start-lan.ps1
```

### Windows CMD
```cmd
start-lan.bat
```

### Linux/Mac
```bash
bash start-lan.sh
```

---

## 📍 Descobrir seu IP Local

### Windows
```cmd
ipconfig
```
Procurar por "IPv4 Address" na seção WiFi ou Ethernet (exemplo: 192.168.1.100)

### Linux
```bash
ip addr
# ou
ifconfig
```

### Mac
```bash
ifconfig | grep inet
```

---

## 🔧 Configuração Manual

### 1. Backend Django

**Arquivo: `backend/notes_app/settings.py`** (já configurado)
```python
DEBUG = True
ALLOWED_HOSTS = ['*']
CORS_ALLOW_ALL_ORIGINS = True
```

**Comando para iniciar:**
```bash
cd backend
python manage.py runserver 0.0.0.0:8000
```

✅ Acesso: `http://SEU_IP:8000/api/`

---

### 2. Frontend React

**Arquivo: `frontend/src/config/api.js`** (já criado)
- Detecta automaticamente o IP local
- Usa a URL correta para a API

**Comando para iniciar:**
```bash
cd frontend
npm install  # primeira vez
npm run dev -- --host 0.0.0.0
```

✅ Acesso: `http://SEU_IP:5173`

---

## 🔓 Liberar Portas no Firewall

### Windows Defender Firewall

#### PowerShell (Admin):
```powershell
# Permitir Django (8000)
New-NetFirewallRule -DisplayName "Django 8000" -Direction Inbound -LocalPort 8000 -Protocol TCP -Action Allow

# Permitir Vite React (5173)
New-NetFirewallRule -DisplayName "Vite 5173" -Direction Inbound -LocalPort 5173 -Protocol TCP -Action Allow
```

#### GUI:
1. Windows Defender Firewall → Advanced Settings
2. Inbound Rules → New Rule
3. Port → TCP → Portas específicas → 8000 ou 5173 → Allow

### Linux (UFW):
```bash
sudo ufw allow 8000
sudo ufw allow 5173
```

---

## 🌐 Estrutura de Requisições

### Como o Frontend se conecta:
```
1. Você acessa: http://192.168.1.100:5173
2. React auto-detecta o IP: 192.168.1.100
3. Envia requisições para: http://192.168.1.100:8000/api/
```

### Fluxo de Login (Exemplo):
```
POST http://192.168.1.100:8000/api/login/
{
  "username": "seu_usuario",
  "password": "sua_senha"
}
```

---

## 📱 Acessar do Celular/Outro PC

### Requisitos:
- ✅ Mesmo WiFi
- ✅ Firewall liberado
- ✅ Backend rodando
- ✅ Frontend rodando

### Passos:
1. Descubra seu IP: `ipconfig` (ex: 192.168.1.100)
2. No celular/outro PC, abra o navegador
3. Digite: `http://192.168.1.100:5173`
4. Teste o login/registro

---

## ❌ Solução de Problemas

### Problema: "Recusado: Não consegue conectar"

**Solução 1: Firewall bloqueando**
```powershell
# Liberar portas
New-NetFirewallRule -DisplayName "Django 8000" -Direction Inbound -LocalPort 8000 -Protocol TCP -Action Allow
New-NetFirewallRule -DisplayName "Vite 5173" -Direction Inbound -LocalPort 5173 -Protocol TCP -Action Allow
```

**Solução 2: Verificar IP**
```cmd
ipconfig
# Confirmar que está na mesma rede do celular
```

**Solução 3: Backend não está rodando**
```bash
cd backend
python manage.py runserver 0.0.0.0:8000
# Verificar porta aberta: netstat -ano | findstr :8000
```

---

### Problema: "CORS Error" ou "Acesso negado"

**Solução: Já está configurado**
```python
# Em backend/notes_app/settings.py:
CORS_ALLOW_ALL_ORIGINS = True
ALLOWED_HOSTS = ['*']
```

Se ainda houver erro, verifique:
```bash
cd backend
python manage.py migrate
python manage.py check
```

---

### Problema: Frontend não encontra a API

**Causa:** IP incorreto no frontend

**Solução:** O arquivo `src/config/api.js` detecta automaticamente
- Se a detecção falhar, edite `src/config/api.js`:
```javascript
// Substituir:
const host = getCurrentHost();
// Por seu IP específico:
const host = '192.168.1.100';
```

---

### Problema: React/Django em portas diferentes

**Solução:** Usar os comandos corretos
```bash
# Backend na porta 8000
python manage.py runserver 0.0.0.0:8000

# Frontend na porta 5173 com host externo
npm run dev -- --host 0.0.0.0
```

---

## 🧪 Teste Completo

### 1️⃣ Abra o terminal na pasta raiz
```bash
cd Meu_site
```

### 2️⃣ Inicie o backend
```bash
cd backend
python manage.py runserver 0.0.0.0:8000
```
✅ Deve aparecer: `Starting development server at http://0.0.0.0:8000/`

### 3️⃣ Em outro terminal, inicie o frontend
```bash
cd frontend
npm run dev -- --host 0.0.0.0
```
✅ Deve aparecer: `VITE v5.0.0  ready in XXX ms`

### 4️⃣ Encontre seu IP
```cmd
ipconfig
# Procure por IPv4 Address em sua conexão WiFi
```

### 5️⃣ Acesse pelo navegador
```
http://SEU_IP_LOCAL:5173
```

### 6️⃣ Teste as funcionalidades
- ✅ Registrar novo usuário
- ✅ Fazer login
- ✅ Criar nota
- ✅ Editar nota
- ✅ Deletar nota
- ✅ Buscar nota
- ✅ Dark mode

---

## 📋 Checklist Pré-Inicialização

- [ ] Backend em `Meu_site/backend/`
- [ ] Frontend em `Meu_site/frontend/`
- [ ] Ambiente virtual `.venv` ativado
- [ ] Dependências instaladas (`pip install -r requirements.txt` e `npm install`)
- [ ] Banco de dados migrado (`python manage.py migrate`)
- [ ] Firewall permite portas 8000 e 5173
- [ ] WiFi está funcionando

---

## 🎯 Exemplo Completo (Windows)

```powershell
# Abrir PowerShell como Admin
# Na pasta: C:\Users\SEU_USUARIO\OneDrive - Digytec Tecnologia\Área de Trabalho\Meu_site

# Ativar venv
.\.venv\Scripts\Activate.ps1

# Verificar IP
ipconfig

# Terminal 1 - Backend
cd backend
python manage.py runserver 0.0.0.0:8000

# Terminal 2 - Frontend (abrir outra aba no terminal)
cd frontend
npm run dev -- --host 0.0.0.0

# No celular/outro PC:
# Abrir: http://192.168.1.XXX:5173
```

---

## 🔐 Notas de Segurança

⚠️ **Esses ajustes são apenas para desenvolvimento em LAN LOCAL!**

Para produção:
- [ ] `DEBUG = False`
- [ ] ALLOWED_HOSTS específicos
- [ ] CORS restrito
- [ ] SSL/HTTPS
- [ ] Validação mais rigorosa

---

## 📞 Suporte Rápido

| Problema | Comando |
|----------|---------|
| IP não aparece | `ipconfig` |
| Porta 8000 ocupada | `netstat -ano \| findstr :8000` |
| Reiniciar serviços | Fechar terminals e `start-lan.bat` |
| Limpar cache React | `cd frontend && npm run dev -- --host --force` |
| Testar conexão | `curl http://SEU_IP:8000/api/` |

---

## 📚 Arquivos Alterados

- ✅ `backend/notes_app/settings.py` - ALLOWED_HOSTS e CORS
- ✅ `frontend/src/config/api.js` - Detecta IP automaticamente
- ✅ `frontend/src/context/AuthContext.jsx` - Usa API dinâmica
- ✅ `frontend/src/context/NotesContext.jsx` - Usa API dinâmica
- ✅ `start-lan.bat` - Script automático Windows
- ✅ `start-lan.ps1` - Script PowerShell Windows

---

Tudo pronto! 🎉 Agora é só executar `start-lan.bat` ou `start-lan.ps1` e acessar de qualquer dispositivo na rede.