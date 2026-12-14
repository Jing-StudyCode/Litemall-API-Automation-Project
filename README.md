# Litemall API Automation Project

基于 **Python + Requests + Pytest** 的轻商城（Litemall）电商接口自动化测试框架。

## 🛠️ 技术栈

- Python 3.x
- Requests
- Pytest
- JSON 数据驱动
- API 分层封装

## 📂 项目结构

```text
Litemall API Automation Project-01/
├── api/
│   ├── __init__.py
│   └── litemallAPI.py       # 接口封装层
├── data/
│   └── login.json           # 登录接口测试数据
├── scripts/
│   ├── __init__.py
│   ├── test01_order.py      # 业务流：首页 → 登录 → 动态提取参数
│   └── test02_login.py      # 登录接口数据驱动测试
├── config.py                # 基础地址与项目路径配置
├── tools.py                 # 公共断言与 JSON 读取工具
├── pytest.ini               # Pytest 配置
└── README.md