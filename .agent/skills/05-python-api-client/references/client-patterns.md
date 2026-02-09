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
