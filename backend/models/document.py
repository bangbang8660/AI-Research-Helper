"""
문서 모델
"""
from datetime import datetime
from app import db

class Document(db.Model):
    """문서 정보 모델"""
    
    __tablename__ = 'documents'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    file_path = db.Column(db.String(255), nullable=True)
    file_type = db.Column(db.String(50), nullable=True)  # txt, pdf, docx 등
    status = db.Column(db.String(50), default='입력완료')  # 입력완료, 분석중, 분석완료
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # 관계
    analysis_result = db.relationship('AnalysisResult', backref='document', lazy=True, cascade='all, delete-orphan', uselist=False)
    
    def to_dict(self):
        """문서 정보를 딕셔너리로 변환"""
        return {
            'id': self.id,
            'user_id': self.user_id,
            'title': self.title,
            'content': self.content[:100] + '...' if len(self.content) > 100 else self.content,
            'file_type': self.file_type,
            'status': self.status,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
    
    def __repr__(self):
        return f'<Document {self.title}>'