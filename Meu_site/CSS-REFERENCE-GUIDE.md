# 🎨 CSS Reference Guide - Sistema de Design

## 📍 Localização do CSS

```
frontend/src/
└── index.css (260+ linhas)
```

---

## 🎯 Sistema de Cores

### **CSS Variables (Raiz)**

```css
:root {
  --primary-color: #4f46e5;        /* Roxo Principal */
  --primary-dark: #4338ca;         /* Roxo Escuro */
  --primary-light: #6366f1;        /* Roxo Claro */
  --danger-color: #ef4444;         /* Vermelho */
  --success-color: #22c55e;        /* Verde */
  --warning-color: #f59e0b;        /* Amarelo */
  --bg-light: #ffffff;             /* Branco */
  --bg-dark: #0f172a;              /* Cinza Escuro */
  --card-light: rgba(255, 255, 255, 0.95);
  --card-dark: rgba(15, 23, 42, 0.8);
  --text-light: #1e293b;           /* Texto Claro */
  --text-dark: #f1f5f9;            /* Texto Escuro */
  --border-light: rgba(0, 0, 0, 0.1);
  --border-dark: rgba(255, 255, 255, 0.1);
  --glass-border: rgba(255, 255, 255, 0.2);
}
```

### **Modo Escuro**

```css
.dark {
  --bg-color: var(--bg-dark);
  --text-color: var(--text-dark);
  --card-bg: var(--card-dark);
  --border-color: var(--border-dark);
}
```

---

## 🖼️ Fundo (Background)

### **Imagem + Overlay**

```css
body::before {
  content: "";
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background-image: url('https://images.unsplash.com/photo-1501785888041-af3ef285b470?w=1600&q=80');
  background-size: cover;
  background-position: center;
  background-repeat: no-repeat;
  background-attachment: fixed;
  filter: brightness(0.7) blur(1px);
  z-index: -2;
}

body::after {
  content: "";
  position: fixed;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  background: rgba(0, 0, 0, 0.35);
  backdrop-filter: blur(2px);
  z-index: -1;
}

body.dark::after {
  background: rgba(0, 0, 0, 0.5);
}
```

---

## 🧪 Glassmorphism Pattern

### **Padrão Base**

```css
.glassmorphic-element {
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.3);
  border-radius: 16px;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
}

.glassmorphic-element:focus-within,
.glassmorphic-element:hover {
  background: rgba(255, 255, 255, 0.95);
  border-color: rgba(79, 70, 229, 0.2);
  box-shadow: 0 12px 40px rgba(79, 70, 229, 0.15);
}
```

### **Modo Escuro**

```css
.dark .glassmorphic-element {
  background: rgba(15, 23, 42, 0.8);
  border-color: rgba(255, 255, 255, 0.1);
}

.dark .glassmorphic-element:hover {
  background: rgba(15, 23, 42, 0.9);
  border-color: rgba(79, 70, 229, 0.3);
}
```

---

## 🎨 Componentes

### **Navbar**

```css
.navbar {
  background: rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid var(--glass-border);
  padding: 1.5rem 2rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
  flex-wrap: wrap;
  gap: 1.5rem;
}

.navbar h1 {
  font-size: 1.75rem;
  font-weight: 700;
  color: white;
  text-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
  letter-spacing: -0.025em;
}
```

### **Container Centralizado**

```css
.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 2.5rem 1.5rem;
  flex: 1;
  width: 100%;
}

.container h2 {
  color: white;
  font-size: 2rem;
  margin-bottom: 2rem;
  text-shadow: 0 2px 8px rgba(0, 0, 0, 0.3);
  font-weight: 700;
}
```

### **Search Input**

```css
.search-input-group {
  width: 100%;
  max-width: 500px;
}

.search-input-group input {
  width: 100%;
  padding: 0.875rem 1.5rem;
  border: 1px solid var(--glass-border);
  border-radius: 50px;
  background: rgba(255, 255, 255, 0.95);
  backdrop-filter: blur(10px);
  color: var(--text-light);
  font-size: 0.95rem;
  transition: all 0.3s ease;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.1);
}

.search-input-group input:focus {
  outline: none;
  background: rgba(255, 255, 255, 1);
  backdrop-filter: blur(20px);
  box-shadow: 0 12px 32px rgba(79, 70, 229, 0.2);
  border-color: rgba(79, 70, 229, 0.3);
}
```

