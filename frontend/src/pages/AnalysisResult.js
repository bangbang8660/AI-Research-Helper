import React, { useState, useEffect } from 'react';
import { useParams, useNavigate } from 'react-router-dom';
import { documentAPI, analysisAPI } from '../services/api';
import './AnalysisResult.css';

function AnalysisResult() {
  const { documentId } = useParams();
  const navigate = useNavigate();
  const [document, setDocument] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(true);
  const [analyzing, setAnalyzing] = useState(false);
  const [error, setError] = useState('');

  useEffect(() => {
    loadData();
  }, [documentId]);

  const loadData = async () => {
    try {
      setLoading(true);
      
      // 문서 불러오기
      const docResponse = await documentAPI.get(documentId);
      setDocument(docResponse.data.document);

      // 분석 결과 불러오기
      try {
        const resultResponse = await analysisAPI.getResult(documentId);
        setResult(resultResponse.data.result);
      } catch (err) {
        if (err.response?.status === 404) {
          // 분석 결과가 없는 경우 자동 분석
          await performAnalysis();
        }
      }
    } catch (err) {
      setError('데이터를 불러올 수 없습니다');
    } finally {
      setLoading(false);
    }
  };

  const performAnalysis = async () => {
    try {
      setAnalyzing(true);
      const response = await analysisAPI.analyze(documentId);
      setResult(response.data.result);
      
      // 문서 상태 업데이트
      const updatedDoc = await documentAPI.get(documentId);
      setDocument(updatedDoc.data.document);
    } catch (err) {
      setError(
        err.response?.data?.오류 || '분석 중 오류가 발생했습니다'
      );
    } finally {
      setAnalyzing(false);
    }
  };

  const handleDownload = () => {
    if (!result) return;

    const content = `
AI 기반 연구 보조 서비스 - 분석 결과
======================================

제목: ${document.title}

[요약]
${result.summary}

[핵심 키워드]
${result.keywords.join(', ')}

[핵심 내용]
${result.key_points.map((point, idx) => `${idx + 1}. ${point}`).join('\n')}

생성 시간: ${new Date(result.created_at).toLocaleString('ko-KR')}
    `.trim();

    const element = document.createElement('a');
    element.setAttribute(
      'href',
      'data:text/plain;charset=utf-8,' + encodeURIComponent(content)
    );
    element.setAttribute('download', `${document.title}_분석결과.txt`);
    element.style.display = 'none';
    document.body.appendChild(element);
    element.click();
    document.body.removeChild(element);
  };

  if (loading) {
    return <div className="loading">로딩 중...</div>;
  }

  if (!document) {
    return <div className="error-message">문서를 찾을 수 없습니다</div>;
  }

  return (
    <div className="analysis-result-page">
      <div className="result-container">
        <div className="back-button">
          <button onClick={() => navigate('/')}>← 목록으로 돌아가기</button>
        </div>

        <div className="document-info">
          <h1>{document.title}</h1>
          <span className={`status status-${document.status}`}>
            {document.status}
          </span>
        </div>

        {error && <div className="error-message">{error}</div>}

        {analyzing ? (
          <div className="analyzing">
            <div className="spinner"></div>
            <p>문서를 분석하고 있습니다...</p>
          </div>
        ) : result ? (
          <div className="result-content">
            <div className="result-section summary-section">
              <h2>📋 요약</h2>
              <p className="summary-text">{result.summary}</p>
            </div>

            <div className="result-section keywords-section">
              <h2>🏷️ 핵심 키워드</h2>
              <div className="keywords">
                {result.keywords.map((keyword, idx) => (
                  <span key={idx} className="keyword-badge">
                    {keyword}
                  </span>
                ))}
              </div>
            </div>

            <div className="result-section keypoints-section">
              <h2>⭐ 핵심 내용</h2>
              <ol className="key-points">
                {result.key_points.map((point, idx) => (
                  <li key={idx}>{point}</li>
                ))}
              </ol>
            </div>

            <div className="result-actions">
              <button className="action-btn" onClick={handleDownload}>
                📥 결과 저장
              </button>
              <button
                className="action-btn secondary"
                onClick={() => navigate('/')}
              >
                목록으로
              </button>
            </div>
          </div>
        ) : (
          <div className="no-result">
            <p>분석 결과가 없습니다</p>
            <button className="analyze-btn" onClick={performAnalysis}>
              지금 분석하기
            </button>
          </div>
        )}

        <div className="original-content">
          <h3>📄 원본 내용</h3>
          <div className="content-box">
            {document.content}
          </div>
        </div>
      </div>
    </div>
  );
}

export default AnalysisResult;