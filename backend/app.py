"""
AI 기반 연구 보조 서비스 - 메인 백엔드 앱
"""
from flask import Flask
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
from config import Config

# Flask 앱 초기화
app = Flask(__name__)
app.config.from_object(Config)

# 확장 프로그램 초기화
db = SQLAlchemy(app)
jwt = JWTManager(app)
CORS(app)

# 블루프린트 등록
from routes.auth import auth_bp
from routes.documents import documents_bp
from routes.analysis import analysis_bp

app.register_blueprint(auth_bp, url_prefix='/api/auth')
app.register_blueprint(documents_bp, url_prefix='/api/documents')
app.register_blueprint(analysis_bp, url_prefix='/api/analysis')

@app.route('/api/health', methods=['GET'])
def health_check():
    """헬스 체크 엔드포인트"""
    return {'status': '정상 작동 중입니다'}, 200

@app.errorhandler(404)
def not_found(error):
    """404 에러 처리"""
    return {'오류': '요청한 리소스를 찾을 수 없습니다'}, 404

@app.errorhandler(500)
def server_error(error):
    """500 에러 처리"""
    return {'오류': '서버 내부 오류가 발생했습니다'}, 500

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)