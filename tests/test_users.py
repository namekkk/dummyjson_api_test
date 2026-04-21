import pytest
from utils.api_client import APIClient  # 仅用于类型提示，实际使用 fixture

def test_get_user(api_client):
    resp = api_client.get("/users/1")
    data = resp.json()
    assert data["id"] == 1
    assert "firstName" in data

def test_add_user(auth_api_client):
    user_data = {
        "firstName": "Test",
        "lastName": "User",
        "email": "test@example.com"
    }
    resp = auth_api_client.post("/users/add", json=user_data)
    data = resp.json()
    assert data["id"] is not None
    assert data["email"] == "test@example.com"

# 参数化示例
'''@pytest.mark.parametrize("user_id, expected_status", [
    (1, 200),
    (9999, 404),
])
def test_get_user_by_id(api_client, user_id, expected_status):
    resp = api_client.get(f"/users/{user_id}")
    assert resp.status_code == expected_status'''
import pytest
import requests

# ... 其他测试用例保持不变 ...

@pytest.mark.parametrize("user_id, should_raise", [
    (1, False),          # 存在的用户，不应抛出异常
    (9999, True),        # 不存在的用户，应抛出异常
])
def test_get_user_by_id(api_client, user_id, should_raise):
    if should_raise:
        # 使用 pytest.raises 来断言代码块会抛出预期的 HTTPError 异常
        with pytest.raises(requests.exceptions.HTTPError) as exc_info:
            api_client.get(f"/users/{user_id}")
        # 可选：进一步断言异常中的状态码是 404
        assert exc_info.value.response.status_code == 404
    else:
        # 正常用户，预期请求成功
        resp = api_client.get(f"/users/{user_id}")
        assert resp.status_code == 200
        data = resp.json()
        assert data["id"] == user_id