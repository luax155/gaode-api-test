import pytest
import requests
from conftest import session, read_config, direction_walkingdata
from urllib.parse import urljoin
import json
import allure
from .logger import Logger

# 创建 Logger 实例
logger = Logger.create(log_file_name="logs/Record_direction_walking.log")

# 添加上下文层级标签
@allure.epic("高德地图API自动化测试")
@allure.feature("步行路径规划接口 (direction/walking)")
class TestDirectionWalking:
    """步行路径规划接口测试用例集合"""

    @allure.story("正向用例：正常步行路径规划")
    @allure.title("验证合法经纬度，返回正常步行导航结果")
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.description("""测试目标：验证步行接口接收合法经纬度时，返回正常响应结果。
前置条件：1. 高德API Key有效；2. 经纬度格式为「经度,纬度」；3. 起点和终点经纬度顺序匹配。
预期结果：1. 响应状态码200；2. status=1；3. info=OK。""")
    def test_direction_walking_normal(self, direction_walkingdata, read_config, session):
        with allure.step("步骤1：构造合法请求参数与完整URL"):
            params = {
                "origin": "104.063402,30.568744",  # 成都环球中心的经纬度
                "destination": "104.122906,30.668697",  # 成都东郊记忆经纬度
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], direction_walkingdata["walking-url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(
                url=full_url,
                params=params
            )
            result = res.json()
            logger.log_response(res)


        with allure.step("步骤3：提取结果并断言"):
            print("响应的参数如下：", json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            assert result["status"] == '1'
            assert result["info"] == "ok"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（合法经纬度）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（正常）", allure.attachment_type.JSON)

    @allure.story("异常用例：经纬度为非数字字符")
    @allure.title("验证origin/destination为非数字字符，返回参数无效提示")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_direction_walking_invalid_data_01(self, direction_walkingdata, read_config, session):
        with allure.step("步骤1：构造经纬度非法的请求参数"):
            params = {
                "origin": "104.063402,30.568744",  # 成都环球中心的经纬度
                "destination": "zmx.zmxqzm,zm.cjlcil",  # 非法：非数字字符
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], direction_walkingdata["walking-url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(
                url=full_url,
                params=params
            )
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            print("响应的参数如下：", json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            assert result["status"] == '0'
            assert result["info"] == "INVALID_PARAMS"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（经纬度非法）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（参数无效）", allure.attachment_type.JSON)

    @allure.story("异常用例：输入缺少key值")
    @allure.title("验证key参数为null，返回用户Key无效提示")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_direction_walking_invalid_key_01(self, direction_walkingdata, read_config, session):
        with allure.step("步骤1：构造key为null的请求参数"):
            params = {
                "origin": "104.063402,30.568744",  # 成都环球中心的经纬度
                "destination": "104.122906,30.668697",  # 成都东郊记忆经纬度
                "output": "JSON",
                "key": "null"  # 非法：key为null
            }
            full_url = urljoin(read_config["base_url"], direction_walkingdata["walking-url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(
                url=full_url,
                params=params
            )
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            print("响应的参数如下：", json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            assert result["status"] == '0'
            assert result["info"] == "INVALID_USER_KEY"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（key为null）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（Key无效）", allure.attachment_type.JSON)

    @allure.story("异常用例：输入错误的Key值")
    @allure.title("验证key为错误字符串，返回用户Key无效提示")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_direction_walking_invalid_key_02(self, direction_walkingdata, read_config, session):
        with allure.step("步骤1：构造key为错误值的请求参数"):
            params = {
                "origin": "104.063402,30.568744",  # 成都环球中心的经纬度
                "destination": "104.122906,30.668697",  # 成都东郊记忆经纬度
                "output": "JSON",
                "key": "abae814e98d09f0a1421846c0a80c851"  # 非法：错误的Key值
            }
            full_url = urljoin(read_config["base_url"], direction_walkingdata["walking-url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(
                url=full_url,
                params=params
            )
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            print("响应的参数如下：", json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            assert result["status"] == '0'
            assert result["info"] == "INVALID_USER_KEY"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（key错误）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（Key无效）", allure.attachment_type.JSON)

    @allure.story("异常用例：两地超过最大步行导航距离100km")
    @allure.title("验证起点终点距离超限，返回超出范围提示")
    @allure.severity(allure.severity_level.NORMAL)
    def test_direction_walking_invalid_exceed(self, direction_walkingdata, read_config, session):
        with allure.step("步骤1：构造距离超限的请求参数"):
            params = {
                "origin": "104.063402,30.568744",  # 成都环球中心的经纬度
                "destination": "108.959354,34.219842",  # 西安大雁塔经纬度（距离超限）
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], direction_walkingdata["walking-url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(
                url=full_url,
                params=params
            )
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            print("响应的参数如下：", json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            assert result["status"] == '0'
            assert result["info"] == "OVER_DIRECTION_RANGE"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（距离超限）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（超出范围）", allure.attachment_type.JSON)
