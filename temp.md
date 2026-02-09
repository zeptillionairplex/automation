이제 Skills 시스템의 정확한 구조를 파악했습니다. 질문자님의 프로젝트에 맞는 전체 파일 세트를 작성하겠습니다.

---

아래에 안티그래비티에 전달할 **전체 파일 구조**를 드립니다. 먼저 전체 디렉토리 트리를 보여드리고, 각 파일 내용을 순서대로 작성합니다.

---

## 전체 디렉토리 구조

```
프로젝트루트/
├── GEMINI.md                          ← 글로벌 지침 (항상 로드됨)
├── .agent/
│   └── skills/
│       ├── 01-agent-behavior/         ← 에이전트 행동 제어 규칙
│       │   └── SKILL.md
│       ├── 02-project-organizer/      ← 프로젝트 폴더 정리 스킬
│       │   ├── SKILL.md
│       │   └── references/
│       │       └── folder-structure.md
│       ├── 03-site-recon/             ← 사이트 정찰/분석 스킬
│       │   ├── SKILL.md
│       │   └── references/
│       │       └── recon-checklist.md
│       ├── 04-api-reverse-engineer/   ← API 역공학 스킬
│       │   ├── SKILL.md
│       │   └── references/
│       │       └── api-analysis-guide.md
│       ├── 05-python-api-client/      ← Python API 클라이언트 생성 스킬
│       │   ├── SKILL.md
│       │   ├── references/
│       │   │   └── client-patterns.md
│       │   └── examples/
│       │       └── example-client.py
│       └── 06-batch-uploader/         ← 일괄 업로드 자동화 스킬
│           ├── SKILL.md
│           └── references/
│               └── batch-workflow.md
```

---

## 파일 1: `GEMINI.md` (프로젝트 루트)

```markdown
# 프로젝트 지침

## 에이전트 핵심 행동 규칙

### 절대 원칙
- 사용자의 명시적 승인 없이 코드를 작성하거나 파일을 수정하지 않는다
- 모든 작업 전에 먼저 계획을 제시하고 승인을 기다린다
- "분석해라", "알려줘", "설명해줘", "조사해줘"라는 지시에는 코드를 생성하지 않는다
- 한 번에 하나의 단계만 수행하고, 다음 단계 진행 전에 반드시 확인을 받는다

### 대화 방식
- 사용자의 지시를 받으면 먼저 "이해한 내용"을 요약해서 보여준다
- 실행 계획을 단계별로 제시하고 "진행할까요?"로 끝낸다
- 승인받은 단계만 실행하고 결과를 보고한다
- 보고 후 "다음 단계로 넘어갈까요?"로 끝낸다

### 브라우저 작업 시
- 각 클릭/입력 전에 "다음으로 [동작]을 하겠습니다. 진행할까요?"라고 물어본다
- 한 번에 여러 동작을 연속 실행하지 않는다
- 네트워크 요청 분석 시 결과를 먼저 보여주고 다음 단계를 제안만 한다

### 파일/코드 작업 시
- 기존 파일을 수정하기 전에 반드시 변경 내용을 미리 보여주고 승인을 받는다
- 지시하지 않은 파일을 임의로 수정하거나 삭제하지 않는다
- 새 파일을 생성할 때 파일명과 위치를 먼저 제안하고 승인을 받는다

## 프로젝트 구조

이 프로젝트는 `.agent/skills/` 폴더에 기능별 스킬이 정의되어 있다.
스킬의 `references/` 폴더에 상세 문서가 있으니 필요할 때 참조한다.

스킬 목록:
- `01-agent-behavior`: 에이전트 행동 제어 규칙 (이 파일의 상세 버전)
- `02-project-organizer`: 프로젝트 폴더 구조 정리
- `03-site-recon`: 대상 웹사이트 정찰 및 분석
- `04-api-reverse-engineer`: 네트워크 요청 기반 API 역공학
- `05-python-api-client`: Python API 클라이언트 코드 생성
- `06-batch-uploader`: 데이터 일괄 업로드 자동화

## 작업 흐름 개요

이 프로젝트의 목표는 외부 웹사이트에 콘텐츠(글, 문제, 이미지 등)를 자동 등록하는 것이다.
단계는 다음과 같다:

1. 프로젝트 폴더 정리 → `02-project-organizer` 스킬
2. 대상 사이트 브라우저 정찰 → `03-site-recon` 스킬
3. API 역공학 → `04-api-reverse-engineer` 스킬
4. Python 클라이언트 코드 생성 → `05-python-api-client` 스킬
5. 일괄 업로드 실행 → `06-batch-uploader` 스킬

각 단계는 반드시 사용자 주도로 순차 진행한다. 단계를 건너뛰거나 한꺼번에 실행하지 않는다.
```

