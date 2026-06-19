"""
문서 관련 API 라우트
"""
from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from models import Document, User

documents_bp = Blueprint('documents', __name__)

@documents_bp.route('/생성', methods=['POST'])
@jwt_required()
def create_document():
    """
    새 문서 생성
    요청: { "title": "...", "content": "..." }
    """
    user_id = get_jwt_identity()
    data = request.get_json()
    
    # 입력값 검증
    if not data or not data.get('title') or not data.get('content'):
        return {'오류': '제목과 내용이 필요합니다'}, 400
    
    # 새 문서 생성
    document = Document(
        user_id=user_id,
        title=data['title'],
        content=data['content'],
        file_type=data.get('file_type', 'text')
    )
    
    try:
        db.session.add(document)
        db.session.commit()
        return {'메시지': '문서가 생성되었습니다', 'document': document.to_dict()}, 201
    except Exception as e:
        db.session.rollback()
        return {'오류': '문서 생성 중 오류가 발생했습니다'}, 500

@documents_bp.route('/목록', methods=['GET'])
@jwt_required()
def get_documents():
    """
    사용자의 모든 문서 조회
    """
    user_id = get_jwt_identity()
    documents = Document.query.filter_by(user_id=user_id).order_by(Document.created_at.desc()).all()
    
    return {
        '문서개수': len(documents),
        '문서': [doc.to_dict() for doc in documents]
    }, 200

@documents_bp.route('/<int:doc_id>', methods=['GET'])
@jwt_required()
def get_document(doc_id):
    """
    특정 문서 조회
    """
    user_id = get_jwt_identity()
    document = Document.query.filter_by(id=doc_id, user_id=user_id).first()
    
    if not document:
        return {'오류': '문서를 찾을 수 없습니다'}, 404
    
    return {'document': document.to_dict()}, 200

@documents_bp.route('/<int:doc_id>', methods=['DELETE'])
@jwt_required()
def delete_document(doc_id):
    """
    문서 삭제
    """
    user_id = get_jwt_identity()
    document = Document.query.filter_by(id=doc_id, user_id=user_id).first()
    
    if not document:
        return {'오류': '문서를 찾을 수 없습니다'}, 404
    
    try:
        db.session.delete(document)
        db.session.commit()
        return {'메시지': '문서가 삭제되었습니다'}, 200
    except Exception as e:
        db.session.rollback()
        return {'오류': '문서 삭제 중 오류가 발생했습니다'}, 500