### **Note Card**

```css
.note-card {
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.3);
  border-radius: 16px;
  padding: 1.5rem;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
  transition: all 0.4s cubic-bezier(0.23, 1, 0.320, 1);
  position: relative;
  overflow: hidden;
}

.note-card::before {
  content: "";
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 4px;
  background: linear-gradient(90deg, #4f46e5, #6366f1);
  opacity: 0;
  transition: opacity 0.3s ease;
}

.note-card:hover {
  transform: translateY(-8px) scale(1.02);
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.15);
  background: rgba(255, 255, 255, 0.95);
  border-color: rgba(79, 70, 229, 0.2);
}

.note-card:hover::before {
  opacity: 1;
}
```

### **Form**

```css
.note-form {
  background: rgba(255, 255, 255, 0.9);
  backdrop-filter: blur(10px);
  border: 1px solid rgba(255, 255, 255, 0.3);
  border-radius: 16px;
  padding: 2rem;
  margin-bottom: 2.5rem;
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
  transition: all 0.3s ease;
}

.note-form:focus-within {
  box-shadow: 0 12px 40px rgba(79, 70, 229, 0.15);
  border-color: rgba(79, 70, 229, 0.2);
}
```

### **Grid Layout**

```css
.grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 1.5rem;
  margin-bottom: 2rem;
}

@media (max-width: 768px) {
  .grid {
    grid-template-columns: 1fr;
    gap: 1rem;
  }
}
```

---

## 🔘 Botões

### **Button Base**

```css
.btn {
  padding: 0.75rem 1.5rem;
  border: none;
  border-radius: 8px;
  background: linear-gradient(135deg, var(--primary-color), var(--primary-light));
  color: white;
  font-weight: 600;
  font-size: 0.95rem;
  cursor: pointer;
  transition: all 0.3s cubic-bezier(0.23, 1, 0.320, 1);
  box-shadow: 0 4px 12px rgba(79, 70, 229, 0.3);
  font-family: inherit;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 0.5rem;
  white-space: nowrap;
}

.btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 20px rgba(79, 70, 229, 0.4);
  background: linear-gradient(135deg, var(--primary-dark), var(--primary-color));
}

.btn:active {
  transform: translateY(0);
  box-shadow: 0 2px 8px rgba(79, 70, 229, 0.3);
}

.btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
  transform: none;
}
```

### **Button Danger**

```css
.btn-danger {
  background: linear-gradient(135deg, var(--danger-color), #dc2626);
  box-shadow: 0 4px 12px rgba(239, 68, 68, 0.3);
}

.btn-danger:hover {
  background: linear-gradient(135deg, #dc2626, #b91c1c);
  box-shadow: 0 8px 20px rgba(239, 68, 68, 0.4);
}
```

### **Button Success**

```css
.btn-success {
  background: linear-gradient(135deg, var(--success-color), #16a34a);
  box-shadow: 0 4px 12px rgba(34, 197, 94, 0.3);
}

.btn-success:hover {
  background: linear-gradient(135deg, #16a34a, #15803d);
  box-shadow: 0 8px 20px rgba(34, 197, 94, 0.4);
}
```

### **Button Group**

```css
.btn-group {
  display: flex;
  gap: 0.75rem;
  flex-wrap: wrap;
  margin-top: 1rem;
}

.note-card .btn-group {
  margin-top: 1.25rem;
  padding-top: 1.25rem;
  border-top: 1px solid var(--border-light);
}
```

---

## 📝 Inputs e Textareas

### **Form Group**

```css
.form-group {
  margin-bottom: 1.25rem;
  display: flex;
  flex-direction: column;
}

.form-group label {
  display: block;
  margin-bottom: 0.5rem;
  font-weight: 600;
  color: var(--text-light);
  font-size: 0.95rem;
  transition: all 0.3s ease;
}

.dark .form-group label {
  color: var(--text-dark);
}
```

### **Input & Textarea**