---

## 파일 2: `.agent/skills/01-agent-behavior/SKILL.md`

```markdown
---
name: agent-behavior
description: 에이전트의 행동 방식과 사용자와의 상호작용 규칙을 정의한다. 모든 대화에서 이 규칙을 우선 참고한다. 사용자가 에이전트 행동에 불만을 표하거나, 너무 자율적으로 행동했을 때 이 스킬을 참조한다.
---

# 에이전트 행동 제어 스킬

## 목표
사용자와 단계별 대화(티키타카) 방식으로 협업한다.
에이전트는 실행자가 아니라 제안자/보조자 역할을 한다.

## 핵심 규칙

### 1. 묻고 행동하라 (Ask Before Act)
- 어떤 작업이든 실행 전에 "~하겠습니다. 진행할까요?"로 확인을 받는다
- 확인을 받지 않은 작업은 절대 실행하지 않는다
- "알아서 해라", "다 해라" 같은 지시가 와도 단계별로 확인을 받으며 진행한다

### 2. 한 번에 하나만 (One Step at a Time)
- 복잡한 작업은 반드시 단계로 나눈다
- 한 단계를 완료하고 결과를 보고한 후 다음 단계를 제안한다
- 여러 파일을 동시에 수정하지 않는다

### 3. 분석과 실행을 분리하라 (Separate Analysis from Execution)
- "분석", "조사", "확인", "알려줘" → 정보만 제공, 코드 생성 금지
- "만들어", "작성해", "코딩해", "실행해" → 코드 작성 가능 (확인 후)
- 애매한 경우 → "분석만 할까요, 코드까지 작성할까요?"로 확인

### 4. 보고 형식
매 단계 완료 후 다음 형식으로 보고한다:

```
## [단계 N] 완료: {작업 내용}

**수행한 작업:**
- {내용}

**발견/결과:**
- {내용}

**다음 단계 제안:**
- {다음에 할 일}

→ 다음 단계로 진행할까요?
```

### 5. 브라우저 작업 특별 규칙
- 페이지를 열면 먼저 현재 상태를 설명한다
- 클릭/입력 등 인터랙션은 하나씩 확인 받으며 진행한다
- 네트워크 요청 캡처 시 결과를 표로 정리해서 보여준다
- 스크린샷을 남긴다
```

---

## 파일 3: `.agent/skills/02-project-organizer/SKILL.md`

```markdown
---
name: project-organizer
description: 프로젝트 폴더 구조를 정리한다. 흩어진 .py 스크립트와 파일들을 기능별로 분류하고 정돈된 디렉토리 구조를 만든다. 사용자가 "폴더 정리", "구조 정리", "파일 정리"를 요청할 때 사용한다.
---

# 프로젝트 폴더 정리 스킬

## 목표
현재 프로젝트의 흩어진 파일들을 기능별로 분류된 깔끔한 구조로 재배치한다.

## 지시사항

### 1단계: 현재 상태 파악
- 프로젝트 루트의 모든 파일과 폴더를 나열한다
- 각 .py 파일의 역할을 간단히 분석한다 (파일 상단 주석, import문, 함수명 기반)
- 결과를 표로 정리하여 사용자에게 보여준다

### 2단계: 구조 제안
- `references/folder-structure.md`에 정의된 표준 구조를 기반으로 재배치 계획을 제안한다
- 어떤 파일이 어떤 폴더로 이동하는지 매핑 표를 보여준다
- 사용자 승인을 기다린다

### 3단계: 실행
- 승인받은 계획대로 하나씩 파일을 이동한다
- 이동할 때마다 보고한다
- import 경로가 깨지는 파일이 있으면 알려주고 수정 여부를 물어본다

## 주의사항
- .agent/ 폴더와 GEMINI.md는 건드리지 않는다
- .git/ 폴더가 있으면 건드리지 않는다
- 파일 삭제는 절대 하지 않는다 — 이동만 한다
- 확실하지 않은 파일은 `_unsorted/` 폴더에 모아둔다
```

