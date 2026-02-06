import pytest
import requests
import json
from urllib.parse import urljoin
from conftest import session, read_config
from .logger import Logger
import allure

# 创建 Logger 实例
logger = Logger.create(log_file_name="logs/Record_grasproad.log")

# 添加上下文层级标签
@allure.epic("高德地图API自动化测试")
@allure.feature("轨迹纠偏接口 (v4/grasproad/driving)")
class TestGrasproad:
    """高德轨迹纠偏api接口测试用例"""

    @allure.story("正向用例：正常输入各种参数")
    @allure.title("验证合法轨迹数据，返回纠偏后的坐标点")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_grasproad_driving(self, session, read_config):
        """正常输入各种参数的正向测试用例"""
        with allure.step("步骤1：构造Query参数"):
            params = {
                "key": read_config["api_key"]
            }

        with allure.step("步骤2：构造Body数据（JSONArray）"):
            # 示例: 成都金融城到天府广场的一段模拟轨迹
            body_data = [
                {"x": 104.076544, "y": 30.581039, "sp": 60, "ag": 270, "tm": 1677840000},
                {"x": 104.075211, "y": 30.580892, "sp": 62, "ag": 275, "tm": 1677840005},
                {"x": 104.073878, "y": 30.580745, "sp": 61, "ag": 280, "tm": 1677840010},
                {"x": 104.072545, "y": 30.580598, "sp": 59, "ag": 285, "tm": 1677840015},
                {"x": 104.071212, "y": 30.580451, "sp": 58, "ag": 290, "tm": 1677840020},
                {"x": 104.069879, "y": 30.580304, "sp": 57, "ag": 295, "tm": 1677840025},
                {"x": 104.068546, "y": 30.580157, "sp": 56, "ag": 300, "tm": 1677840030},
                {"x": 104.067213, "y": 30.580010, "sp": 55, "ag": 305, "tm": 1677840035},
                {"x": 104.065880, "y": 30.572383, "sp": 54, "ag": 310, "tm": 1677840040},
                {"x": 104.065470, "y": 30.564756, "sp": 53, "ag": 315, "tm": 1677840045}
            ]

        with allure.step("步骤3：发送POST请求并记录日志"):
            full_url = urljoin(read_config["base_url"], "/v4/grasproad/driving")
            headers = {"Content-Type": "application/json"}
            logger.log_request(full_url, params)
            logger.logger.info(f"请求体: {json.dumps(body_data, ensure_ascii=False, indent=2)}")# 记录请求体
            res = session.post(
                url=full_url,
                params=params,
                headers=headers,
                data=json.dumps(body_data)
            )
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤4：提取结果并断言"):
            print(json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            assert "application/json" in res.headers.get("Content-Type", "")
            assert result.get("errcode") == 0  # 0 表示成功
            assert "data" in result
            assert "points" in result["data"]  # 纠偏后的坐标点

        with allure.step("步骤5：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（Query）", allure.attachment_type.JSON)
            allure.attach(json.dumps(body_data, ensure_ascii=False, indent=2), "请求体（Body）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（正常）", allure.attachment_type.JSON)

    @allure.story("异常用例：Body数据过少")
    @allure.title("验证轨迹点数量不足，返回参数无效提示")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_grasproad_driving_Abnormal_01(self, session, read_config):
        """当Body数据过少的逆向测试用例"""
        with allure.step("步骤1：构造Query参数"):
            params = {
                "key": read_config["api_key"]
            }

        with allure.step("步骤2：构造过少的Body数据（仅1个点）"):
            body_data = [
                {"x": 104.076544, "y": 30.581039, "sp": 60, "ag": 270, "tm": 1677840000}
            ]

        with allure.step("步骤3：发送POST请求并记录日志"):
            full_url = urljoin(read_config["base_url"], "/v4/grasproad/driving")
            headers = {"Content-Type": "application/json"}
            logger.log_request(full_url, params)
            logger.logger.info(f"请求体: {json.dumps(body_data, ensure_ascii=False, indent=2)}")
            res = session.post(
                url=full_url,
                params=params,
                headers=headers,
                data=json.dumps(body_data)
            )
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤4：提取结果并断言"):
            print(json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            assert result.get("errcode") == 30001  # 非0表示失败
            assert result.get("errdetail") == "引擎返回数据异常" #当Body数据过少的逆向测试用例响应返回引擎返回数据异常
            assert  result.get("errmsg") == "ENGINE_RESPONSE_DATA_ERROR"

        with allure.step("步骤5：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（Query）", allure.attachment_type.JSON)
            allure.attach(json.dumps(body_data, ensure_ascii=False, indent=2), "请求体（数据过少）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（参数无效）", allure.attachment_type.JSON)