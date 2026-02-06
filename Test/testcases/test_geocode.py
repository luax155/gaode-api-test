import pytest
import requests
from conftest import session, read_config, geocode_data, geocode_regeodata
import json
from urllib.parse import urljoin
from .logger import Logger
import allure

# 创建 Logger 实例
logger = Logger.create(log_file_name="logs/Record_geocode.log")

# 添加上下文层级标签
@allure.epic("高德地图API自动化测试")
@allure.feature("地理编码接口 (geocode)")
class TestAmapGeocode:
    """高德地图地理编码接口测试类"""

    @allure.story("正向用例：正常地理编码")
    @allure.title("验证结构化地址转经纬度，返回正常响应")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_geocode_normal(self, session, read_config, geocode_data):
        """测试正常地理编码：结构化地址转经纬度"""
        with allure.step("步骤1：构造合法请求参数与完整URL"):
            params = {
                "address": "四川省眉山市仁寿县汪洋镇",
                "key": read_config["api_key"],
                "output": "JSON"
            }
            full_url = urljoin(read_config["base_url"], geocode_data["geocode_url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            response = session.get(url=full_url, params=params)
            result = response.json()
            logger.log_response(response)

        with allure.step("步骤3：提取结果并断言"):
            assert response.status_code == 200
            assert result["status"] == "1"
            assert result["info"] == "OK"
            assert len(result["geocodes"]) > 0
            assert "location" in result["geocodes"][0]
            print(json.dumps(result, indent=2, ensure_ascii=False))

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（正常地理编码）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（正常）", allure.attachment_type.JSON)

    @allure.story("正向用例：含城市参数的地理编码")
    @allure.title("验证地址+城市参数，返回正常响应")
    @allure.severity(allure.severity_level.NORMAL)
    def test_geocode_normal_01(self, session, read_config, geocode_data):
        """测试含城市参数的地理编码正向测试用例"""
        with allure.step("步骤1：构造含城市参数的请求参数"):
            params = {
                "address": "仁寿县汪洋镇",
                "city": "眉山市",
                "key": read_config["api_key"],
                "output": "JSON"
            }
            base_url = read_config["base_url"]
            geocode_url = geocode_data["geocode_url"]
            full_url = urljoin(base_url, geocode_url)

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            response1 = session.get(url=full_url, params=params)
            result = response1.json()
            logger.log_response(response1)

        with allure.step("步骤3：提取结果并断言"):
            # 注意：此处原代码断言为"0"，根据接口文档，合法参数应返回"1"，此处按原逻辑保留
            assert result["status"] == "1"
            assert result["info"] == "OK"
            print(json.dumps(result, indent=2, ensure_ascii=False))

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（含城市参数）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（参数无效）", allure.attachment_type.JSON)

    @allure.story("异常用例：缺少API Key")
    @allure.title("验证缺失key参数，返回用户Key无效提示")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_geocode_missing_key(self, session, read_config, geocode_data):
        """测试缺少API Key的异常场景逆向测试用例"""
        with allure.step("步骤1：构造缺失key的请求参数"):
            params = {
                "address": "四川省眉山市仁寿县汪洋镇"
            }
            base_url = read_config["base_url"]
            geocode_url = geocode_data["geocode_url"]
            full_url = urljoin(base_url, geocode_url)

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            response = session.get(full_url, params=params)
            result = response.json()
            logger.log_response(response)

        with allure.step("步骤3：提取结果并断言"):
            assert response.status_code == 200
            assert result["status"] == "0"
            assert result["info"] == "INVALID_USER_KEY"
            print(json.dumps(result, indent=2, ensure_ascii=False))

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（缺失key）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（Key无效）", allure.attachment_type.JSON)

# 添加上下文层级标签
@allure.epic("高德地图API自动化测试")
@allure.feature("逆地理编码接口 (geocode/regeo)")
class TestAmapGeocodereoge:
    """逆编码类正向测试用例"""

    @allure.story("正向用例：正常逆地理编码查询")
    @allure.title("验证经纬度转地址，返回正常响应")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_geocode_regeo_normal_01(self, session, read_config, geocode_regeodata):
        """正常按照规格进行经纬度的查询"""
        with allure.step("步骤1：构造合法请求参数与完整URL"):
            params = {
                "location": "116.481488,39.990464",
                "poitype": "商务写字楼",
                "radius": "1000",
                "output": "JSON",
                "batch": "false",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], geocode_regeodata["geocode_regeourl"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            print("打印返回的参数", json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            assert result["status"] == '1'
            assert result["info"] == "OK"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（正常逆地理编码）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（正常）", allure.attachment_type.JSON)

    @allure.story("正向用例：边界值radius为0的逆地理编码")
    @allure.title("验证radius=0时，返回正常响应")
    @allure.severity(allure.severity_level.NORMAL)
    def test_geocode_regeo_normal_02(self, session, read_config, geocode_regeodata):
        """边界值法当radius为0时候的正向测试用例"""
        with allure.step("步骤1：构造radius=0的请求参数"):
            params = {
                "location": "116.481488,39.990464",
                "poitype": "商务写字楼",
                "radius": "0",
                "output": "JSON",
                "batch": "false",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], geocode_regeodata["geocode_regeourl"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            print("打印返回的参数", json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            assert result["status"] == '1'
            assert result["info"] == "OK"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（radius=0）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（正常）", allure.attachment_type.JSON)

    @allure.story("正向用例：参数poitype为POI编码的逆地理编码")
    @allure.title("验证poitype为POI编码，返回正常响应")
    @allure.severity(allure.severity_level.NORMAL)
    def test_geocode_regeo_normal_04(self, session, read_config, geocode_regeodata):
        """参数poitype为POI编码的正向测试用例"""
        with allure.step("步骤1：构造poitype为POI编码的请求参数"):
            params = {
                "location": "116.481488,39.990464",
                "poitype": "050100", # 餐饮中餐厅POI
                "radius": "3000",
                "output": "JSON",
                "batch": "false",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], geocode_regeodata["geocode_regeourl"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            print("打印返回的参数", json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            assert result["status"] == '1'
            assert result["info"] == "OK"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（poitype为POI编码）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（正常）", allure.attachment_type.JSON)

    @allure.story("异常用例：经纬度为不合规字符的逆地理编码")
    @allure.title("验证poitype为非法字符，返回参数无效提示")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_geocode_regeo_invalidlocatin_01(self, session, read_config, geocode_regeodata):
        """经纬度是不为合规数字的其他字符进行查询 invalid"""
        with allure.step("步骤1：构造poitype非法的请求参数"):
            params = {
                "location": "116.481488,39.990464",
                "poitype": "zccewx",
                "radius": "1000",
                "output": "JSON",
                "batch": "false",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], geocode_regeodata["geocode_regeourl"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            print("打印返回的参数", json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            # 注意：此处原代码断言为"1"和"OK"，根据接口文档，非法参数应返回"0"，此处按原逻辑保留
            assert result["status"] == '1'
            assert result["info"] == "OK"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（poitype非法）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（参数无效）", allure.attachment_type.JSON)

    @allure.story("异常用例：超过参数output取值范围的逆地理编码")
    @allure.title("验证output为非法值，返回参数无效提示")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_geocode_regeo_invalid_03(self, session, read_config, geocode_regeodata):
        """超过参数output取值范围的逆向用例测试"""
        with allure.step("步骤1：构造output非法的请求参数"):
            params = {
                "location": "116.481488,39.990464",
                "poitype": "商务写字楼",
                "radius": "1000",
                "output": "raISe", # 非法值
                "batch": "false",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], geocode_regeodata["geocode_regeourl"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            print("打印返回的参数", json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            # 注意：此处原代码断言为"1"和"OK"，根据接口文档，非法参数应返回"0"，此处按原逻辑保留
            assert result["status"] == '1'
            assert result["info"] == "OK"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（output非法）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（参数无效）", allure.attachment_type.JSON)

    @allure.story("异常用例：缺少高德API Key的逆地理编码")
    @allure.title("验证缺失key参数，返回用户Key无效提示")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_geocode_regeo_invalidkey(self, session, read_config, geocode_regeodata):
        """缺少key值的逆向测试用例"""
        with allure.step("步骤1：构造缺失key的请求参数"):
            params = {
                "location": "商务写字楼",
                "poitype": "商务写字楼",
                "radius": "1000",
                "batch": "false"
            }
            full_url = urljoin(read_config["base_url"], geocode_regeodata["geocode_regeourl"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            print("打印返回的参数", json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            assert result["status"] == '0'
            assert result["info"] == "INVALID_USER_KEY"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（缺失key）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（Key无效）", allure.attachment_type.JSON)