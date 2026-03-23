/**
 * Detector de IP Local
 * Detecta o IP local da máquina para acesso em LAN
 */

// Detectar se está em desenvolvimento
const isDevelopment = import.meta.env.DEV;

// Obter o hostname/IP atual
const getCurrentHost = () => {
  if (typeof window !== 'undefined') {
    return window.location.hostname;
  }
  return 'localhost';
};

// Configurar URL base da API baseado no ambiente
export const getAPIBaseURL = () => {
  if (isDevelopment) {
    // Em desenvolvimento, usar localhost ou o IP atual
    const host = getCurrentHost();
    const port = 8000;
    return `http://${host}:${port}/api`;
  }
  // Em produção, usar a URL production
  return '/api';
};

export const API_BASE_URL = getAPIBaseURL();

// Função auxiliar para testar conectividade
export const testAPIConnection = async () => {
  try {
    const response = await fetch(`${API_BASE_URL}/`);
    return response.ok;
  } catch (error) {
    console.error('API connection test failed:', error);
    return false;
  }
};

// Função para obter informações da rede local
export const getLocalNetworkInfo = () => {
  return {
    hostname: window.location.hostname,
    port: window.location.port || '5173',
    apiHost: getCurrentHost(),
    apiPort: '8000'
  };
};