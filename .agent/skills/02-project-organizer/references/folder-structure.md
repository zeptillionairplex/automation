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
