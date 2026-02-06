import requests
import pytest
import json
from urllib.parse import urljoin
from conftest import session, read_config, get_ip
from .logger import Logger
import allure

# 创建Logger实例
logger = Logger.create(log_file_name="logs/Record_get_ip.log")

# 添加上下文层级标签
@allure.epic("高德地图API自动化测试")
@allure.feature("IP定位接口 (ip)")
class TestGetIP:
    """IP地址段正向测试用例"""

    @allure.story("正向用例：正常查询IP地址")
    @allure.title("验证合法国内IP地址，返回正确的地理位置信息")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_get_ip_normal(self, session, read_config, get_ip):
        """正常查询ip地址"""
        with allure.step("步骤1：构造合法请求参数与完整URL"):
            params = {
                "ip": "119.6.64.188",  # 成都金融中心的IP地址段
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], get_ip["ip_url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            print(json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            assert result["status"] == "1"
            assert result["info"] == "OK"
            assert result["adcode"] == "510100"  # 是否为成都的城市编码
            assert result["province"] == "四川省"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（正常查询）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（正常）", allure.attachment_type.JSON)

    @allure.story("异常用例：输入的IP地址为国外")
    @allure.title("验证境外IP地址，返回空的地理位置信息")
    @allure.severity(allure.severity_level.NORMAL)
    def test_get_ip_Abnormal_01(self, session, read_config, get_ip):
        """当输入的ip地址为国外的逆向用例"""
        with allure.step("步骤1：构造境外IP的请求参数"):
            params = {
                "ip": "209.85.167.170",  # 境外的某科技公司节点
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], get_ip["ip_url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            print(json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            assert result["status"] == "1"
            assert result["info"] == "OK"
            assert len(result.get("city", [])) == 0  # "city"响应的是一个[]列表，判断其长度是否为0
            assert len(result.get("province", [])) == 0

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（境外IP）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（空位置）", allure.attachment_type.JSON)

    @allure.story("异常用例：输入的非IP地址非法格式参数")
    @allure.title("验证非法IP格式，返回空的地理位置信息")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_ip_Abnormal_02(self, session, read_config, get_ip):
        """当输入的非ip地址非法格式参数时候"""
        with allure.step("步骤1：构造非法IP格式的请求参数"):
            params = {
                "ip": "@@@@@@@@",  # 非法IP格式
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], get_ip["ip_url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            print(json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            assert result["status"] == "1"
            assert result["info"] == "OK"
            assert len(result.get("city", [])) == 0
            assert len(result.get("province", [])) == 0

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（非法IP格式）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（空位置）", allure.attachment_type.JSON)

    @allure.story("异常用例：缺少key值")
    @allure.title("验证缺失key参数，返回用户Key无效提示")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_get_ip_Abnormal_03(self, session, read_config, get_ip):
        """缺少key值的逆向测试用例"""
        with allure.step("步骤1：构造缺失key的请求参数"):
            params = {
                "ip": "209.85.167.170",  # 成都金融中心的IP地址段
                # 缺失key参数
            }
            full_url = urljoin(read_config["base_url"], get_ip["ip_url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            logger.log_request(full_url, params)
            res = session.get(url=full_url, params=params)
            result = res.json()
            logger.log_response(res)

        with allure.step("步骤3：提取结果并断言"):
            print(json.dumps(result, indent=2, ensure_ascii=False))
            assert res.status_code == 200
            assert result["status"] == "0"
            assert result["info"] == "INVALID_USER_KEY"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（缺失key）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（Key无效）", allure.attachment_type.JSON)