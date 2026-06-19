# AI 기반 연구 보조 서비스

사용자가 문서를 업로드하거나 텍스트를 입력하면 AI가 내용을 분석하여 핵심 내용을 정리하고 결과를 제공하는 연구 보조 서비스입니다.

## 📋 서비스 기능

1. **회원가입**: 이메일과 비밀번호로 계정 생성
2. **로그인**: 기존 사용자 로그인
3. **문서 입력**: 파일 업로드 또는 텍스트 직접 입력
4. **AI 문서 분석**: 핵심 내용과 키워드 추출
5. **결과 출력**: 분석 결과 표시 및 저장

## 🏗️ 프로젝트 구조

```
AI-Research-Helper/
├── frontend/                 # React 프론트엔드
│   ├── src/
│   │   ├── components/       # UI 컴포넌트
│   │   ├── pages/            # 페이지
│   │   ├── services/         # API 서비스
│   │   └── App.js
│   ├── public/
│   └── package.json
├── backend/                  # Python Flask 백엔드
│   ├── app.py                # 메인 앱
│   ├── config.py             # 설정
│   ├── routes/               # API 라우트
│   ├── models/               # 데이터베이스 모델
│   ├── services/             # 비즈니스 로직
│   ├── utils/                # 유틸리티
│   └── requirements.txt
├── docs/                     # 문서
├── .gitignore
└── README.md
```

## 🚀 시작하기

### 필수 요구사항

- Node.js 14+
- Python 3.8+
- PostgreSQL

### 프론트엔드 설정

```bash
cd frontend
npm install
npm start
```

### 백엔드 설정

```bash
cd backend
pip install -r requirements.txt
python app.py
```

## 📝 기대 효과

- 📚 문서 분석 시간 단축
- ⚡ 핵심 내용 빠른 파악
- 📊 자료 정리 과정 효율화
- 🎓 연구 및 학습 활동 지원

## 📄 라이선스

MIT License

## 👤 개발자

bangbang8660