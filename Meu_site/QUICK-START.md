# ⚡ GUIA RÁPIDO - COMEÇAR A USAR

## 🚀 EM 3 PASSOS

### 1️⃣ Abra Terminal na Pasta do Projeto
```bash
cd "C:\Users\DavidAparecidodosSan\OneDrive - Digytec Tecnologia\Área de Trabalho\Meu_site"
```

### 2️⃣ Execute o Script
```bash
python run_complete.py
```

### 3️⃣ Abra no Navegador
```
http://localhost:5173
```

---

## 📱 PARA ACESSAR DO SEU CELULAR/TABLET

### Na mesma WiFi/Rede?

1. Procure a linha `🌐 IP Local:` no terminal
   - Exemplo: `192.168.2.21`

2. No celular/tablet, abra:
   ```
   http://192.168.2.21:5173
   ```

3. Pronto! 🎉

---

## ✨ O QUE FOI CORRIGIDO

| Problema | Status | Solução |
|----------|--------|---------|
| Texto escuro em dark mode | ✅ Corrigido | CSS atualizado |
| Arquivos desnecessários | ✅ Removido | 8 docs + cache limpo |
| Acesso em LAN | ✅ Funcionando | Detecta IP automaticamente |
| Script fraco | ✅ Melhorado | run_complete.py criado |

---

## 📊 ENDPOINTS IMPORTANTES

| Serviço | URL |
|---------|-----|
| **Frontend** | http://localhost:5173 |
| **Backend API** | http://localhost:8000/api/ |
| **Admin Django** | http://localhost:8000/admin/ |
| **Criar Conta** | http://localhost:5173/register |
| **Login** | http://localhost:5173/login |

---

## 🎮 TESTES BÁSICOS

### ✅ Teste 1: Frontend Carrega
- [ ] Abrir `http://localhost:5173`
- [ ] Deve aparecer tela de login/register

### ✅ Teste 2: Dark Mode
- [ ] Clique no botão de dark mode (lua)
- [ ] Texto "✨ Criar Nova Nota" deve ser **BRANCO**
- [ ] Não deve estar escuro ❌

### ✅ Teste 3: Criar Conta
- [ ] Email: `teste@example.com`
- [ ] Senha: `123456`
- [ ] Clique em Registrar

### ✅ Teste 4: Criar Nota
- [ ] Clique em "✨ Criar Nova Nota"
- [ ] Título: "Teste"
- [ ] Conteúdo: "Funcionando!"
- [ ] Clique em "✓ Adicionar Nota"

### ✅ Teste 5: Acesso LAN
- [ ] Do celular: `http://SEU_IP:5173`
- [ ] Deve mostrar a mesma interface
- [ ] Tente criar uma nota de lá

---

## 🛑 PARAR OS SERVIDORES

No terminal onde `run_complete.py` está rodando:

```bash
Pressione: Ctrl + C
```

Espere alguns segundos para encerrar normalmente.

---

## 🆘 PROBLEMAS COMUNS

### ❌ "Port 5173 already in use"
**Solução:** Fechar andere aplicações usando a porta
```bash
# Windows
netstat -a -n -o | findstr 5173

# Linux/Mac
lsof -i :5173
```

### ❌ "Cannot connect from outro device"
1. Verificar IP: `ipconfig` (Windows)
2. Garantir mesma WiFi
3. Verificar firewall (Abrir portal 5173 e 8000)

### ❌ "Dark mode ainda escuro"
1. Limpar cache do navegador: `Ctrl + Shift + Delete`
2. Hard refresh: `Ctrl + F5`
3. Abrir em nova aba anônima

---

## 📚 ARQUIVOS IMPORTANTES

- **Script novo:** `run_complete.py` (RECOMENDADO)
- **Script original:** `run.py` (Ainda funciona)
- **Changelog:** `CHANGELOG-REFACTORING.md` (Todas as mudanças)
- **Backend:** `backend/notes_app/settings.py` (Config Django)
- **Frontend:** `frontend/vite.config.js` (Config Vite)

---

## 💡 DICAS

✨ Salve a URL do seu IP para acesso futuro:
```
http://192.168.2.21:5173
```

📱 Teste em múltiplos dispositivos:
- PC principal: localhost:5173
- Notebook: SEU_IP:5173
- Celular: SEU_IP:5173

🔐 Para acessar sem WiFi:
- Use Hotspot do PC
- Conecte outro device no hotspot
- Acesse via IP (mesmo processo)

---

## 📞 SUPORTE

Veja `CHANGELOG-REFACTORING.md` para:
- Troubleshooting completo
- Lista de mudanças
- Estatísticas do projeto
- Próximos passos

---

**Versão:** 2.1  
**Última atualização:** 23/03/2026  
**Status:** ✅ Pronto para usar!

