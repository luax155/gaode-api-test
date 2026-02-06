import pytest
import requests
from conftest import session, read_config, get_district
import json
from urllib.parse import urljoin
from .logger import Logger
import allure

# 创建 Logger 实例
logger = Logger.create(log_file_name="logs/Record_get_district.log")

# 添加上下文层级标签
@allure.epic("高德地图API自动化测试")
@allure.feature("行政区域查询接口 (config/district)")
class TestGetDistrict:
    """查询行政区域用例测试"""

    @allure.story("正向用例：正常查询行政区域")
    @allure.title("验证合法关键词，返回正常行政区域信息")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_get_district_normal(self, read_config, get_district, session):
        """正向用例查询_正常查询行政区域"""
        with allure.step("步骤1：构造合法请求参数与完整URL"):
            params = {
                "keywords": "四川",
                "subdistrict": "2",
                "page": "1",
                "extensions": "base",
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], get_district["district_url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            print("响应的参数为:", json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            assert result["status"] == "1"
            assert result["info"] == "OK"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（正常查询）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（正常）", allure.attachment_type.JSON)

    @allure.story("异常用例：关键词为非中国行政区域")
    @allure.title("验证关键词为'旧金山'，返回正常响应（接口可能返回空结果）")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_district_invalid_01(self, read_config, get_district, session):
        """keywords为其他不为中国行政区域的非法参数的逆向测试用例"""
        with allure.step("步骤1：构造关键词非法的请求参数"):
            params = {
                "keywords": "旧金山",
                "subdistrict": "2",
                "page": "1",
                "extensions": "base",
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], get_district["district_url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            print("响应的参数为:", json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            assert result["status"] == "1"
            assert result["info"] == "OK"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（关键词非法）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（正常）", allure.attachment_type.JSON)

    @allure.story("异常用例：subdistrict为非法数字")
    @allure.title("验证subdistrict为'4'，返回正常响应（接口可能忽略或降级处理）")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_district_invalid_02(self, read_config, get_district, session):
        """subdistrict不为规定的(0,1,2,3)的非法数字"""
        with allure.step("步骤1：构造subdistrict非法的请求参数"):
            params = {
                "keywords": "成都市",
                "subdistrict": "4",
                "page": "1",
                "extensions": "base",
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], get_district["district_url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            print("响应的参数为:", json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            assert result["status"] == "1"
            assert result["info"] == "OK"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（subdistrict非法）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（正常）", allure.attachment_type.JSON)

    @allure.story("异常用例：subdistrict为非法数字（重复用例）")
    @allure.title("验证subdistrict为'4'，返回正常响应（接口可能忽略或降级处理）")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_district_invalid_03(self, read_config, get_district, session):
        """subdistrict不为规定的(0,1,2,3)的非法数字"""
        with allure.step("步骤1：构造subdistrict非法的请求参数"):
            params = {
                "keywords": "成都市",
                "subdistrict": "4",
                "page": "1",
                "extensions": "base",
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], get_district["district_url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            print("响应的参数为:", json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            assert result["status"] == "1"
            assert result["info"] == "OK"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（subdistrict非法）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（正常）", allure.attachment_type.JSON)

    @allure.story("异常用例：key值缺少")
    @allure.title("验证缺失key参数，返回用户Key无效提示")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_district_invalid_030(self, read_config, get_district, session):
        """key值缺少的逆向测试用例"""
        with allure.step("步骤1：构造缺失key的请求参数"):
            params = {
                "keywords": "成都市",
                "subdistrict": "2",
                "page": "1",
                "extensions": "base"
                # 缺失key参数
            }
            full_url = urljoin(read_config["base_url"], get_district["district_url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            print("响应的参数为:", json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            assert result["status"] == "0"
            assert result["info"] == "INVALID_USER_KEY"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（缺失key）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（Key无效）", allure.attachment_type.JSON)