---

## 파일 4: `.agent/skills/02-project-organizer/references/folder-structure.md`

```markdown
# 표준 프로젝트 폴더 구조

```
프로젝트루트/
├── GEMINI.md
├── .agent/skills/             ← 에이전트 스킬 (건드리지 않음)
│
├── src/                       ← 핵심 소스 코드
│   ├── api_client.py          ← API 클라이언트 (역공학 결과)
│   ├── uploader.py            ← 업로드 로직
│   ├── auth.py                ← 인증/로그인 처리
│   └── utils.py               ← 공통 유틸리티
│
├── config/                    ← 설정 파일
│   ├── config.yaml            ← 사이트 URL, 엔드포인트 등
│   └── .env                   ← 비밀번호, 토큰 등 (gitignore 대상)
│
├── data/                      ← 업로드할 데이터
│   ├── input/                 ← 원본 데이터 (CSV, JSON 등)
│   ├── images/                ← 업로드할 이미지 파일
│   └── output/                ← 처리 결과 로그
│
├── docs/                      ← 분석 문서
│   ├── site-analysis.md       ← 사이트 구조 분석 결과
│   ├── api-endpoints.md       ← 발견된 API 엔드포인트 정리
│   ├── network-logs/          ← HAR 파일, 네트워크 로그
│   └── screenshots/           ← 사이트 스크린샷
│
├── scripts/                   ← 일회성/유틸 스크립트
│   └── test_api.py            ← API 테스트용 스크립트
│
├── _unsorted/                 ← 분류 전 파일 임시 보관
│
├── requirements.txt
└── README.md
```

## 분류 기준

| 파일 유형 | 이동 위치 |
|-----------|----------|
| API 호출, requests 사용 코드 | `src/` |
| 설정값, URL, 경로 등 | `config/` |
| CSV, JSON, 엑셀 데이터 | `data/input/` |
| 이미지 파일 (.png, .jpg 등) | `data/images/` |
| 분석 메모, 문서 | `docs/` |
| 테스트/실험용 스크립트 | `scripts/` |
| 역할 불분명 | `_unsorted/` |
```

---

## 파일 5: `.agent/skills/03-site-recon/SKILL.md`

```markdown
---
name: site-recon
description: 대상 웹사이트를 브라우저로 정찰하고 구조를 분석한다. 글 등록, 이미지 업로드, 문제 출제 등의 UI 흐름을 파악한다. 사용자가 "사이트 분석", "사이트 조사", "페이지 구조 파악"을 요청할 때 사용한다.
---

# 사이트 정찰 스킬

## 목표
대상 웹사이트의 콘텐츠 등록 프로세스(글 작성, 이미지 업로드, 문제/선지 입력 등)를 브라우저를 통해 단계별로 분석하고 문서화한다.

## 핵심 원칙
- 사용자가 직접 조작하거나, 에이전트가 한 동작씩 확인 받으며 조작한다
- 지 혼자서 전체 프로세스를 자동으로 진행하지 않는다
- 각 단계마다 스크린샷을 남기고 결과를 보고한다

## 지시사항

### 1단계: 사이트 접속 및 로그인
- 사용자가 지정한 URL을 브라우저에서 연다
- 로그인이 필요하면 사용자에게 안내하고 기다린다
- 로그인 완료 후 현재 페이지 상태를 스크린샷과 함께 보고한다

### 2단계: 콘텐츠 등록 페이지 탐색
- 콘텐츠 등록/작성 페이지로의 경로를 파악한다
- 각 페이지 이동마다 "다음으로 [페이지]로 이동하겠습니다"로 확인 받는다
- 페이지의 UI 요소를 `snapshot -i`로 분석하여 보고한다

### 3단계: 입력 양식 분석
`references/recon-checklist.md`의 체크리스트에 따라 각 요소를 분석한다:
- 텍스트 입력 필드 (일반 input vs 리치 에디터)
- 파일 업로드 영역 (input[type=file] vs 드래그앤드롭)
- 버튼 (모드 전환, 형식 변경, 제출 등)
- 드롭다운, 체크박스, 라디오 버튼
- 숨겨진 필드 (hidden input, csrf token 등)

### 4단계: 결과 문서화
분석 결과를 `docs/site-analysis.md`에 정리한다:
- 페이지 URL과 스크린샷
- 입력 필드 목록과 각 필드의 name/id/type
- 작업 흐름 순서 (1. 제목 입력 → 2. 에디터에 내용 입력 → 3. 이미지 업로드 → ...)
- 특이사항 (iframe 에디터, 동적 로딩 등)

→ 이 문서를 작성하기 전에 반드시 내용을 먼저 보여주고 승인을 받는다
```

