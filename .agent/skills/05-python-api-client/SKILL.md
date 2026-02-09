---
name: python-api-client
description: 역공학된 API 분석 결과를 바탕으로 Python requests 기반 API 클라이언트 코드를 생성한다. 사용자가 "Python 코드 작성", "API 클라이언트 만들기", "자동화 스크립트 작성"을 요청할 때 사용한다.
---

# Python API 클라이언트 생성 스킬

## 목표
`04-api-reverse-engineer` 스킬로 분석된 API 명세를 기반으로, 브라우저 없이 Python으로 직접 API를 호출하는 클라이언트 코드를 생성한다.

## 전제 조건
- `docs/api-endpoints.md`가 완성되어 있어야 한다
- 인증 방식, 엔드포인트, 요청 형식이 문서화되어 있어야 한다

## 지시사항

### 1단계: 설계 제안
코드를 작성하기 전에 다음을 먼저 제안한다:
- 클래스/함수 구조 설계
- 각 함수의 이름과 역할
- 에러 처리 전략
- 설정값 관리 방식 (config.yaml / .env)

→ "이 구조로 코드를 작성할까요?"로 승인을 받는다

### 2단계: 코드 작성
`references/client-patterns.md`와 `examples/example-client.py`를 참고하여:
- `src/auth.py`: 로그인 및 세션/토큰 관리
- `src/api_client.py`: 핵심 API 호출 함수들
- `src/uploader.py`: 파일 업로드 전용 함수
- `config/config.yaml`: 설정 파일 템플릿

각 파일을 하나씩 작성하며, 매 파일 작성 후 내용을 보여주고 승인을 받는다.

### 3단계: 단일 테스트
- 작성한 코드로 API를 1회 호출하는 테스트 스크립트(`scripts/test_api.py`)를 생성한다
- 테스트 실행 전에 "테스트를 실행할까요?"로 확인한다
- 결과를 보고하고 수정이 필요하면 제안한다

## 코드 품질 규칙
- requests.Session()을 사용하여 쿠키 자동 관리
- 모든 URL은 config에서 읽어오기 (하드코딩 금지)
- 비밀번호/토큰은 .env 파일에서 읽어오기
- 각 함수에 독스트링 작성
- 실패 시 재시도 로직 포함 (최대 3회, 지수 백오프)
- 응답 상태 코드 확인 및 에러 로깅
