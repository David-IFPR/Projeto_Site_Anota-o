# 📝 Sistema de Gerenciamento de Anotações

Um sistema web completo de gerenciamento de notas com autenticação JWT, interface responsiva e suporte para acesso em rede local.

## 🚀 Arquitetura

- **Backend**: Django + Django REST Framework
- **Frontend**: React + Vite
- **Banco de Dados**: SQLite
- **Autenticação**: JWT (djangorestframework-simplejwt)
- **CORS**: Habilitado para LAN

---

## ⚡ Inicialização Rápida

### Windows
```bash
start-lan.bat
```

### PowerShell
```powershell
Set-ExecutionPolicy -ExecutionPolicy Bypass -Scope Process
.\start-lan.ps1
```

### Linux/Mac
```bash
bash start-lan.sh
```

---

## 📍 Acessar em LAN

1. **Descobrir IP local**:
   - Windows: `ipconfig`
   - Linux: `ip addr`
   - Mac: `ifconfig | grep inet`

2. **Acessar do celular/outro PC**:
   ```
   http://SEU_IP:5173
   ```

---

## 🔧 Instalação Manual

### Backend
```bash
# Ativar ambiente virtual
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac

# Instalar dependências
cd backend
pip install -r requirements.txt

# Executar migrações
python manage.py migrate

# Iniciar servidor
python manage.py runserver 0.0.0.0:8000
```

### Frontend
```bash
cd frontend
npm install
npm run dev -- --host 0.0.0.0
```

---

## 🌐 URLs

- **Frontend**: `http://localhost:5173` ou `http://SEU_IP:5173`
- **Backend API**: `http://localhost:8000/api` ou `http://SEU_IP:8000/api`
- **Admin Django**: `http://localhost:8000/admin`

---

## 🎨 Funcionalidades

✅ **Autenticação**
- Registro de usuário
- Login com JWT
- Logout seguro

✅ **CRUD de Notas**
- Criar, ler, editar, deletar notas
- Notas privadas por usuário
- Timestamps de criação/atualização

✅ **Interface**
- Design responsivo
- Dark mode toggle
- Busca de notas em tempo real
- Animações suaves

✅ **Acesso em Rede**
- Execução em LAN
- Acesso via IP local
- Múltiplos dispositivos

---

## 📦 API Endpoints

| Método | Endpoint | Descrição |
|--------|----------|-----------|
| POST | `/api/register/` | Registrar usuário |
| POST | `/api/login/` | Fazer login |
| GET | `/api/notes/` | Listar notas |
| POST | `/api/notes/` | Criar nota |
| PUT | `/api/notes/{id}/` | Editar nota |
| DELETE | `/api/notes/{id}/` | Deletar nota |

---

## 🔐 Firewall (Se Necessário)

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

## 🧪 Teste de Conectividade

```bash
python test-lan.py
```

Verifica:
- ✓ Estrutura de diretórios
- ✓ Arquivos de configuração
- ✓ Disponibilidade de portas
- ✓ Ambiente virtual

---

## 📚 Documentação

- [GUIA-ACESSO-LAN.md](./GUIA-ACESSO-LAN.md) - Guia completo com troubleshooting
- [QUICK-START-LAN.md](./QUICK-START-LAN.md) - Instruções rápidas
- [backend/README.md](./backend/README.md) - Documentação do backend
- [frontend/README.md](./frontend/README.md) - Documentação do frontend

---

## 📁 Estrutura

```
Meu_site/
├── backend/              # Django API
│   ├── manage.py
│   ├── requirements.txt
│   ├── notes_app/       # Project settings
│   └── my_notes/        # App Django
├── frontend/            # React App
│   ├── package.json
│   ├── src/
│   │   ├── config/      # Configuração API
│   │   ├── context/     # Context providers
│   │   ├── pages/       # Páginas
│   │   └── components/  # Componentes
│   └── public/
├── .venv/              # Ambiente virtual
├── start-lan.bat       # Script Windows CMD
├── start-lan.ps1       # Script PowerShell
├── start-lan.sh        # Script Linux/Mac
├── test-lan.py         # Teste de conectividade
└── README.md           # Este arquivo
```

---

## 🐛 Troubleshooting

### "Conexão recusada"
```bash
# Liberar firewall e verificar portas
netstat -ano | findstr :8000
```

### "CORS Error"
Já está configurado em `backend/notes_app/settings.py`

### Frontend não encontra API
Auto-detecta IP em `frontend/src/config/api.js`

### Porta já em uso
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux
lsof -i :8000
kill -9 <PID>
```

---

## 🎯 Próximos Passos

1. Execute `start-lan.bat` (ou equivalente do seu OS)
2. Descubra seu IP local
3. Acesse do celular: `http://IP:5173`
4. Teste login e CRUD de notas

---

## 📞 Suporte

Para problemas com LAN, veja [GUIA-ACESSO-LAN.md](./GUIA-ACESSO-LAN.md)

---

## 🔐 Notas de Segurança

⚠️ Configurações atuais são para **desenvolvimento local apenas**!

Para produção:
- [ ] `DEBUG = False`
- [ ] ALLOWED_HOSTS específicos
- [ ] CORS restrito
- [ ] HTTPS/SSL
- [ ] Validação aprimorada

---

**Criado em 2026** | Sistema pronto para uso em LAN 🎉