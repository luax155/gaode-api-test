import pytest
import requests
import json
from urllib.parse import urljoin
from conftest import session, read_config
from .logger import Logger
import allure

# 创建Logger实例
logger = Logger.create(log_file_name="logs/Record_place_round.log")

# 添加上下文层级标签
@allure.epic("高德地图API自动化测试")
@allure.feature("周边搜索接口 (v3/place/around)")
class TestPlaceRound:
    """高德地图周边搜索api接口测试用例"""

    @allure.story("正向用例：合法输入各个参数")
    @allure.title("验证合法经纬度、关键词和POI编码，返回正常周边POI结果")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_place_round_normal_01(self, session, read_config):
        """合法输入各个参数的正常测试用例"""
        with allure.step("步骤1：构造合法请求参数与完整URL"):
            params = {
                "location": "103.731471,29.559818", # 成都理工大学南门坐标
                "keywords": "餐饮服务|中餐厅",
                "types": "050100",
                "city": "511100",
                "radius": "1000",
                "sortrule": "weight",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], "/v3/place/around")

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            assert res.status_code == 200
            assert result["status"] == '1'
            assert result["info"] == "OK"
            print(json.dumps(result, indent=2, ensure_ascii=False))

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（合法输入）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（正常）", allure.attachment_type.JSON)

    @allure.story("正向用例：边界值法当radius为50000")
    @allure.title("验证radius为最大边界值50000，返回正常响应")
    @allure.severity(allure.severity_level.NORMAL)
    def test_place_round_normal_03(self, session, read_config):
        """边界值法当radius为50000时候的正向测试用例"""
        with allure.step("步骤1：构造radius为50000的请求参数"):
            params = {
                "location": "103.731471,29.559818",
                "keywords": "餐饮服务|中餐厅",
                "types": "050100",
                "city": "511100",
                "radius": "50000",
                "sortrule": "weight",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], "/v3/place/around")

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            assert res.status_code == 200
            assert result["status"] == '1'
            assert result["info"] == "OK"
            assert len(result.get("keyword", [])) == 0
            assert len(result.get("cities", [])) == 0
            assert len(result.get("pois", [])) != 0 # 当types为非合法参数时候响应的pois为空
            print(json.dumps(result, indent=2, ensure_ascii=False))

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（radius=50000）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（正常）", allure.attachment_type.JSON)

    @allure.story("异常用例：city为非法参数")
    @allure.title("验证city为'？？？？'，返回空的keyword和cities，但pois不为空")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_place_round_abnormal_04(self, session, read_config):
        """city为非法参数时候的逆向测试用例"""
        with allure.step("步骤1：构造city为非法字符的请求参数"):
            params = {
                "location": "103.731471,29.559818",
                "keywords": "餐饮服务|中餐厅",
                "types": "050100",
                "city": "？？？？",
                "radius": "1000",
                "sortrule": "weight",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], "/v3/place/around")

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            assert res.status_code == 200
            assert result["status"] == '1'
            assert result["info"] == "OK"
            assert len(result.get("keyword", [])) == 0
            assert len(result.get("cities", [])) == 0
            assert len(result.get("pois", [])) > 0 # 当city为非法参数时候响应的pois不为空
            print(json.dumps(result, indent=2, ensure_ascii=False))

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（city非法）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（pois不为空）", allure.attachment_type.JSON)

    @allure.story("异常用例：city为非法参数")
    @allure.title("验证city为'***&**'，返回空的keyword和cities，但pois不为空")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_place_round_abnormal_05(self, session, read_config):
        """city为非法参数时候的逆向测试用例"""
        with allure.step("步骤1：构造city为特殊字符的请求参数"):
            params = {
                "location": "103.731471,29.559818",
                "keywords": "餐饮服务|中餐厅",
                "types": "050100",
                "city": "***&**",
                "radius": "1000",
                "sortrule": "weight",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], "/v3/place/around")

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            assert res.status_code == 200
            assert result["status"] == '1'
            assert result["info"] == "OK"
            assert len(result.get("keyword", [])) == 0
            assert len(result.get("cities", [])) == 0
            assert len(result.get("pois", [])) > 0 # 当city为非法参数时候响应的pois不为空
            print(json.dumps(result, indent=2, ensure_ascii=False))

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（city非法）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（pois不为空）", allure.attachment_type.JSON)

    @allure.story("异常用例：radius为非法参数")
    @allure.title("验证radius为'@@@@@'，返回空的keyword和cities，但pois不为空")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_place_round_abnormal_06(self, session, read_config):
        """radius为非法参数时候的逆向测试用例"""
        with allure.step("步骤1：构造radius为非法字符的请求参数"):
            params = {
                "location": "103.731471,29.559818",
                "keywords": "餐饮服务|中餐厅",
                "types": "050100",
                "city": "511100",
                "radius": "@@@@@",
                "sortrule": "weight",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], "/v3/place/around")

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            assert res.status_code == 200
            assert result["status"] == '1'
            assert result["info"] == "OK"
            assert len(result.get("keyword", [])) == 0
            assert len(result.get("cities", [])) == 0
            assert len(result.get("pois", [])) > 0 # 当radius为非法参数时候响应的pois不为空
            print(json.dumps(result, indent=2, ensure_ascii=False))

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（radius非法）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（pois不为空）", allure.attachment_type.JSON)

    @allure.story("异常用例：缺少高德apiKey")
    @allure.title("验证缺失key参数，返回用户Key无效提示")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_place_round_abnormal_07(self, session, read_config):
        """缺少高德apiKey的逆向测试用例"""
        with allure.step("步骤1：构造缺失key的请求参数"):
            params = {
                "location": "103.731471,29.559818",
                "keywords": "餐饮服务|中餐厅",
                "types": "050100",
                "city": "511100",
                "radius": "1000",
                "sortrule": "weight"
                # 缺失key参数
            }
            full_url = urljoin(read_config["base_url"], "/v3/place/around")

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            assert res.status_code == 200
            assert result["status"] == '0'
            assert result["info"] == "INVALID_USER_KEY"
            print(json.dumps(result, indent=2, ensure_ascii=False))

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（缺失key）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（Key无效）", allure.attachment_type.JSON)