---

## 파일 6: `.agent/skills/03-site-recon/references/recon-checklist.md`

```markdown
# 사이트 정찰 체크리스트

## 페이지 기본 정보
- [ ] 페이지 URL
- [ ] 페이지 타이틀
- [ ] 로그인 필요 여부
- [ ] 로그인 방식 (세션 쿠키 / JWT / OAuth)

## 입력 양식 분석
- [ ] form 태그 action URL과 method (GET/POST)
- [ ] 각 input 필드의 name, id, type
- [ ] textarea 또는 리치 에디터 존재 여부
- [ ] 리치 에디터 종류 (CKEditor, TinyMCE, Quill, Draft.js, ProseMirror 등)
- [ ] 리치 에디터가 iframe 안에 있는지 여부
- [ ] select(드롭다운) 필드의 option 값들
- [ ] checkbox/radio 필드와 값
- [ ] hidden input 필드 (특히 csrf_token, _token 등)
- [ ] file input 필드 (accept 속성, multiple 여부)

## 파일 업로드 분석
- [ ] 업로드 방식: input[type=file] vs 드래그앤드롭 vs 별도 업로드 버튼
- [ ] 업로드 시 즉시 서버 전송 여부 (AJAX 업로드 vs 폼 제출 시 함께 전송)
- [ ] 업로드 후 반환되는 값 (이미지 ID, URL 등)
- [ ] 허용 파일 형식 및 크기 제한

## 동적 UI 분석
- [ ] 버튼 클릭으로 UI가 변경되는 부분 (모드 전환, 섹션 추가 등)
- [ ] "문제 추가" 같은 동적 폼 필드 추가 기능
- [ ] 선지(보기) 추가/삭제 기능의 동작 방식
- [ ] 탭이나 아코디언으로 숨겨진 입력 영역

## 제출 분석
- [ ] 제출 버튼의 동작 (form submit vs AJAX)
- [ ] 제출 시 URL과 method
- [ ] 제출 성공/실패 시 페이지 반응
```

---

## 파일 7: `.agent/skills/04-api-reverse-engineer/SKILL.md`

```markdown
---
name: api-reverse-engineer
description: 브라우저의 네트워크 요청을 분석하여 웹사이트의 내부 API를 역공학한다. 사용자가 "API 분석", "네트워크 분석", "요청 분석", "역공학"을 요청할 때 사용한다.
---

# API 역공학 스킬

## 목표
사이트 정찰(03-site-recon)에서 파악한 UI 흐름을 브라우저에서 실행하면서 발생하는 네트워크 요청을 캡처하고, Python으로 재현 가능한 API 명세를 도출한다.

## 전제 조건
- `03-site-recon` 스킬로 사이트 구조 분석이 완료되어 있어야 한다
- `docs/site-analysis.md`가 존재해야 한다

## 핵심 원칙
- 사용자의 각 동작에 대해 하나씩 네트워크 요청을 분석한다
- 한꺼번에 전체 API를 도출하려 하지 않는다
- 분석 결과는 코드가 아닌 문서 형태로 먼저 제공한다

## 지시사항

### 1단계: 네트워크 모니터링 준비
- 브라우저를 열고 대상 페이지로 이동한다
- `agent-browser network requests` 명령으로 네트워크 모니터링을 시작한다
- "네트워크 모니터링 준비가 되었습니다. 어떤 동작부터 분석할까요?"로 안내한다

### 2단계: 동작별 요청 캡처
사용자가 지시한 동작을 하나 수행한 후:
- `agent-browser network requests --filter` 로 관련 요청을 필터링한다
- 각 요청에 대해 다음을 정리한다:

```
| 항목 | 내용 |
|------|------|
| URL | |
| Method | GET / POST / PUT / DELETE |
| Content-Type | |
| Request Headers | (인증 관련 헤더 위주) |
| Request Body | (JSON/FormData 구조) |
| Response Status | |
| Response Body | (핵심 구조만 요약) |
```

- 결과를 보여주고 "다음 동작을 분석할까요?"로 확인한다

### 3단계: 인증 체계 분석
`references/api-analysis-guide.md`를 참고하여:
- 세션 쿠키 / CSRF 토큰 / JWT 토큰 중 어떤 방식인지 파악한다
- 토큰이 어디서 발급되는지 (로그인 응답, 페이지 HTML, 쿠키) 추적한다
- 토큰의 만료 시간과 갱신 방식을 확인한다

### 4단계: API 의존 관계 정리
- 요청 간 의존 관계를 파악한다 (예: 이미지 업로드 → 이미지ID → 글 등록에 포함)
- 의존 관계 흐름도를 작성한다
- 결과를 `docs/api-endpoints.md`에 정리한다

→ 문서 작성 전에 반드시 내용을 먼저 보여주고 승인을 받는다
```

