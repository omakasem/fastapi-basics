# FastAPI 기초 학습

오마카쌤(Omakasem) 커리큘럼을 위한 FastAPI 데모 프로젝트입니다.

## 커리큘럼 구조

### Epic 0: 개발 환경 설정

- **환경 구축**: Python 가상환경 생성 및 패키지 설치
- **IDE 설정**: VSCode 또는 PyCharm 개발 환경 구성

### Epic 1: FastAPI 기초

- **Hello World API**: 첫 번째 API 엔드포인트 만들기
- **경로 매개변수**: URL 경로에서 동적 값 처리하기

### Epic 2: 데이터 검증

- **Pydantic 모델**: 데이터 구조 정의하기
- **요청 본문 검증**: POST 요청 데이터 검증하기

## 시작하기

### 1. 패키지 설치

```bash
pip install -r requirements.txt
```

### 2. 서버 실행

```bash
uvicorn main:app --reload
```

### 3. API 문서 확인

서버 실행 후 브라우저에서 확인:

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API 엔드포인트

| 메서드 | 경로               | 설명                             |
| ------ | ------------------ | -------------------------------- |
| GET    | `/`                | Hello World 메시지 반환          |
| GET    | `/items/{item_id}` | 특정 아이템 조회 (경로 매개변수) |
| POST   | `/items`           | 새 아이템 생성 (Pydantic 검증)   |

## 예제 요청

### Hello World

```bash
curl http://localhost:8000/
```

### 아이템 조회

```bash
curl http://localhost:8000/items/42
```

### 아이템 생성

```bash
curl -X POST http://localhost:8000/items \
  -H "Content-Type: application/json" \
  -d '{"name": "노트북", "price": 1500000, "is_available": true}'
```

## 라이선스

MIT License
