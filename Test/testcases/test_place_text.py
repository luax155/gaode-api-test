import pytest
import requests
import json
from urllib.parse import urljoin
from conftest import session, read_config
from .logger import Logger
import allure

logger = Logger.create(log_file_name="logs/Record_place_text.log")

@allure.epic("高德地图API自动化测试")
@allure.feature("关键字查询接口 (v3/place/text)")
class TestPlaceText:
    """高德地图关键字查询api接口测试用例"""

    @allure.story("正向用例：正常合法输入参数")
    @allure.title("验证合法关键词、POI编码和城市，返回正常POI结果")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_get_place_text_normal_01(self, session, read_config):
        """正常合法输入参数的正向测试用例"""
        with allure.step("步骤1：构造合法请求参数"):
            params = {
                "key": read_config["api_key"],
                "keywords": "餐饮服务|快餐厅|麦当劳",
                "types": "050301",
                "city": "眉山市",
                "citylimit": True,
                "output": "JSON"
            }
            full_url = urljoin(read_config["base_url"], "v3/place/text")

        with allure.step("步骤2：发送请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            logger.log_response(res)
            result = res.json()
            print(json.dumps(result, indent=2, ensure_ascii=False))

        with allure.step("步骤3：断言响应结果"):
            assert res.status_code == 200
            assert result["info"] == "OK"
            assert len(result.get("pois", [])) > 0
            assert len(result["suggestion"]["cities"]) == 0

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果", allure.attachment_type.JSON)

    @allure.story("正向用例：keyword为空")
    @allure.title("验证关键词为空，返回城市建议列表")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_place_text_normal_02(self, session, read_config):
        """当keyword为空的正向测试用例"""
        with allure.step("步骤1：构造keyword为空的请求参数"):
            params = {
                "key": read_config["api_key"],
                "keywords": "",
                "types": "050301",
                "city": "眉山市",
                "citylimit": True,
                "output": "JSON"
            }
            full_url = urljoin(read_config["base_url"], "v3/place/text")

        with allure.step("步骤2：发送请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            logger.log_response(res)
            result = res.json()
            print(json.dumps(result, indent=2, ensure_ascii=False))

        with allure.step("步骤3：断言响应结果"):
            assert res.status_code == 200
            assert result["info"] == "OK"
            assert len(result.get("pois", [])) > 0
            assert len(result["suggestion"]["cities"]) == 0

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果", allure.attachment_type.JSON)

    @allure.story("异常用例：缺少高德key")
    @allure.title("验证缺失key参数，返回用户Key无效提示")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_get_place_text_abnormal_01(self, session, read_config):
        """缺少高德key的逆向测试用例"""
        with allure.step("步骤1：构造缺失key的请求参数"):
            params = {
                "keywords": "餐饮服务|快餐厅|麦当劳",
                "types": "050301",
                "city": "眉山市",
                "citylimit": True,
                "output": "JSON"
            }
            full_url = urljoin(read_config["base_url"], "v3/place/text")

        with allure.step("步骤2：发送请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            logger.log_response(res)
            result = res.json()
            print(json.dumps(result, indent=2, ensure_ascii=False))

        with allure.step("步骤3：断言响应结果"):
            assert res.status_code == 200
            assert result["info"] == "INVALID_USER_KEY"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果", allure.attachment_type.JSON)

    @allure.story("异常用例：keyword为非法参数")
    @allure.title("验证关键词为非法字符，返回空POI列表")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_place_text_abnormal_02(self, session, read_config):
        """keyword为非法参数的逆向测试用例"""
        with allure.step("步骤1：构造keyword为非法字符的请求参数"):
            params = {
                "key": read_config["api_key"],
                "keywords": "打怪搜|怪兽|搜",
                "types": "050301",
                "city": "眉山市",
                "citylimit": True,
                "output": "JSON"
            }
            full_url = urljoin(read_config["base_url"], "v3/place/text")

        with allure.step("步骤2：发送请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            logger.log_response(res)
            result = res.json()
            print(json.dumps(result, indent=2, ensure_ascii=False))

        with allure.step("步骤3：断言响应结果"):
            assert res.status_code == 200
            assert result["info"] == "OK"
            if "suggestion" in result:
                assert len(result["suggestion"].get("cities", [])) == 0
            assert len(result.get("pois", [])) == 0

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果", allure.attachment_type.JSON)

    @allure.story("异常用例：types为非法参数")
    @allure.title("验证POI编码为非法字符，返回空POI列表")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_place_text_abnormal_03(self, session, read_config):
        """types为非法参数的逆向测试用例"""
        with allure.step("步骤1：构造types为非法字符的请求参数"):
            params = {
                "key": read_config["api_key"],
                "keywords": "餐饮服务|快餐厅|麦当劳",
                "types": "@@@@@",
                "city": "眉山市",
                "citylimit": True,
                "output": "JSON"
            }
            full_url = urljoin(read_config["base_url"], "v3/place/text")

        with allure.step("步骤2：发送请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            logger.log_response(res)
            result = res.json()
            print(json.dumps(result, indent=2, ensure_ascii=False))

        with allure.step("步骤3：断言响应结果"):
            assert res.status_code == 200
            assert result["info"] == "OK"
            if "suggestion" in result:
                assert len(result["suggestion"].get("cities", [])) == 0
            assert len(result.get("pois", [])) == 0

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果", allure.attachment_type.JSON)

    @allure.story("异常用例：keywords和types不匹配")
    @allure.title("验证餐饮关键词匹配汽车POI编码，返回空POI列表")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_place_text_abnormal_04(self, session, read_config):
        """当keywords和types不匹配的逆向测试用例"""
        with allure.step("步骤1：构造keywords和types不匹配的请求参数"):
            params = {
                "key": read_config["api_key"],
                "keywords": "餐饮服务|快餐厅|麦当劳",
                "types": "020100",
                "city": "眉山市",
                "citylimit": True,
                "output": "JSON"
            }
            full_url = urljoin(read_config["base_url"], "v3/place/text")

        with allure.step("步骤2：发送请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            logger.log_response(res)
            result = res.json()
            print(json.dumps(result, indent=2, ensure_ascii=False))

        with allure.step("步骤3：断言响应结果"):
            assert res.status_code == 200
            assert result["info"] == "OK"
            if "suggestion" in result:
                assert len(result["suggestion"].get("cities", [])) == 0
            assert len(result.get("pois", [])) == 0

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果", allure.attachment_type.JSON)

    @allure.story("异常用例：city为境外城市")
    @allure.title("验证城市为境外城市，返回空POI列表")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_place_text_abnormal_05(self, session, read_config):
        """当city为境外城市的逆向测试用例"""
        with allure.step("步骤1：构造city为境外城市的请求参数"):
            params = {
                "key": read_config["api_key"],
                "keywords": "餐饮服务|快餐厅|麦当劳",
                "types": "050301",
                "city": "东京市",
                "citylimit": True,
                "output": "JSON"
            }
            full_url = urljoin(read_config["base_url"], "v3/place/text")

        with allure.step("步骤2：发送请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            logger.log_response(res)
            result = res.json()
            print(json.dumps(result, indent=2, ensure_ascii=False))

        with allure.step("步骤3：断言响应结果"):
            assert res.status_code == 200
            assert result["info"] == "OK"
            if "suggestion" in result:
                assert len(result["suggestion"].get("cities", [])) > 0
            assert len(result.get("pois", [])) == 0

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果", allure.attachment_type.JSON)