import pytest
import requests
from conftest import session, read_config, distance_measurement
from urllib.parse import urljoin
import json
import allure
from .logger import Logger

# 创建 Logger 实例
logger = Logger.create(log_file_name="logs/Record_distance_measurement.log")

# 添加上下文层级标签
@allure.epic("高德地图API自动化测试")
@allure.feature("两地距离测量接口 (distance/measurement)")
class TestDistanceMeasurement:
    """两地距离测量接口测试用例集合"""

    @allure.story("正向用例：中国境内合法经纬度的直线距离测量")
    @allure.title("验证合法经纬度，返回正常直线距离测量结果")
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.description("""测试目标：验证距离接口接收合法经纬度，type=0（直线距离）时，返回正常响应结果。
前置条件：1. 高德API Key有效；2. 经纬度格式为「经度,纬度」；3. 起点和终点经纬度顺序匹配。
预期结果：1. 响应状态码200；2. status=1；3. info=OK。""")
    def test_distance_measurement_normal_01(self, session, read_config, distance_measurement):
        with allure.step("步骤1：构造合法请求参数与完整URL"):
            params = {
                "origins": "104.0667,30.6667",  # 成都武侯区经纬度
                "destination": "103.7661,29.5523",  # 乐山市中区经纬度
                "type": "0",
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], distance_measurement["distance_url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            print("响应的参数为：", json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            assert result["status"] == "1"
            assert result["info"] == "OK"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（直线距离）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（正常）", allure.attachment_type.JSON)

    @allure.story("正向用例：中国境内合法经纬度的驾车路线距离测量")
    @allure.title("验证合法经纬度，返回正常驾车路线距离测量结果")
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.description("""测试目标：验证距离接口接收合法经纬度，type=1（驾车路线距离）时，返回正常响应结果。
前置条件：1. 高德API Key有效；2. 经纬度格式为「经度,纬度」；3. 起点和终点经纬度顺序匹配。
预期结果：1. 响应状态码200；2. status=1；3. info=OK。""")
    def test_distance_measurement_normal_02(self, session, read_config, distance_measurement):
        with allure.step("步骤1：构造合法请求参数与完整URL"):
            params = {
                "origins": "104.0667,30.6667",  # 成都武侯区经纬度
                "destination": "103.7661,29.5523",  # 乐山市中区经纬度
                "type": "1",
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], distance_measurement["distance_url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            print("响应的参数为：", json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            assert result["status"] == "1"
            assert result["info"] == "OK"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（驾车距离）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（正常）", allure.attachment_type.JSON)

    @allure.story("正向用例：中国境内合法经纬度的步行路线距离测量")
    @allure.title("验证合法经纬度，返回正常步行路线距离测量结果")
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.description("""测试目标：验证距离接口接收合法经纬度，type=3（步行路线距离）时，返回正常响应结果。
前置条件：1. 高德API Key有效；2. 经纬度格式为「经度,纬度」；3. 起点和终点经纬度顺序匹配。
预期结果：1. 响应状态码200；2. status=1；3. info=OK。""")
    def test_distance_measurement_normal_03(self, session, read_config, distance_measurement):
        with allure.step("步骤1：构造合法请求参数与完整URL"):
            params = {
                "origins": "104.065861,30.657401",  # 成都武侯区经纬度
                "destination": "104.078560,30.656390",  # 乐山市中区经纬度
                "type": "3",
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], distance_measurement["distance_url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            print("响应的参数为：", json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            assert result["status"] == "1"
            assert result["info"] == "OK"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（步行距离）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（正常）", allure.attachment_type.JSON)

    @allure.story("异常用例：起始地经纬度为空")
    @allure.title("验证origins为空字符串，返回参数缺失提示")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_distance_measurement_abnormal_01(self, session, read_config, distance_measurement):
        with allure.step("步骤1：构造origins为空的请求参数"):
            params = {
                "origins": "",  # 空经纬度
                "destination": "104.078560,30.656390",  # 乐山市中区经纬度
                "type": "0",
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], distance_measurement["distance_url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            print("响应的参数为：", json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            assert result["status"] == "0"
            assert result["info"] == "MISSING_REQUIRED_PARAMS"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（origins为空）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（参数缺失）", allure.attachment_type.JSON)

    @allure.story("异常用例：目的地经纬度为空")
    @allure.title("验证destination为空字符串，返回参数缺失提示")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_distance_measurement_abnormal_02(self, session, read_config, distance_measurement):
        with allure.step("步骤1：构造destination为空的请求参数"):
            params = {
                "origins": "104.065861,30.657401",  # 成都武侯区经纬度
                "destination": "",  # 空经纬度
                "type": "0",
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], distance_measurement["distance_url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            print("响应的参数为：", json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            assert result["status"] == "0"
            assert result["info"] == "MISSING_REQUIRED_PARAMS"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（destination为空）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（参数缺失）", allure.attachment_type.JSON)

    @allure.story("异常用例：type类型超出(0,1,3)的范围")
    @allure.title("验证type为非法值'@'，返回参数无效提示")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_distance_measurement_abnormal_03(self, session, read_config, distance_measurement):
        with allure.step("步骤1：构造type非法的请求参数"):
            params = {
                "origins": "104.0667,30.6667",  # 成都武侯区经纬度
                "destination": "104.0667,30.6667",  # 乐山市中区经纬度
                "type": "@",  # 非法类型
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], distance_measurement["distance_url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            print("响应的参数为：", json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            assert result["status"] == "1"
            assert result["info"] == "OK"


        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（type非法）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（参数无效）", allure.attachment_type.JSON)

    @allure.story("异常用例：输入的经纬度为非数字的其他字符")
    @allure.title("验证origins/destination为非数字字符，返回参数无效提示")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_distance_measurement_abnormal_04(self, session, read_config, distance_measurement):
        with allure.step("步骤1：构造经纬度非法的请求参数"):
            params = {
                "origins": "zvx.fsasfs,zx.cssc",  # 非法经纬度
                "destination": "xzz.zccz,cz.sscs",  # 非法经纬度
                "type": "@",  # 非法类型
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], distance_measurement["distance_url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            print("响应的参数为：", json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            assert result["status"] == "0"
            assert result["info"] == "INVALID_PARAMS"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（经纬度非法）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（参数无效）", allure.attachment_type.JSON)

    @allure.story("异常用例：缺少高德API Key")
    @allure.title("验证缺失key参数，返回用户Key无效提示")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_distance_measurement_abnormal_05(self, session, read_config, distance_measurement):
        with allure.step("步骤1：构造缺失key的请求参数"):
            params = {
                "origins": "104.0667,30.6667",  # 成都武侯区经纬度
                "destination": "104.0667,30.6667",  # 乐山市中区经纬度
                "type": "1",
                "output": "JSON"  # 缺失key参数
            }
            full_url = urljoin(read_config["base_url"], distance_measurement["distance_url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            print("响应的参数为：", json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            assert result["status"] == "0"
            assert result["info"] == "INVALID_USER_KEY"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（缺失key）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（Key无效）", allure.attachment_type.JSON)