```css
.form-group input,
.form-group textarea {
  padding: 0.875rem 1rem;
  border: 2px solid var(--border-light);
  border-radius: 8px;
  background: rgba(255, 255, 255, 0.8);
  color: var(--text-light);
  font-family: inherit;
  font-size: 0.95rem;
  transition: all 0.3s ease;
  resize: vertical;
}

.dark .form-group input,
.dark .form-group textarea {
  background: rgba(30, 41, 59, 0.5);
  color: var(--text-dark);
  border-color: var(--border-dark);
}

.form-group input:focus,
.form-group textarea:focus {
  outline: none;
  border-color: var(--primary-color);
  background: rgba(255, 255, 255, 0.95);
  box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.1);
}

.form-group textarea {
  min-height: 120px;
  max-height: 300px;
}
```

---

## 📋 States e Feedback

### **Error Message**

```css
.error {
  color: var(--danger-color);
  font-weight: 600;
  padding: 1rem;
  background: rgba(239, 68, 68, 0.1);
  border-left: 4px solid var(--danger-color);
  border-radius: 4px;
  margin: 1rem 0;
  animation: slideIn 0.3s ease;
}
```

### **Success Message**

```css
.success {
  color: var(--success-color);
  font-weight: 600;
  padding: 1rem;
  background: rgba(34, 197, 94, 0.1);
  border-left: 4px solid var(--success-color);
  border-radius: 4px;
  margin: 1rem 0;
  animation: slideIn 0.3s ease;
}
```

### **Loading Spinner**

```css
.loading {
  display: inline-block;
  width: 1rem;
  height: 1rem;
  border: 2px solid rgba(79, 70, 229, 0.2);
  border-top-color: var(--primary-color);
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
}
```

---

## 🎬 Animações

### **Spin Animation**

```css
@keyframes spin {
  to { 
    transform: rotate(360deg); 
  }
}
```

### **SlideIn Animation**

```css
@keyframes slideIn {
  from {
    opacity: 0;
    transform: translateX(-20px);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}
```

---

## 📱 Responsividade

### **Desktop (1200px+)**

```css
/* Desktop defaults */
.container { padding: 2.5rem 1.5rem; }
.grid { grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); }
```

### **Tablet (768px - 1199px)**

```css
@media (max-width: 768px) {
  .container {
    padding: 1.5rem 1rem;
  }

  .container h2 {
    font-size: 1.5rem;
    margin-bottom: 1.5rem;
  }

  .navbar {
    padding: 1rem;
    gap: 1rem;
  }

  .note-form {
    padding: 1.5rem;
  }

  .grid {
    grid-template-columns: 1fr;
    gap: 1rem;
  }

  .btn {
    padding: 0.65rem 1.25rem;
    font-size: 0.9rem;
  }
}
```

### **Mobile (< 480px)**

```css
@media (max-width: 480px) {
  .container {
    padding: 1rem;
  }

  .navbar {
    flex-direction: column;
    text-align: center;
  }

  .navbar h1 {
    width: 100%;
    font-size: 1.35rem;
  }

  .note-form {
    padding: 1rem;
  }

  .btn-group {
    flex-direction: column;
    gap: 0.5rem;
  }

  .btn {
    width: 100%;
    justify-content: center;
  }
}
```

---

## 🎨 Customização

### **Como Mudar a Paleta de Cores**

1. Abra `src/index.css`
2. Locate `:root { ... }` na linha 1
3. Mude as variáveis:

```css
:root {
  --primary-color: #seu-roxo-novo;
  --danger-color: #seu-vermelho-novo;
  --success-color: #seu-verde-novo;
  /* ... etc ... */
}
```

### **Como Mudar o Fundo**

1. Localize `body::before { ... }`
2. Mude a URL:

```css
background-image: url('https://seu-url-imagem.jpg');
```

### **Como Ajustar Espaçamento**

Procure por valores em `rem`:
- `1rem` = 16px (padrão)
- `0.75rem` = 12px (menor)
- `2rem` = 32px (maior)

---

## ✨ Dicas de Uso

1. **Sempre use as CSS variables** em vez de cores hardcoded
2. **Respeite o sistema de espaçamento** para consistência
3. **Mantenha a transição 0.3s** para efeitos suaves
4. **Use flexbox/grid** para layouts responsivos
5. **Teste em múltiplos dispositivos** antes de deploy

---

**Referência CSS Completa! 🎨**
