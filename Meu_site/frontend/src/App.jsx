import React, { useState, useContext } from 'react';
import { AuthProvider } from './context/AuthContext';
import { NotesProvider } from './context/NotesContext';
import Navbar from './components/Navbar';
import Login from './pages/Login';
import Register from './pages/Register';
import Dashboard from './pages/Dashboard';
import AuthContext from './context/AuthContext';

const AppContent = () => {
  const [currentPage, setCurrentPage] = useState('login');
  const [isDarkMode, setIsDarkMode] = useState(false);
  const { user } = useContext(AuthContext);

  const toggleDarkMode = () => {
    setIsDarkMode(!isDarkMode);
    document.body.classList.toggle('dark', !isDarkMode);
  };

  const handleSwitchToRegister = () => {
    setCurrentPage('register');
  };

  const handleSwitchToLogin = () => {
    setCurrentPage('login');
  };

  const renderPage = () => {
    if (!user) {
      if (currentPage === 'register') {
        return <Register onSwitchToLogin={handleSwitchToLogin} />;
      }
      return <Login onSwitchToRegister={handleSwitchToRegister} />;
    }
    return <Dashboard />;
  };

  return (
    <div className="app">
      <Navbar toggleDarkMode={toggleDarkMode} isDarkMode={isDarkMode} />
      {renderPage()}
    </div>
  );
};

function App() {
  return (
    <AuthProvider>
      <NotesProvider>
        <AppContent />
      </NotesProvider>
    </AuthProvider>
  );
}

export default App;