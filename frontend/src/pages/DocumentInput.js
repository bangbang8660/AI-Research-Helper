import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { documentAPI } from '../services/api';
import './DocumentInput.css';

function DocumentInput() {
  const navigate = useNavigate();
  const [formData, setFormData] = useState({
    title: '',
    content: '',
    inputType: 'text', // 'text' 또는 'file'
  });
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: value,
    }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');

    // 입력값 검증
    if (!formData.title || !formData.content) {
      setError('제목과 내용을 모두 입력해주세요');
      return;
    }

    setLoading(true);

    try {
      const response = await documentAPI.create(
        formData.title,
        formData.content,
        formData.inputType
      );

      // 생성 후 분석 페이지로 이동
      navigate(`/분석결과/${response.data.document.id}`);
    } catch (err) {
      setError(
        err.response?.data?.오류 || '문서 생성 중 오류가 발생했습니다'
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="document-input-page">
      <div className="input-container">
        <h1>📝 문서 입력</h1>
        <p className="subtitle">분석할 문서를 입력해주세요</p>

        {error && <div className="error-message">{error}</div>}

        <form onSubmit={handleSubmit} className="document-form">
          <div className="form-group">
            <label htmlFor="title">문서 제목</label>
            <input
              type="text"
              id="title"
              name="title"
              value={formData.title}
              onChange={handleChange}
              placeholder="문서의 제목을 입력해주세요"
              maxLength="200"
            />
            <span className="char-count">{formData.title.length}/200</span>
          </div>

          <div className="form-group">
            <label htmlFor="content">문서 내용</label>
            <textarea
              id="content"
              name="content"
              value={formData.content}
              onChange={handleChange}
              placeholder="분석할 문서 내용을 입력해주세요"
              rows="15"
              maxLength="10000"
            />
            <span className="char-count">{formData.content.length}/10,000</span>
          </div>

          <div className="form-actions">
            <button
              type="button"
              className="cancel-btn"
              onClick={() => navigate('/')}
              disabled={loading}
            >
              취소
            </button>
            <button
              type="submit"
              className="submit-btn"
              disabled={loading}
            >
              {loading ? '분석 중...' : '분석하기'}
            </button>
          </div>
        </form>

        <div className="info-box">
          <h3>💡 팁</h3>
          <ul>
            <li>최대 10,000자까지 입력할 수 있습니다</li>
            <li>명확한 제목을 입력하면 분석 결과를 더 잘 이해할 수 있습니다</li>
            <li>개행을 포함한 긴 문서도 분석 가능합니다</li>
          </ul>
        </div>
      </div>
    </div>
  );
}

export default DocumentInput;