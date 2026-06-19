import axios from 'axios';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:5000/api';

// API 인스턴스 생성
const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// 요청 인터셉터 - 토큰 추가
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// 응답 인터셉터 - 에러 처리
api.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('access_token');
      localStorage.removeItem('user');
      window.location.href = '/로그인';
    }
    return Promise.reject(error);
  }
);

// 인증 API
export const authAPI = {
  signup: (email, password, username) =>
    api.post('/auth/회원가입', { email, password, username }),
  
  login: (email, password) =>
    api.post('/auth/로그인', { email, password }),
  
  getProfile: () =>
    api.get('/auth/프로필'),
};

// 문서 API
export const documentAPI = {
  create: (title, content, fileType = 'text') =>
    api.post('/documents/생성', { title, content, file_type: fileType }),
  
  getAll: () =>
    api.get('/documents/목록'),
  
  get: (docId) =>
    api.get(`/documents/${docId}`),
  
  delete: (docId) =>
    api.delete(`/documents/${docId}`),
};

// 분석 API
export const analysisAPI = {
  analyze: (documentId) =>
    api.post('/analysis/분석', { document_id: documentId }),
  
  getResult: (documentId) =>
    api.get(`/analysis/결과/${documentId}`),
};

export default api;