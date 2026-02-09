# API 분석 가이드

## 인증 방식 식별

### 세션 쿠키 방식
- 로그인 후 `Set-Cookie` 헤더에 `JSESSIONID`, `PHPSESSID`, `sessionid` 등이 있다
- 이후 요청의 `Cookie` 헤더에 자동 포함된다
- Python: `requests.Session()`으로 자동 관리 가능

### CSRF 토큰 방식
- 페이지 HTML에 `<input type="hidden" name="_token">` 등이 있다
- 또는 쿠키에 `csrftoken`, `XSRF-TOKEN` 등이 있다
- 또는 `<meta name="csrf-token">` 태그에 있다
- POST 요청 시 헤더(`X-CSRF-TOKEN`) 또는 body에 포함해야 한다
- Python: 페이지를 GET → 토큰 추출 → POST에 포함

### JWT / Bearer 토큰 방식
- 로그인 응답 body에 `access_token`, `token` 등이 있다
- 이후 요청의 `Authorization: Bearer {token}` 헤더에 포함된다
- 만료 시 `refresh_token`으로 갱신하는 엔드포인트가 있을 수 있다
- Python: 헤더에 수동 추가

## 요청 유형별 분석 포인트

### 이미지/파일 업로드
- Content-Type이 `multipart/form-data`인지 확인
- FormData의 필드명 확인 (예: `file`, `image`, `attachment`)
- 응답에서 파일 ID나 URL을 반환하는지 확인
- 이 ID가 이후 어떤 요청에 사용되는지 추적

### 리치 에디터 내용 전송
- HTML 형태로 전송되는지 (`<p>내용</p>`)
- JSON 형태로 전송되는지 (`{"content": "..."}`)
- 마크다운으로 전송되는지
- 에디터 전용 포맷인지 (Draft.js의 ContentState 등)

### 문제/선지(퀴즈) 등록
- 문제와 선지가 한 번에 전송되는지, 따로 전송되는지
- 선지의 데이터 구조 (배열, 개별 필드)
- 정답 표시 방식 (정답 인덱스, 별도 필드)

## 요청 재현 테스트 기준
역공학한 API를 Python으로 재현할 수 있는지 판단:
- 모든 필수 헤더를 파악했는가
- Request body 구조를 정확히 파악했는가
- 동적 값(토큰, ID 등)의 출처를 파악했는가
- 요청 순서(의존 관계)를 파악했는가
