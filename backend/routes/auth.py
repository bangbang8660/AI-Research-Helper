"""
인증 관련 API 라우트
"""
from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, create_refresh_token, jwt_required, get_jwt_identity
from app import db
from models import User

auth_bp = Blueprint('auth', __name__)

@auth_bp.route('/회원가입', methods=['POST'])
def signup():
    """
    사용자 회원가입
    요청: { "email": "...", "password": "...", "username": "..." }
    """
    data = request.get_json()
    
    # 입력값 검증
    if not data or not data.get('email') or not data.get('password') or not data.get('username'):
        return {'오류': '이메일, 비밀번호, 사용자명이 필요합니다'}, 400
    
    # 이미 존재하는 이메일 확인
    if User.query.filter_by(email=data['email']).first():
        return {'오류': '이미 가입된 이메일입니다'}, 409
    
    # 새 사용자 생성
    user = User(
        email=data['email'],
        username=data['username']
    )
    user.set_password(data['password'])
    
    try:
        db.session.add(user)
        db.session.commit()
        return {'메시지': '회원가입이 완료되었습니다', 'user': user.to_dict()}, 201
    except Exception as e:
        db.session.rollback()
        return {'오류': '회원가입 중 오류가 발생했습니다'}, 500

@auth_bp.route('/로그인', methods=['POST'])
def login():
    """
    사용자 로그인
    요청: { "email": "...", "password": "..." }
    응답: { "access_token": "...", "refresh_token": "..." }
    """
    data = request.get_json()
    
    # 입력값 검증
    if not data or not data.get('email') or not data.get('password'):
        return {'오류': '이메일과 비밀번호가 필요합니다'}, 400
    
    # 사용자 조회
    user = User.query.filter_by(email=data['email']).first()
    
    if not user or not user.check_password(data['password']):
        return {'오류': '이메일 또는 비밀번호가 올바르지 않습니다'}, 401
    
    # JWT 토큰 생성
    access_token = create_access_token(identity=user.id)
    refresh_token = create_refresh_token(identity=user.id)
    
    return {
        '메시지': '로그인이 완료되었습니다',
        'access_token': access_token,
        'refresh_token': refresh_token,
        'user': user.to_dict()
    }, 200

@auth_bp.route('/프로필', methods=['GET'])
@jwt_required()
def get_profile():
    """
    현재 사용자 프로필 조회
    """
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    
    if not user:
        return {'오류': '사용자를 찾을 수 없습니다'}, 404
    
    return {'user': user.to_dict()}, 200

@auth_bp.route('/토큰-갱신', methods=['POST'])
@jwt_required(refresh=True)
def refresh_token():
    """
    액세스 토큰 갱신
    """
    user_id = get_jwt_identity()
    access_token = create_access_token(identity=user_id)
    return {'access_token': access_token}, 200