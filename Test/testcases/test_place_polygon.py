import pytest
import requests
import json
from urllib.parse import urljoin
from conftest import session, read_config
from .logger import Logger
import allure  # 导入allure

# 初始化日志
logger = Logger.create(log_file_name="logs/Record_place_polygon.log")

# 项目级Allure标签，和其他高德接口保持一致
@allure.epic("高德地图API自动化测试")
@allure.feature("多边形搜索接口 (v3/place/polygon)")
class TestPolygonPlace:  # 修正类名命名规范：驼峰式
    """高德地图多边形搜索api接口测试用例"""

    @allure.story("正向用例：输入合法参数查询多边形内POI")
    @allure.title("验证合法多边形+关键词+POI编码，返回正常POI结果")
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.description("""测试目标：验证多边形搜索接口接收合法多边形坐标、匹配的关键词和POI编码，返回正常响应
前置条件：1. 高德API Key有效；2. 多边形坐标为合法经纬度且闭合；3. keywords与types匹配
预期结果：1. 响应状态码200；2. status=1、info=OK；3. 返回有效POI数据""")
    def test_get_polygonplace_normal(self, session, read_config):
        with allure.step("步骤1：构造合法的多边形搜索请求参数"):
            params = {
                "polygon": "103.9458,30.6636|104.0925,30.6636|104.0925,30.5753|103.9458,30.5753|103.9458,30.6636",
                "keywords": "餐饮服务|中餐厅|广东菜",
                "types": "050103",
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], "/v3/place/polygon")

        with allure.step("步骤2：发送GET请求并记录请求/响应日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：接口响应断言"):
            assert res.status_code == 200
            assert result["status"] == '1'
            assert result["info"] == "OK"
            print(json.dumps(result, indent=2, ensure_ascii=False))

        with allure.step("步骤4：添加请求/响应附件到Allure报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（合法多边形+匹配关键词）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（正常返回POI）", allure.attachment_type.JSON)

    @allure.story("异常用例：polygon为非法经纬度格式")
    @allure.title("验证多边形坐标含非法字符，返回空结果集")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_polygonplace_abnormal_01(self, session, read_config):
        with allure.step("步骤1：构造polygon含非法字符的请求参数"):
            params = {
                "polygon": "zzc.vzv30.6636|104.vzvz,30.6636|104.zvzv,30.5753|103.zvvz,30.zvzv|103.zvvv,30.zvzv",
                "keywords": "餐饮服务|中餐厅|广东菜",
                "types": "050103",
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], "/v3/place/polygon")

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：接口响应断言"):
            assert res.status_code == 200
            assert result["status"] == '1'
            assert result["info"] == "OK"
            assert len(result.get("keywords", [])) == 0
            print(json.dumps(result, indent=2, ensure_ascii=False))

        with allure.step("步骤4：添加请求/响应附件到Allure报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（polygon非法格式）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（空结果集）", allure.attachment_type.JSON)

    @allure.story("异常用例：keywords与types编码不匹配")
    @allure.title("验证餐饮关键词匹配汽车维修POI编码，返回空结果集")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_polygonplace_abnormal_02(self, session, read_config):
        with allure.step("步骤1：构造关键词与POI编码不匹配的请求参数"):
            params = {
                "polygon": "103.9458,30.6636|104.0925,30.6636|104.0925,30.5753|103.9458,30.5753|103.9458,30.6636",
                "keywords": "餐饮服务|中餐厅|广东菜",
                "types": "035000",  # 汽车维修货车维修编码
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], "/v3/place/polygon")

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：接口响应断言"):
            assert res.status_code == 200
            assert result["status"] == '1'
            assert result["info"] == "OK"
            assert len(result.get("keywords", [])) == 0
            assert len(result.get("cities", [])) == 0
            print(json.dumps(result, indent=2, ensure_ascii=False))

        with allure.step("步骤4：添加请求/响应附件到Allure报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（keywords与types不匹配）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（空结果集）", allure.attachment_type.JSON)

    @allure.story("异常用例：keywords为非法无意义字符")
    @allure.title("验证关键词为无意义字符，返回空结果集")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_polygonplace_abnormal_03(self, session, read_config):
        with allure.step("步骤1：构造keywords为非法字符的请求参数"):
            params = {
                "polygon": "103.9458,30.6636|104.0925,30.6636|104.0925,30.5753|103.9458,30.5753|103.9458,30.6636",
                "keywords": "打怪兽升级|怪兽|升级",
                "types": "035000",  # 汽车维修货车维修编码
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], "/v3/place/polygon")

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：接口响应断言"):
            assert res.status_code == 200
            assert result["status"] == '1'
            assert result["info"] == "OK"
            assert len(result.get("keywords", [])) == 0
            assert len(result.get("cities", [])) == 0
            print(json.dumps(result, indent=2, ensure_ascii=False))

        with allure.step("步骤4：添加请求/响应附件到Allure报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（keywords非法）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（空结果集）", allure.attachment_type.JSON)

    @allure.story("异常用例：types为不存在的POI编码")
    @allure.title("验证types为无效POI编码，返回空结果集")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_polygonplace_abnormal_04(self, session, read_config):
        with allure.step("步骤1：构造types为无效POI编码的请求参数"):
            params = {
                "polygon": "103.9458,30.6636|104.0925,30.6636|104.0925,30.5753|103.9458,30.5753|103.9458,30.6636",
                "keywords": "餐饮服务|中餐厅|广东菜",
                "types": "222222",  # 输入不存在的POI编码类型
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], "/v3/place/polygon")

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：接口响应断言"):
            assert res.status_code == 200
            assert result["status"] == '1'
            assert result["info"] == "OK"
            assert len(result.get("keywords", [])) == 0
            assert len(result.get("cities", [])) == 0
            print(json.dumps(result, indent=2, ensure_ascii=False))

        with allure.step("步骤4：添加请求/响应附件到Allure报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（types为无效POI编码）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（空结果集）", allure.attachment_type.JSON)

    @allure.story("异常用例：keywords和types均为非法参数")
    @allure.title("验证关键词+POI编码均非法，返回空结果集")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_polygonplace_abnormal_05(self, session, read_config):
        with allure.step("步骤1：构造keywords和types均非法的请求参数"):
            params = {
                "polygon": "103.9458,30.6636|104.0925,30.6636|104.0925,30.5753|103.9458,30.5753|103.9458,30.6636",
                "keywords": "打怪兽升级|怪兽|升级",
                "types": "222222",  # 输入不存在的POI编码类型
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], "/v3/place/polygon")

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：接口响应断言"):
            assert res.status_code == 200
            assert result["status"] == '1'
            assert result["info"] == "OK"
            assert len(result.get("keywords", [])) == 0
            assert len(result.get("cities", [])) == 0
            print(json.dumps(result, indent=2, ensure_ascii=False))

        with allure.step("步骤4：添加请求/响应附件到Allure报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（keywords+types均非法）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（空结果集）", allure.attachment_type.JSON)

    @allure.story("异常用例：polygon+keywords+types均为非法参数")
    @allure.title("验证多边形+关键词+POI编码均非法，返回空结果集")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_polygonplace_abnormal_06(self, session, read_config):
        with allure.step("步骤1：构造多边形+关键词+POI编码均非法的请求参数"):
            params = {
                "polygon": "zzc.vzv30.6636|104.vzvz,30.6636|104.zvzv,30.5753|103.zvvz,30.zvzv|103.zvvv,30.zvzv",
                "keywords": "打怪兽升级|怪兽|升级",
                "types": "222222",  # 输入不存在的POI编码类型
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], "/v3/place/polygon")

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：接口响应断言"):
            assert res.status_code == 200
            assert result["status"] == '1'
            assert result["info"] == "OK"
            assert len(result.get("keywords", [])) == 0
            assert len(result.get("cities", [])) == 0
            print(json.dumps(result, indent=2, ensure_ascii=False))

        with allure.step("步骤4：添加请求/响应附件到Allure报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（polygon+keywords+types均非法）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（空结果集）", allure.attachment_type.JSON)

    @allure.story("异常用例：缺失API Key参数")
    @allure.title("验证缺少key值，返回用户Key无效提示")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_get_polygonplace_abnormal_07(self, session, read_config):
        with allure.step("步骤1：构造缺失key值的请求参数"):
            params = {
                "polygon": "103.9458,30.6636|104.0925,30.6636|104.0925,30.5753|103.9458,30.5753|103.9458,30.6636",
                "keywords": "餐饮服务|中餐厅|广东菜",
                "types": "050103",
                "output": "JSON"
            }
            full_url = urljoin(read_config["base_url"], "/v3/place/polygon")

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：接口响应断言"):
            assert res.status_code == 200
            assert result["status"] == '0'
            assert result["info"] == "INVALID_USER_KEY"
            print(json.dumps(result, indent=2, ensure_ascii=False))

        with allure.step("步骤4：添加请求/响应附件到Allure报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（缺失key值）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（Key无效）", allure.attachment_type.JSON)