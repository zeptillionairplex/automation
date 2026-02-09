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
