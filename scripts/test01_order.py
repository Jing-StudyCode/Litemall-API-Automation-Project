# 导包
from api.litemallAPI import LitemallAPI


# 创建测试类
class TestOrder:
    # 初始化属性
    goods_id = None
    token = None


    # 前置处理
    def setup_class(self):
        # 初始化轻商城接口类
        self.litemall = LitemallAPI()

    # 1. 获取首页商品数据
    def test01_get_index(self):
        response = self.litemall.get_index()
        # 断言
        print(response.json())
        assert response.status_code == 200
        assert '成功' in response.text
        assert response.json()['errno'] == 0
        # 提取商品id
        TestOrder.goods_id = response.json()['data']['newGoodsList'][0]['id']
        print("-" * 80)
        print(TestOrder.goods_id)
        pass

    # 2. 登录
    def test02_login(self):
        response = self.litemall.login({"username":"user123","password":"user123"})
        # 断言
        print(response.json())
        assert response.status_code == 200
        assert '成功' in response.text
        assert response.json()['errno'] == 0
        # 提取商品id
        TestOrder.token = response.json().get("data").get("token")
        print("-" * 80)
        print(TestOrder.token)
        pass

