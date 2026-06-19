"""
분석 결과 모델
"""
from datetime import datetime
from app import db

class AnalysisResult(db.Model):
    """AI 분석 결과 모델"""
    
    __tablename__ = 'analysis_results'
    
    id = db.Column(db.Integer, primary_key=True)
    document_id = db.Column(db.Integer, db.ForeignKey('documents.id'), nullable=False, unique=True, index=True)
    summary = db.Column(db.Text, nullable=False)  # 요약 결과
    keywords = db.Column(db.JSON, nullable=False)  # 키워드 목록
    key_points = db.Column(db.JSON, nullable=True)  # 핵심 내용
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        """분석 결과를 딕셔너리로 변환"""
        return {
            'id': self.id,
            'document_id': self.document_id,
            'summary': self.summary,
            'keywords': self.keywords,
            'key_points': self.key_points,
            'created_at': self.created_at.isoformat()
        }
    
    def __repr__(self):
        return f'<AnalysisResult {self.document_id}>'