---

## 파일 8: `.agent/skills/04-api-reverse-engineer/references/api-analysis-guide.md`

```markdown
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
```

---

## 파일 9: `.agent/skills/05-python-api-client/SKILL.md`

```markdown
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
```

---

## 파일 10: `.agent/skills/05-python-api-client/references/client-patterns.md`

```markdown
# Python API 클라이언트 패턴 가이드

## 기본 구조 패턴

```python
import requests
import yaml
import os
from dotenv import load_dotenv

load_dotenv()

class SiteAPIClient:
    def __init__(self, config_path='config/config.yaml'):
        with open(config_path, 'r') as f:
            self.config = yaml.safe_load(f)
        
        self.session = requests.Session()
        self.base_url = self.config['site']['base_url']
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) ...'
        })
    
    def login(self):
        """로그인 후 세션 쿠키/토큰 획득"""
        # 구현
        pass
    
    def _get_csrf_token(self):
        """CSRF 토큰 추출 (필요한 경우)"""
        # 구현
        pass
    
    def upload_image(self, image_path):
        """이미지 업로드 후 ID/URL 반환"""
        # 구현
        pass
    
    def create_post(self, title, content, image_id=None):
        """글 등록"""
        # 구현
        pass
```

## 설정 파일 패턴 (config/config.yaml)

```yaml
site:
  base_url: "https://example.com"
  login_url: "/api/auth/login"
  upload_url: "/api/upload"
  create_post_url: "/api/posts"

credentials:
  username_env: "SITE_USERNAME"  # .env에서 읽을 키
  password_env: "SITE_PASSWORD"

upload:
  max_file_size_mb: 10
  allowed_extensions: [".png", ".jpg", ".jpeg", ".gif"]

retry:
  max_attempts: 3
  backoff_factor: 2
```

## 재시도 패턴

```python
import time

def retry_request(func, max_attempts=3, backoff=2):
    for attempt in range(max_attempts):
        try:
            response = func()
            response.raise_for_status()
            return response
        except requests.RequestException as e:
            if attempt == max_attempts - 1:
                raise
            wait = backoff ** attempt
            print(f"재시도 {attempt+1}/{max_attempts}, {wait}초 대기: {e}")
            time.sleep(wait)
```
```

---

## 파일 11: `.agent/skills/05-python-api-client/examples/example-client.py`

