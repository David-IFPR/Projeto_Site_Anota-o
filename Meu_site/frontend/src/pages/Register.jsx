import React, { useState, useContext } from 'react';
import AuthContext from '../context/AuthContext';

const Register = ({ onSwitchToLogin }) => {
  const [username, setUsername] = useState('');
  const [password, setPassword] = useState('');
  const [email, setEmail] = useState('');
  const [success, setSuccess] = useState(false);
  const { register, loading, error } = useContext(AuthContext);

  const handleSubmit = async (e) => {
    e.preventDefault();
    const result = await register(username, password, email);
    if (result) {
      setSuccess(true);
      setTimeout(() => {
        onSwitchToLogin();
      }, 2000);
    }
  };

  return (
    <div style={{
      flex: 1,
      display: 'flex',
      alignItems: 'center',
      justifyContent: 'center',
      padding: '2rem'
    }}>
      <div style={{
        width: '100%',
        maxWidth: '400px',
      }}>
        <div style={{
          background: 'rgba(255, 255, 255, 0.95)',
          backdropFilter: 'blur(10px)',
          border: '1px solid rgba(255, 255, 255, 0.3)',
          borderRadius: '16px',
          padding: '2.5rem 2rem',
          boxShadow: '0 8px 32px rgba(0, 0, 0, 0.1)'
        }}>
          <h2 style={{
            textAlign: 'center',
            color: '#1e293b',
            marginBottom: '0.5rem',
            fontSize: '1.75rem',
            fontWeight: 700
          }}>
            📝 Registrar
          </h2>
          <p style={{
            textAlign: 'center',
            color: 'rgba(30, 41, 59, 0.6)',
            marginBottom: '1.5rem',
            fontSize: '0.9rem'
          }}>
            Crie uma conta para começar a usar Notes.
          </p>

          {success && (
            <div className="success" style={{ marginBottom: '1.5rem' }}>
              ✓ Conta criada com sucesso! Redirecionando para login...
            </div>
          )}

          {error && (
            <div className="error" style={{ marginBottom: '1.5rem' }}>
              ❌ {error}
            </div>
          )}

          <form onSubmit={handleSubmit}>
            <div className="form-group">
              <label htmlFor="username">Usuário</label>
              <input
                id="username"
                type="text"
                value={username}
                onChange={(e) => setUsername(e.target.value)}
                placeholder="Escolha um usuário"
                required
                disabled={loading || success}
              />
            </div>

            <div className="form-group">
              <label htmlFor="email">Email</label>
              <input
                id="email"
                type="email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                placeholder="Digite seu email"
                required
                disabled={loading || success}
              />
            </div>

            <div className="form-group">
              <label htmlFor="password">Senha</label>
              <input
                id="password"
                type="password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                placeholder="Crie uma senha forte"
                required
                disabled={loading || success}
              />
            </div>

            <button 
              type="submit" 
              className="btn btn-success"
              disabled={loading || success}
              style={{
                width: '100%',
                padding: '0.875rem',
                fontSize: '1rem',
                marginBottom: '1rem'
              }}
            >
              {loading ? '🔄 Criando conta...' : '✓ Registrar'}
            </button>
          </form>

          <div style={{
            borderTop: '1px solid rgba(30, 41, 59, 0.1)',
            paddingTop: '1.5rem',
            textAlign: 'center'
          }}>
            <p style={{
              color: 'rgba(30, 41, 59, 0.7)',
              fontSize: '0.9rem',
              margin: '0 0 0.75rem 0'
            }}>
              Já tem uma conta?
            </p>
            <button 
              onClick={onSwitchToLogin}
              disabled={loading || success}
              style={{
                background: 'linear-gradient(135deg, #667eea, #764ba2)',
                color: 'white',
                border: 'none',
                padding: '0.75rem 1.5rem',
                borderRadius: '8px',
                cursor: 'pointer',
                fontSize: '0.95rem',
                fontWeight: 600,
                transition: 'all 0.3s ease',
                boxShadow: '0 4px 12px rgba(102, 126, 234, 0.3)',
                fontFamily: 'inherit',
                opacity: loading || success ? 0.6 : 1
              }}
              onMouseEnter={(e) => {
                if (!loading && !success) {
                  e.target.style.transform = 'translateY(-2px)';
                  e.target.style.boxShadow = '0 8px 20px rgba(102, 126, 234, 0.4)';
                }
              }}
              onMouseLeave={(e) => {
                e.target.style.transform = 'translateY(0)';
                e.target.style.boxShadow = '0 4px 12px rgba(102, 126, 234, 0.3)';
              }}
            >
              🔐 Fazer Login
            </button>
          </div>
        </div>
      </div>
    </div>
  );
};

export default Register;