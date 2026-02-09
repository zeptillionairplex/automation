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
