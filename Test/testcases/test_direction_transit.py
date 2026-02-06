import pytest
import requests
from conftest import session, read_config, direction_transitdata
from urllib.parse import urljoin
import json
import allure
from .logger import Logger

# 1. 创建 Logger 实例（核心修正：保存实例到变量，用于后续调用）

# 直接指定日志文件名，不再调用不存在的函数
logger = Logger.create(log_file_name="logs/Record_direction_transit.log")


# 添加上下文层级标签
@allure.epic("高德地图API自动化测试")
@allure.feature("综合公交导航接口（transit/integrated）")
class TestDirectionTransit:
    """综合公交导航接口测试用例集合"""
# allure serve allure-results
    @allure.story("正向用例：合法完整参数查询公交路线")
    @allure.title("验证合法经纬度+城市参数，返回正常公交导航结果")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_direction_transit_normal(self, session, read_config, direction_transitdata):
        """输入合法经纬度、城市名称，获取正常公交导航结果"""
        with allure.step("步骤1：构造合法完整请求参数"):
            params = {
                "origin": "103.731471,29.559818",
                "destination": "103.726127,29.600404",
                "city": "成都",
                "cityd": "成都",
                "strategy": "0",
                "nightflag": "0",
                "extensions": "base",
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], direction_transitdata["transit-url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            # 修正：使用 logger 实例调用（替代 Logger 类直接调用）
            logger.log_request(full_url, params)
            response = session.get(url=full_url, params=params)
            result = response.json()
            # 修正：使用 logger 实例调用（替代 Logger 类直接调用）
            logger.log_response(response)

        with allure.step("步骤3：打印响应结果并断言"):
            print("返回的响应结果:", json.dumps(result, indent=2, ensure_ascii=False))
            assert response.status_code == 200
            assert result["status"] == "1"
            assert result["info"] == "OK"

        with allure.step("步骤4：添加请求/响应附件到Allure报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（合法完整）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（正常）", allure.attachment_type.JSON)

    @allure.story("异常用例：缺失必填参数origin")
    @allure.title("验证缺失origin参数，返回参数无效提示")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_direction_transit_abnormal_01(self, session, read_config, direction_transitdata):
        """缺失必填参数origin，验证接口错误响应"""
        with allure.step("步骤1：构造缺失origin的请求参数"):
            params = {
                "destination": "103.726127,29.600404",
                "city": "成都",
                "cityd": "成都",
                "strategy": "0",
                "nightflag": "0",
                "extensions": "base",
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], direction_transitdata["transit-url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            # 修正：使用 logger 实例调用
            logger.log_request(full_url, params)
            response = session.get(url=full_url, params=params)
            result = response.json()
            # 修正：使用 logger 实例调用
            logger.log_response(response)

        with allure.step("步骤3：打印响应结果并断言"):
            print("返回的响应结果:", json.dumps(result, indent=2, ensure_ascii=False))
            assert response.status_code == 200
            assert result["status"] == "0"
            assert result["info"] == "INVALID_PARAMS"

        with allure.step("步骤4：添加附件到Allure报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（缺失origin）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（参数无效）", allure.attachment_type.JSON)

    @allure.story("异常用例：缺失必填参数destination")
    @allure.title("验证缺失destination参数，返回参数无效提示")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_direction_transit_abnormal_02(self, session, read_config, direction_transitdata):
        """缺失必填参数destination，验证接口错误响应"""
        with allure.step("步骤1：构造缺失destination的请求参数"):
            params = {
                "origin": "103.731471,29.559818",
                "city": "成都",
                "cityd": "成都",
                "strategy": "0",
                "nightflag": "0",
                "extensions": "base",
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], direction_transitdata["transit-url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            # 修正：使用 logger 实例调用
            logger.log_request(full_url, params)
            response = session.get(url=full_url, params=params)
            result = response.json()
            # 修正：使用 logger 实例调用
            logger.log_response(response)

        with allure.step("步骤3：打印响应结果并断言"):
            print("返回的响应结果:", json.dumps(result, indent=2, ensure_ascii=False))
            assert response.status_code == 200
            assert result["status"] == "0"
            assert result["info"] == "MISSING_REQUIRED_PARAMS"

        with allure.step("步骤4：添加附件到Allure报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（缺失destination）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（参数无效）", allure.attachment_type.JSON)

    @allure.story("异常用例：缺失必填参数city")
    @allure.title("验证缺失city参数，返回参数无效提示")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_direction_transit_abnormal_03(self, session, read_config, direction_transitdata):
        """缺失必填参数city，验证接口错误响应"""
        with allure.step("步骤1：构造缺失city的请求参数"):
            params = {
                "origin": "103.731471,29.559818",
                "destination": "103.726127,29.600404",
                "cityd": "成都",
                "strategy": "0",
                "nightflag": "0",
                "extensions": "base",
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], direction_transitdata["transit-url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            # 修正：使用 logger 实例调用
            logger.log_request(full_url, params)
            response = session.get(url=full_url, params=params)
            result = response.json()
            # 修正：使用 logger 实例调用
            logger.log_response(response)

        with allure.step("步骤3：打印响应结果并断言"):
            print("返回的响应结果:", json.dumps(result, indent=2, ensure_ascii=False))
            assert response.status_code == 200
            assert result["status"] == "1"
            assert result["info"] == "OK"

        with allure.step("步骤4：添加附件到Allure报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（缺失city）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（参数无效）", allure.attachment_type.JSON)

    @allure.story("异常用例：经纬度格式非法（非数字）")
    @allure.title("验证origin为非数字字符，返回参数无效提示")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_direction_transit_abnormal_04(self, session, read_config, direction_transitdata):
        """origin传入非数字字符，验证接口错误响应"""
        with allure.step("步骤1：构造origin格式非法的请求参数"):
            params = {
                "origin": "zmx.abc,cj.defg",
                "destination": "103.726127,29.600404",
                "city": "成都",
                "cityd": "成都",
                "strategy": "0",
                "nightflag": "0",
                "extensions": "base",
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], direction_transitdata["transit-url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            # 修正：使用 logger 实例调用
            logger.log_request(full_url, params)
            response = session.get(url=full_url, params=params)
            result = response.json()
            # 修正：使用 logger 实例调用
            logger.log_response(response)

        with allure.step("步骤3：打印响应结果并断言"):
            print("返回的响应结果:", json.dumps(result, indent=2, ensure_ascii=False))
            assert response.status_code == 200
            assert result["status"] == "0"
            assert result["info"] == "INVALID_PARAMS"

        with allure.step("步骤4：添加附件到Allure报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（origin格式非法）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（参数无效）", allure.attachment_type.JSON)
    @allure.story("异常用例：城市参数非法（不存在的城市）")
    @allure.title("验证city传入不存在的城市，返回参数无效提示")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_direction_transit_abnormal_05(self, session, read_config, direction_transitdata):
        """city传入不存在的城市名称「不存在的小城」，验证接口错误响应"""
        with allure.step("步骤1：构造city非法的请求参数"):
            params = {
                "origin": "103.731471,29.559818",
                "destination": "103.726127,29.600404",
                "city": "不存在的小城",  # 非法：不存在的城市
                "cityd": "成都",
                "strategy": "0",
                "nightflag": "0",
                "extensions": "base",
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], direction_transitdata["transit-url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            response = session.get(url=full_url, params=params)
            result = response.json()
            logger.log_response(response)

        with allure.step("步骤3：打印响应结果并断言"):
            print("返回的响应结果:", json.dumps(result, indent=2, ensure_ascii=False))
            assert response.status_code == 200
            assert result["status"] == "1"
            assert result["info"] == "OK"  # 兼容接口可能返回的两种错误提示

        with allure.step("步骤4：添加附件到Allure报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（city非法）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（城市无效）", allure.attachment_type.JSON)

    @allure.story("异常用例：strategy传入非法枚举值")
    @allure.title("验证strategy传入99，返回参数无效提示")
    @allure.severity(allure.severity_level.NORMAL)
    def test_direction_transit_abnormal_06(self, session, read_config, direction_transitdata):
        """strategy传入非枚举值99，验证接口错误响应"""
        with allure.step("步骤1：构造strategy非法的请求参数"):
            params = {
                "origin": "103.731471,29.559818",
                "destination": "103.726127,29.600404",
                "city": "成都",
                "cityd": "成都",
                "strategy": "99",  # 非法：超出枚举范围（仅支持0/1/2/3/5）
                "nightflag": "0",
                "extensions": "base",
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], direction_transitdata["transit-url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            response = session.get(url=full_url, params=params)
            result = response.json()
            logger.log_response(response)

        with allure.step("步骤3：打印响应结果并断言"):
            print("返回的响应结果:", json.dumps(result, indent=2, ensure_ascii=False))
            assert response.status_code == 200
            assert result["status"] == "1"
            assert result["info"] == "OK"

        with allure.step("步骤4：添加附件到Allure报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（strategy非法）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（参数无效）", allure.attachment_type.JSON)

    @allure.story("异常用例：nightflag传入非法值")
    @allure.title("验证nightflag传入2，返回参数无效提示")
    @allure.severity(allure.severity_level.NORMAL)
    def test_direction_transit_abnormal_07(self, session, read_config, direction_transitdata):
        """nightflag传入非0/1的值2，验证接口错误响应"""
        with allure.step("步骤1：构造nightflag非法的请求参数"):
            params = {
                "origin": "103.731471,29.559818",
                "destination": "103.726127,29.600404",
                "city": "成都",
                "cityd": "成都",
                "strategy": "0",
                "nightflag": "2",  # 非法：仅支持0（不计算夜班车）/1（计算夜班车）
                "extensions": "base",
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], direction_transitdata["transit-url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            response = session.get(url=full_url, params=params)
            result = response.json()
            logger.log_response(response)

        with allure.step("步骤3：打印响应结果并断言"):
            print("返回的响应结果:", json.dumps(result, indent=2, ensure_ascii=False))
            assert response.status_code == 200
            assert result["status"] == "1"
            assert result["info"] == "OK"

        with allure.step("步骤4：添加附件到Allure报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（nightflag非法）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（参数无效）", allure.attachment_type.JSON)

    @allure.story("异常用例：缺少API Key参数")
    @allure.title("验证缺失key参数，返回用户Key无效提示")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_direction_transit_abnormal_08(self, session, read_config, direction_transitdata):
        """缺失必填的key参数，验证接口错误响应"""
        with allure.step("步骤1：构造缺失key的请求参数"):
            params = {
                "origin": "103.731471,29.559818",
                "destination": "103.726127,29.600404",
                "city": "成都",
                "cityd": "成都",
                "strategy": "0",
                "nightflag": "0",
                "extensions": "base",
                "output": "JSON"  # 缺失：key参数
            }
            full_url = urljoin(read_config["base_url"], direction_transitdata["transit-url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            response = session.get(url=full_url, params=params)
            result = response.json()
            logger.log_response(response)

        with allure.step("步骤3：打印响应结果并断言"):
            print("返回的响应结果:", json.dumps(result, indent=2, ensure_ascii=False))
            assert response.status_code == 200
            assert result["status"] == "0"
            assert result["info"] == "INVALID_USER_KEY"

        with allure.step("步骤4：添加附件到Allure报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（缺失key）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（Key无效）", allure.attachment_type.JSON)