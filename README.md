
```markdown
# DummyJSON API 自动化测试演示项目

基于 **Pytest + Requests + Allure** 的接口自动化测试示例项目，使用 [DummyJSON](https://dummyjson.com) 提供的免费 API 作为测试目标，演示了从框架搭建、认证管理、多环境配置到数据驱动、Allure 报告的完整流程。

## 项目结构

``
dummyjson_api_test/
├── config/                 # 配置模块
│   ├── __init__.py
│   ├── env.yaml            # 多环境配置（dev/test/prod）
│   └── settings.py         # 配置加载器（读取 .env 和 env.yaml）
├── data/                   # 测试数据（JSON 文件，数据驱动示例）
├── tests/                  # 测试用例
│   ├── __init__.py
│   ├── conftest.py         # pytest fixtures（api_client, auth_api_client）
│   └── test_users.py       # 用户模块测试用例
├── utils/                  # 工具模块
│   ├── __init__.py
│   └── api_client.py       # 通用 API 客户端（封装 GET/POST/PUT/DELETE）
├── .env                    # 当前运行环境（TEST_ENV=test）
├── pytest.ini              # pytest 配置（testpaths, addopts）
├── requirements.txt        # 依赖清单
└── README.md
```

## 功能特性

- **多环境切换**：通过 `.env` + `env.yaml` 实现开发/测试/生产环境一键切换。
- **通用 API 客户端**：封装了 `GET`、`POST`、`PUT`、`DELETE` 方法，支持动态设置 Token。
- **认证示例**：演示了如何通过登录接口获取 Token，并自动注入到后续请求。
- **数据驱动**：使用 JSON 文件管理测试数据，配合 `@pytest.mark.parametrize`。
- **Allure 报告**：自动生成美观的测试报告，包含请求/响应详情。
- **可复用模板**：本项目的框架结构可复制到其他接口测试项目中。

## 快速开始

### 1. 克隆项目

```bash
git clone https://github.com/你的用户名/dummyjson_api_test.git
cd dummyjson_api_test
```

### 2. 创建虚拟环境并安装依赖

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Mac/Linux
source .venv/bin/activate

pip install -r requirements.txt
```

### 3. 配置环境

- 编辑 `.env` 文件，设置 `TEST_ENV` 为 `test`（默认已配置）。
- 编辑 `config/env.yaml`，可以修改不同环境的 `base_url` 和认证信息。本项目使用 DummyJSON 的公开 API，无需修改即可运行。

### 4. 运行测试

```bash
pytest
```

### 5. 生成 Allure 报告

```bash
pytest --alluredir=allure-results
allure serve allure-results
```

## 测试用例说明

- **`test_get_user`**：获取单个用户，验证状态码和返回数据。
- **`test_add_user`**：新增用户，需要认证（使用 `auth_api_client` fixture）。
- **`test_get_user_by_id`**：参数化测试，分别测试存在的用户（200）和不存在的用户（404）。

## 多环境切换

- 修改 `.env` 中的 `TEST_ENV` 为 `dev`、`test` 或 `prod`，框架会自动加载 `config/env.yaml` 中对应环境的配置。
- 本项目 DummyJSON 只有一个公开环境，但模板保留了多环境结构，方便适配真实项目。

## 自定义认证

本项目演示了通过 `auth_api_client` fixture 获取 Token 并自动注入。如果你需要对接其他 API，只需修改 `tests/conftest.py` 中的认证逻辑（例如登录接口地址、参数、Token 提取路径）。

## 依赖

- Python 3.8+
- `pytest`
- `requests`
- `allure-pytest`
- `python-dotenv`
- `pyyaml`

## 作者

namekkk

## 许可证

MIT
```
