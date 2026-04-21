import requests
from config.settings import BASE_URL, AUTH_USERNAME, AUTH_PASSWORD

class APIClient:
    def __init__(self, base_url=None):
        self.base_url = base_url or BASE_URL
        self.session = requests.Session()
        self.token = None

    def set_token(self, token):
        self.token = token
        self.session.headers.update({"Authorization": f"Bearer {token}"})

    def request(self, method, endpoint, **kwargs):
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        response = self.session.request(method, url, **kwargs)
        response.raise_for_status()
        return response

    def get(self, endpoint, **kwargs):
        return self.request("GET", endpoint, **kwargs)

    def post(self, endpoint, **kwargs):
        return self.request("POST", endpoint, **kwargs)

    def put(self, endpoint, **kwargs):
        return self.request("PUT", endpoint, **kwargs)

    def delete(self, endpoint, **kwargs):
        return self.request("DELETE", endpoint, **kwargs)

    # 通用认证方法（根据实际接口修改）
    def login(self, username=None, password=None):
        if not username:
            username = AUTH_USERNAME
            password = AUTH_PASSWORD
        resp = self.post("/auth/login", json={"username": username, "password": password})
        token = resp.json().get("accessToken")
        self.set_token(token)
        return token