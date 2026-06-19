import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { documentAPI } from '../services/api';
import './MainPage.css';

function MainPage() {
  const navigate = useNavigate();
  const [documents, setDocuments] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    fetchDocuments();
  }, []);

  const fetchDocuments = async () => {
    try {
      setLoading(true);
      const response = await documentAPI.getAll();
      setDocuments(response.data.문서 || []);
    } catch (err) {
      setError('문서 목록을 불러올 수 없습니다');
    } finally {
      setLoading(false);
    }
  };

  const handleDelete = async (docId) => {
    if (window.confirm('이 문서를 삭제하시겠습니까?')) {
      try {
        await documentAPI.delete(docId);
        setDocuments(documents.filter((doc) => doc.id !== docId));
      } catch (err) {
        setError('문서 삭제 중 오류가 발생했습니다');
      }
    }
  };

  const handleAnalyze = (docId) => {
    navigate(`/분석결과/${docId}`);
  };

  return (
    <div className="main-page">
      <div className="main-header">
        <h1>📄 내 문서</h1>
        <button className="primary-btn" onClick={() => navigate('/문서입력')}>
          새 문서 추가
        </button>
      </div>

      {error && <div className="error-message">{error}</div>}

      {loading ? (
        <div className="loading">로딩 중...</div>
      ) : documents.length === 0 ? (
        <div className="empty-state">
          <p>아직 문서가 없습니다</p>
          <button
            className="primary-btn"
            onClick={() => navigate('/문서입력')}
          >
            첫 번째 문서 추가하기
          </button>
        </div>
      ) : (
        <div className="documents-grid">
          {documents.map((doc) => (
            <div key={doc.id} className="document-card">
              <div className="document-header">
                <h3>{doc.title}</h3>
                <span className={`status status-${doc.status}`}>{doc.status}</span>
              </div>

              <p className="document-content">{doc.content}</p>

              <div className="document-meta">
                <span className="date">{new Date(doc.created_at).toLocaleDateString('ko-KR')}</span>
              </div>

              <div className="document-actions">
                <button
                  className="action-btn analyze-btn"
                  onClick={() => handleAnalyze(doc.id)}
                >
                  분석하기
                </button>
                <button
                  className="action-btn delete-btn"
                  onClick={() => handleDelete(doc.id)}
                >
                  삭제
                </button>
              </div>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

export default MainPage;