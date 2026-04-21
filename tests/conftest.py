import pytest
from utils.api_client import APIClient
from config.settings import BASE_URL

@pytest.fixture(scope="session")
def api_client():
    """返回一个未认证的 API 客户端"""
    return APIClient(BASE_URL)

@pytest.fixture(scope="session")
def auth_api_client(api_client):
    """返回一个已认证的 API 客户端（登录后）"""
    api_client.login()
    return api_client

@pytest.fixture(scope="session")
def base_url():
    return BASE_URL