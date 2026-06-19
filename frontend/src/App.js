import React, { useState, useEffect } from 'react';
import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import './App.css';
import SignUp from './pages/SignUp';
import Login from './pages/Login';
import MainPage from './pages/MainPage';
import DocumentInput from './pages/DocumentInput';
import AnalysisResult from './pages/AnalysisResult';

function App() {
  const [isLoggedIn, setIsLoggedIn] = useState(false);
  const [user, setUser] = useState(null);

  useEffect(() => {
    // 로컬 스토리지에서 토큰 확인
    const token = localStorage.getItem('access_token');
    const userData = localStorage.getItem('user');
    
    if (token && userData) {
      setIsLoggedIn(true);
      setUser(JSON.parse(userData));
    }
  }, []);

  const handleLogout = () => {
    localStorage.removeItem('access_token');
    localStorage.removeItem('refresh_token');
    localStorage.removeItem('user');
    setIsLoggedIn(false);
    setUser(null);
  };

  return (
    <Router>
      <div className="App">
        <header className="header">
          <div className="container">
            <h1>🔬 AI Research Helper</h1>
            {isLoggedIn && (
              <div className="user-info">
                <span>{user?.username}님</span>
                <button onClick={handleLogout}>로그아웃</button>
              </div>
            )}
          </div>
        </header>

        <main className="main-content">
          <Routes>
            <Route path="/회원가입" element={<SignUp setIsLoggedIn={setIsLoggedIn} setUser={setUser} />} />
            <Route path="/로그인" element={<Login setIsLoggedIn={setIsLoggedIn} setUser={setUser} />} />
            <Route 
              path="/" 
              element={isLoggedIn ? <MainPage /> : <Navigate to="/로그인" />} 
            />
            <Route 
              path="/문서입력" 
              element={isLoggedIn ? <DocumentInput /> : <Navigate to="/로그인" />} 
            />
            <Route 
              path="/분석결과/:documentId" 
              element={isLoggedIn ? <AnalysisResult /> : <Navigate to="/로그인" />} 
            />
          </Routes>
        </main>

        <footer className="footer">
          <p>&copy; 2024 AI Research Helper - AI 기반 연구 보조 서비스</p>
        </footer>
      </div>
    </Router>
  );
}

export default App;