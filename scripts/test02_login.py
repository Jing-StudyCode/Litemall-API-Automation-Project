# 导包
from api.litemallAPI import LitemallAPI
import pytest

from config import *
from tools import *


# 创建测试类
class TestLogin:
    # 初始化属性
    goods_id = None
    token = None

    # 前置处理
    def setup_class(self):
        # 初始化轻商城接口类
        self.litemall = LitemallAPI()

    # 2. 登录
    @pytest.mark.parametrize("username,password,status,errno,errmsg", read_json(f"{project_path}/data/login.json"))
    def test_login(self, username, password, status, errno, errmsg):
        response = self.litemall.login({"username": username, "password": password})
        # 断言
        print(response.json())
        assert response.status_code == status
        assert errmsg in response.text
        assert response.json()['errno'] == errno
        pass