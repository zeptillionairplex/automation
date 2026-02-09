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