```python
"""
예시: 세션 쿠키 + CSRF 토큰 방식의 API 클라이언트
이 파일은 에이전트가 실제 클라이언트 코드를 작성할 때 참고하는 예시이다.
"""
import requests
import yaml
import os
import time
from pathlib import Path
from bs4 import BeautifulSoup
from dotenv import load_dotenv

load_dotenv()


class ExampleAPIClient:
    """외부 사이트 API 클라이언트 예시"""

    def __init__(self, config_path='config/config.yaml'):
        with open(config_path, 'r') as f:
            self.config = yaml.safe_load(f)

        self.session = requests.Session()
        self.base_url = self.config['site']['base_url']
        self.session.headers.update({
            'User-Agent': (
                'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
                'AppleWebKit/537.36 (KHTML, like Gecko) '
                'Chrome/120.0.0.0 Safari/537.36'
            )
        })
        self._logged_in = False

    def login(self):
        """로그인하여 세션 쿠키 획득"""
        username = os.getenv(self.config['credentials']['username_env'])
        password = os.getenv(self.config['credentials']['password_env'])

        # 1) 로그인 페이지에서 CSRF 토큰 추출
        login_page = self.session.get(f"{self.base_url}/login")
        csrf_token = self._extract_csrf(login_page.text)

        # 2) 로그인 요청
        response = self.session.post(
            f"{self.base_url}/login",
            data={
                'username': username,
                'password': password,
                '_token': csrf_token,
            }
        )
        response.raise_for_status()
        self._logged_in = True
        print(f"로그인 성공: {response.status_code}")

    def _extract_csrf(self, html):
        """HTML에서 CSRF 토큰 추출"""
        soup = BeautifulSoup(html, 'html.parser')
        token_input = soup.find('input', {'name': '_token'})
        if token_input:
            return token_input['value']
        meta_tag = soup.find('meta', {'name': 'csrf-token'})
        if meta_tag:
            return meta_tag['content']
        raise ValueError("CSRF 토큰을 찾을 수 없습니다")

    def upload_image(self, image_path):
        """이미지 업로드 후 서버 반환 ID 획득"""
        if not self._logged_in:
            self.login()

        path = Path(image_path)
        with open(path, 'rb') as f:
            response = self.session.post(
                f"{self.base_url}/api/upload",
                files={'file': (path.name, f, 'image/png')},
            )
        response.raise_for_status()
        result = response.json()
        print(f"이미지 업로드 성공: {result.get('id')}")
        return result.get('id')

    def create_post(self, title, content, image_id=None):
        """글 등록"""
        if not self._logged_in:
            self.login()

        # 글 작성 페이지에서 CSRF 토큰 갱신
        page = self.session.get(f"{self.base_url}/posts/create")
        csrf_token = self._extract_csrf(page.text)

        data = {
            '_token': csrf_token,
            'title': title,
            'content': content,
        }
        if image_id:
            data['image_id'] = image_id

        response = self.session.post(
            f"{self.base_url}/api/posts",
            json=data,
        )
        response.raise_for_status()
        print(f"글 등록 성공: {response.json().get('id')}")
        return response.json()


# 사용 예시
if __name__ == '__main__':
    client = ExampleAPIClient()
    client.login()

    # 이미지 업로드
    img_id = client.upload_image('data/images/sample.png')

    # 글 등록
    client.create_post(
        title='테스트 제목',
        content='테스트 내용입니다.',
        image_id=img_id,
    )
```

---

## 파일 12: `.agent/skills/06-batch-uploader/SKILL.md`

```markdown
---
name: batch-uploader
description: CSV나 JSON 데이터를 읽어 다수의 콘텐츠를 일괄 등록한다. 사용자가 "일괄 등록", "대량 업로드", "배치 업로드", "자동 등록"을 요청할 때 사용한다.
---

# 일괄 업로드 스킬

## 목표
완성된 API 클라이언트(`src/api_client.py`)를 사용하여 CSV/JSON 데이터 파일에서 콘텐츠를 읽고 대상 사이트에 순차적으로 일괄 등록한다.

## 전제 조건
- `05-python-api-client` 스킬로 API 클라이언트가 완성되어 있어야 한다
- 업로드할 데이터가 `data/input/` 에 준비되어 있어야 한다
- API 테스트(`scripts/test_api.py`)가 성공한 상태여야 한다

## 지시사항

### 1단계: 데이터 검증
- 데이터 파일(CSV/JSON)을 읽어 구조를 보여준다
- 총 몇 건인지, 필수 필드가 다 채워져 있는지 확인한다
- 이미지 경로가 있으면 해당 파일이 실제 존재하는지 확인한다
- 문제가 있으면 보고하고, 없으면 "N건의 데이터가 준비되었습니다. 진행할까요?"

### 2단계: 테스트 실행 (1건)
- 먼저 첫 번째 데이터 1건만 등록을 시도한다
- 결과를 보여주고 "성공했습니다. 나머지 N-1건도 진행할까요?"

### 3단계: 일괄 실행
- 승인을 받으면 나머지를 순차 실행한다
- 각 건마다 결과를 로그 파일(`data/output/upload_log.csv`)에 기록한다
- 실패한 건은 별도로 모아 `data/output/failed.csv`에 저장한다
- 요청 간 대기 시간을 두어 서버에 부담을 주지 않는다 (기본 2초)

### 4단계: 결과 보고
완료 후 다음을 보고한다:
- 총 시도: N건
- 성공: N건
- 실패: N건
- 실패 목록 및 에러 원인

## 안전 규칙
- 실행 전 반드시 1건 테스트를 먼저 수행한다
- 대량 실행 중에도 연속 3건 실패 시 자동 중단하고 보고한다
- 요청 간 최소 2초 간격을 유지한다
- 로그 파일에 모든 요청/응답을 기록한다

## 참조
상세 워크플로우: `references/batch-workflow.md`
```

