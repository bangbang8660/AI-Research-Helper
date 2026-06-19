# AI Research Helper - API 문서

## 개요

AI Research Helper의 REST API 문서입니다. 모든 API는 JSON 형식의 요청/응답을 사용합니다.

## 기본 설정

- **Base URL**: `http://localhost:5000/api`
- **Content-Type**: `application/json`
- **인증**: JWT 토큰 (Authorization 헤더)

## 인증 API

### 회원가입
```
POST /auth/회원가입
```

**요청 본문**:
```json
{
  "email": "user@example.com",
  "password": "password123",
  "username": "홍길동"
}
```

**응답** (201):
```json
{
  "메시지": "회원가입이 완료되었습니다",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "username": "홍길동",
    "created_at": "2024-01-01T00:00:00",
    "updated_at": "2024-01-01T00:00:00"
  }
}
```

### 로그인
```
POST /auth/로그인
```

**요청 본문**:
```json
{
  "email": "user@example.com",
  "password": "password123"
}
```

**응답** (200):
```json
{
  "메시지": "로그인이 완료되었습니다",
  "access_token": "eyJhbGc...",
  "refresh_token": "eyJhbGc...",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "username": "홍길동",
    "created_at": "2024-01-01T00:00:00",
    "updated_at": "2024-01-01T00:00:00"
  }
}
```

### 프로필 조회
```
GET /auth/프로필
Authorization: Bearer {access_token}
```

**응답** (200):
```json
{
  "user": {
    "id": 1,
    "email": "user@example.com",
    "username": "홍길동",
    "created_at": "2024-01-01T00:00:00",
    "updated_at": "2024-01-01T00:00:00"
  }
}
```

## 문서 API

### 문서 생성
```
POST /documents/생성
Authorization: Bearer {access_token}
```

**요청 본문**:
```json
{
  "title": "문서 제목",
  "content": "문서 내용...",
  "file_type": "text"
}
```

**응답** (201):
```json
{
  "메시지": "문서가 생성되었습니다",
  "document": {
    "id": 1,
    "user_id": 1,
    "title": "문서 제목",
    "content": "문서 내용...",
    "file_type": "text",
    "status": "입력완료",
    "created_at": "2024-01-01T00:00:00",
    "updated_at": "2024-01-01T00:00:00"
  }
}
```

### 문서 목록 조회
```
GET /documents/목록
Authorization: Bearer {access_token}
```

**응답** (200):
```json
{
  "문서개수": 5,
  "문서": [
    {
      "id": 1,
      "user_id": 1,
      "title": "첫 번째 문서",
      "content": "내용...",
      "file_type": "text",
      "status": "분석완료",
      "created_at": "2024-01-01T00:00:00",
      "updated_at": "2024-01-01T00:00:00"
    }
  ]
}
```

### 특정 문서 조회
```
GET /documents/{document_id}
Authorization: Bearer {access_token}
```

**응답** (200):
```json
{
  "document": {
    "id": 1,
    "user_id": 1,
    "title": "문서 제목",
    "content": "문서 내용...",
    "file_type": "text",
    "status": "분석완료",
    "created_at": "2024-01-01T00:00:00",
    "updated_at": "2024-01-01T00:00:00"
  }
}
```

### 문서 삭제
```
DELETE /documents/{document_id}
Authorization: Bearer {access_token}
```

**응답** (200):
```json
{
  "메시지": "문서가 삭제되었습니다"
}
```

## 분석 API

### 문서 분석
```
POST /analysis/분석
Authorization: Bearer {access_token}
```

**요청 본문**:
```json
{
  "document_id": 1
}
```

**응답** (200):
```json
{
  "메시지": "분석이 완료되었습니다",
  "result": {
    "id": 1,
    "document_id": 1,
    "summary": "문서 요약...",
    "keywords": ["키워드1", "키워드2", "키워드3"],
    "key_points": ["핵심내용1", "핵심내용2", "핵심내용3"],
    "created_at": "2024-01-01T00:00:00"
  }
}
```

### 분석 결과 조회
```
GET /analysis/결과/{document_id}
Authorization: Bearer {access_token}
```

**응답** (200):
```json
{
  "result": {
    "id": 1,
    "document_id": 1,
    "summary": "문서 요약...",
    "keywords": ["키워드1", "키워드2", "키워드3"],
    "key_points": ["핵심내용1", "핵심내용2", "핵심내용3"],
    "created_at": "2024-01-01T00:00:00"
  }
}
```

## 에러 처리

### 에러 응답 형식
```json
{
  "오류": "에러 메시지"
}
```

### 일반적인 에러

| 상태 코드 | 설명 |
|----------|------|
| 400 | 잘못된 요청 |
| 401 | 인증 필요 |
| 404 | 리소스 없음 |
| 409 | 충돌 (예: 이미 가입된 이메일) |
| 500 | 서버 오류 |

## 토큰 갱신

```
POST /auth/토큰-갱신
Authorization: Bearer {refresh_token}
```

**응답** (200):
```json
{
  "access_token": "eyJhbGc..."
}
```