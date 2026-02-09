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
