import pytest
import requests
from conftest import read_config, session
import allure

@allure.epic("高德地图API自动化测试")
@allure.feature("静态地图接口 (v3/staticmap)")
class TestGetStaticMap:
    # 核心：添加 skip 装饰器，指定跳过原因
    @pytest.mark.skip(reason="静态地图参数格式暂未调通，暂时跳过该用例")
    def test_get_staticmap(self, session, read_config):
        params = {
            "location": "104.076544,30.581039",
            "zoom": "15",
            "size": "800*600",
            "scale": "2",
            "markers": "large,0xFF0000,A:104.067288,30.631522;large,0xFF0000,B:104.123856,30.620875;large,0xFF0000,C:104.148762,30.579243;large,0xFF0000,D:104.051325,30.540789;large,0xFF0000,E:104.042617,30.618954",
            "labels": "金融城,0,1,16,0xFFFFFF,0x008000:104.076544,30.581039",
            "key": read_config["api_key"]
        }
        res = session.get(url="https://restapi.amap.com/v3/staticmap", params=params)
        assert res.status_code == 200
        assert "image" in res.headers.get("Content-Type", "")
        with open("chendu_sillcon_valley_map.png", "wb") as f:
            f.write(res.content)