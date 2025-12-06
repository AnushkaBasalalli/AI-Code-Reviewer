import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const reviewCode = async (code, language) => {
  try {
    const response = await api.post('/api/review/', {
      code,
      language,
    });
    return response.data;
  } catch (error) {
    if (error.response) {
      throw new Error(error.response.data.detail || 'Error reviewing code');
    } else if (error.request) {
      throw new Error('Unable to connect to the server. Please check if the backend is running.');
    } else {
      throw new Error(error.message || 'An unexpected error occurred');
    }
  }
};

export const healthCheck = async () => {
  try {
    const response = await api.get('/api/review/health');
    return response.data;
  } catch (error) {
    throw new Error('Backend service is unavailable');
  }
};

