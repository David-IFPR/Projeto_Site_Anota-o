import React, { useContext } from 'react';
import AuthContext from '../context/AuthContext';

const Navbar = ({ toggleDarkMode, isDarkMode }) => {
  const { user, logout } = useContext(AuthContext);

  return (
    <nav className="navbar">
      <h1>📝 Notes App</h1>
      <div>
        {user && (
          <span style={{ 
            fontSize: '0.95rem',
            fontWeight: 500,
            paddingRight: '0.5rem',
            borderRight: '2px solid rgba(255, 255, 255, 0.2)',
            marginRight: '1rem'
          }}>
            👤 {user.username}
          </span>
        )}
        <button 
          onClick={toggleDarkMode} 
          className="btn"
          title={isDarkMode ? 'Ativar Modo Claro' : 'Ativar Modo Escuro'}
          style={{ 
            padding: '0.65rem 1.25rem',
            fontSize: '0.9rem'
          }}
        >
          {isDarkMode ? '☀️ Claro' : '🌙 Escuro'}
        </button>
        {user && (
          <button 
            onClick={logout} 
            className="btn btn-danger"
            style={{ 
              padding: '0.65rem 1.25rem',
              fontSize: '0.9rem'
            }}
          >
            🚪 Sair
          </button>
        )}
      </div>
    </nav>
  );
};

export default Navbar;