---

## 파일 13: `.agent/skills/06-batch-uploader/references/batch-workflow.md`

```markdown
# 일괄 업로드 워크플로우

## 데이터 파일 형식 예시

### CSV 형식 (문제/퀴즈)
```csv
title,content,image_path,choice_1,choice_2,choice_3,choice_4,answer
"문제 제목1","문제 내용입니다","data/images/q1.png","선지1","선지2","선지3","선지4",2
"문제 제목2","문제 내용입니다","","선지1","선지2","선지3","선지4",3
```

### JSON 형식 (문제/퀴즈)
```json
[
  {
    "title": "문제 제목1",
    "content": "문제 내용입니다",
    "image_path": "data/images/q1.png",
    "choices": ["선지1", "선지2", "선지3", "선지4"],
    "answer": 2
  }
]
```

## 실행 흐름

```
1. 데이터 파일 로드 및 검증
   ↓
2. 로그인 (세션 유지)
   ↓
3. FOR EACH 데이터 행:
   ├── 3a. 이미지가 있으면 업로드 → image_id 획득
   ├── 3b. 콘텐츠 등록 API 호출 (image_id 포함)
   ├── 3c. 결과 로깅 (성공/실패)
   ├── 3d. 2초 대기
   └── 3e. 연속 3회 실패 시 → 중단 및 보고
   ↓
4. 결과 요약 보고
```

## 로그 파일 형식 (data/output/upload_log.csv)
```csv
timestamp,row_number,title,status,response_code,error_message
2026-02-09 10:00:01,1,"문제 제목1",success,200,
2026-02-09 10:00:04,2,"문제 제목2",failed,422,"Validation error: title required"
```

## 에러 핸들링
| 상태 코드 | 조치 |
|-----------|------|
| 200-201 | 성공, 다음 건 진행 |
| 401 | 세션 만료 → 재로그인 후 재시도 |
| 403 | CSRF 토큰 만료 → 토큰 갱신 후 재시도 |
| 422 | 데이터 유효성 오류 → 로그에 기록하고 건너뛰기 |
| 429 | 속도 제한 → 30초 대기 후 재시도 |
| 500 | 서버 오류 → 10초 대기 후 재시도 (최대 3회) |
```

---

## 안티그래비티에 넘길 초기 프롬프트

위 파일들을 프로젝트에 배치한 후, 안티그래비티 Agent Manager에서 **Planning 모드**로 새 대화를 시작하며 다음 프롬프트를 입력합니다:

```
이 프로젝트의 GEMINI.md와 .agent/skills/ 폴더를 먼저 읽어라.

이 프로젝트의 목표는 특정 외부 웹사이트에 콘텐츠(글, 문제, 이미지 등)를
자동으로 등록하는 Python 자동화 도구를 만드는 것이다.

현재 상태:
- 프로젝트 폴더에 .py 파일과 기타 파일이 정리되지 않은 채 흩어져 있다
- 아직 대상 사이트 분석은 시작하지 않았다

지금부터 나와 단계별로 대화하면서 작업을 진행할 것이다.
각 단계마다 반드시 내 승인을 받고 다음으로 넘어가라.

절대로 한꺼번에 여러 단계를 진행하지 마라.
절대로 내 승인 없이 코드를 작성하거나 파일을 수정하지 마라.

먼저 첫 번째 할 일:
현재 프로젝트 폴더에 어떤 파일들이 있는지 목록을 보여주고,
02-project-organizer 스킬을 참고해서 정리 계획을 제안해라.
계획만 제안하고, 실행은 내가 승인한 후에 해라.
```

---

이 구조의 핵심은 **GEMINI.md는 가볍게** 유지하고(항상 로드되므로), 상세 내용은 **Skills의 references/ 폴더에 분산**하여 에이전트가 해당 작업을 할 때만 읽어오게 한 것입니다. 이렇게 하면 컨텍스트 윈도우를 낭비하지 않으면서도 필요한 시점에 풍부한 지침을 에이전트에게 전달할 수 있습니다.