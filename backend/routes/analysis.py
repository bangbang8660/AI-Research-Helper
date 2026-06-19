"""
AI 분석 관련 API 라우트
"""
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from models import Document, AnalysisResult
from services.ai_analyzer import analyze_document

analysis_bp = Blueprint('analysis', __name__)

@analysis_bp.route('/분석', methods=['POST'])
@jwt_required()
def analyze():
    """
    문서 분석 요청
    요청: { "document_id": 123 }
    응답: { "summary": "...", "keywords": [...], "key_points": [...] }
    """
    user_id = get_jwt_identity()
    data = request.get_json()
    
    # 입력값 검증
    if not data or not data.get('document_id'):
        return {'오류': '문서 ID가 필요합니다'}, 400
    
    # 문서 조회
    document = Document.query.filter_by(id=data['document_id'], user_id=user_id).first()
    
    if not document:
        return {'오류': '문서를 찾을 수 없습니다'}, 404
    
    # 상태 업데이트
    document.status = '분석중'
    db.session.commit()
    
    try:
        # AI 분석 수행
        analysis_result = analyze_document(document.content)
        
        # 기존 분석 결과가 있으면 삭제
        if document.analysis_result:
            db.session.delete(document.analysis_result)
        
        # 새 분석 결과 저장
        result = AnalysisResult(
            document_id=document.id,
            summary=analysis_result['요약'],
            keywords=analysis_result['키워드'],
            key_points=analysis_result['핵심내용']
        )
        
        document.status = '분석완료'
        db.session.add(result)
        db.session.commit()
        
        return {
            '메시지': '분석이 완료되었습니다',
            'result': result.to_dict()
        }, 200
        
    except Exception as e:
        document.status = '입력완료'
        db.session.commit()
        return {'오류': f'분석 중 오류가 발생했습니다: {str(e)}'}, 500

@analysis_bp.route('/결과/<int:doc_id>', methods=['GET'])
@jwt_required()
def get_analysis_result(doc_id):
    """
    분석 결과 조회
    """
    user_id = get_jwt_identity()
    document = Document.query.filter_by(id=doc_id, user_id=user_id).first()
    
    if not document:
        return {'오류': '문서를 찾을 수 없습니다'}, 404
    
    if not document.analysis_result:
        return {'오류': '분석 결과가 없습니다'}, 404
    
    return {'result': document.analysis_result.to_dict()}, 200