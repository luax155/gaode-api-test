import pytest
import requests
from conftest import session, direction_driving, read_config
from .logger import Logger
import json
from urllib.parse import urljoin
import allure  # 1. 导入 allure 模块
looger =  Logger.create(log_file_name="logs/Record_direction_driving.log")
# 2. 添加上下文层级标签，组织用例结构
@allure.epic("高德地图API自动化测试")  # 顶级：整个项目/产品域
@allure.feature("驾车导航接口（direction/driving）")  # 二级：具体功能模块
class Testdirectiondriving:
    """正向测试用例与异常测试用例集合"""

    @allure.story("正向用例：合法参数查询导航")  # 三级：具体测试场景
    @allure.title("验证合法经纬度+完整参数，返回正常导航结果")  # 用例自定义标题（替代函数名）
    @allure.severity(allure.severity_level.BLOCKER)  # 优先级：阻塞级（核心功能）
    @allure.description("""
    测试目标：验证驾车导航接口接收合法经纬度、完整参数时，返回正常响应结果。
    前置条件：1. 高德API Key有效；2. 经纬度格式为「经度,纬度」；3. 省份与经纬度匹配。
    预期结果：1. 响应状态码200；2. status=1；3. info=OK。
    """)  # 用例详细描述
    def test_direction_driving_normal(self, direction_driving, session, read_config):
        """输入正常两地经纬度的坐标的正向用例"""
        with allure.step("步骤1：构造合法请求参数与完整URL"):  # 拆分测试步骤
            params = {
                "origin": "103.731471,29.559818",
                "destination": "103.726127,29.600404",
                "origintype": "140100  ",
                "destinationtype": "060100",
                "strategy": "10",
                "province": "川",
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], direction_driving["driving_url"])

        with allure.step("步骤2：发送GET请求并记录日志"):
            looger.log_request(full_url, params)
            response = session.get(url=full_url, params=params)
            looger.log_response(response)

        with allure.step("步骤3：提取响应结果并打印"):
            result = response.json()
            print("返回的响应结果:", json.dumps(result, indent=2, ensure_ascii=False))

        with allure.step("步骤4：断言响应结果是否符合预期"):
            assert response.status_code == 200
            assert result["status"] == "1"
            assert result["info"] == "OK"

        with allure.step("步骤5：添加请求/响应附件到Allure报告"):
            # 添加JSON格式请求参数
            allure.attach(
                json.dumps(params, ensure_ascii=False, indent=2),
                name="请求参数（合法）",
                attachment_type=allure.attachment_type.JSON
            )
            # 添加JSON格式响应结果
            allure.attach(
                json.dumps(result, ensure_ascii=False, indent=2),
                name="响应结果（正常）",
                attachment_type=allure.attachment_type.JSON
            )
            # 添加文本格式请求日志
            allure.attach(
                f"请求URL：{full_url}\n响应状态码：{response.status_code}",
                name="接口请求日志",
                attachment_type=allure.attachment_type.TEXT
            )

    @allure.story("异常用例：起始地参数非法")  # 统一异常场景分类
    @allure.title("验证起始地为非数字字符，返回参数无效提示")
    @allure.severity(allure.severity_level.CRITICAL)  # 优先级：严重级
    @allure.issue("BUG-001", "起始地输入非数字字符，未做参数校验提示优化")  # 关联缺陷（示例）
    def test_direction_driving_invalid_01(self, direction_driving, session, read_config):
        """起始地输入为非数字的其他字符的经纬度"""
        with allure.step("步骤1：构造「起始地非法」的请求参数"):
            params = {
                "origin": "zmx.zmxzmx,cj.vvvvvv",
                "destination": "103.726127,29.600404",
                "origintype": "14010",
                "destinationtype": "060100",
                "strategy": "10",
                "province": "川",
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], direction_driving["driving_url"])

        with allure.step("步骤2：发送请求并记录日志"):
            looger.log_request(full_url, params)
            response = session.get(url=full_url, params=params)
            looger.log_response(response)

        with allure.step("步骤3：提取结果并断言"):
            result = response.json()
            print("返回的响应结果:", json.dumps(result, indent=2, ensure_ascii=False))
            assert response.status_code == 200
            assert result["status"] == "0"
            assert result["info"] == "INVALID_PARAMS"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（起始地非法）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（参数无效）", allure.attachment_type.JSON)

    @allure.story("异常用例：目的地参数非法")
    @allure.title("验证目的地为非数字字符，返回参数无效提示")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_direction_driving_invalid_02(self, direction_driving, session, read_config):
        """目的地输入为非数字的其他字符的经纬度"""
        with allure.step("步骤1：构造「目的地非法」的请求参数"):
            params = {
                "origin": "103.731471,29.559818",
                "destination": "zmx.zmxzmx,cj.vvvvvv",
                "origintype": "140100",
                "destinationtype": "060100",
                "strategy": "10",
                "province": "川",
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], direction_driving["driving_url"])

        with allure.step("步骤2：发送请求并记录日志"):
            looger.log_request(full_url, params)
            response = session.get(url=full_url, params=params)
            looger.log_response(response)

        with allure.step("步骤3：提取结果并断言"):
            result = response.json()
            print("返回的响应结果:", json.dumps(result, indent=2, ensure_ascii=False))
            assert response.status_code == 200
            assert result["status"] == "0"
            assert result["info"] == "INVALID_PARAMS"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（目的地非法）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（参数无效）", allure.attachment_type.JSON)

    @allure.story("异常用例：起始地类型为空")
    @allure.title("验证起始地类型为空字符串，返回参数无效提示")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_direction_driving_invalid_03(self, direction_driving, session, read_config):
        """起始类型为空的逆向用例"""
        with allure.step("步骤1：构造「起始地类型为空」的请求参数"):
            params = {
                "origin": "103.731471,29.559818",
                "destination": "zmx.zmxzmx,cj.vvvvvv",
                "origintype": "",
                "destinationtype": "060100",
                "strategy": "10",
                "province": "川",
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], direction_driving["driving_url"])

        with allure.step("步骤2：发送请求并记录日志"):
            looger.log_request(full_url, params)
            response = session.get(url=full_url, params=params)
            looger.log_response(response)

        with allure.step("步骤3：提取结果并断言"):
            result = response.json()
            print("返回的响应结果:", json.dumps(result, indent=2, ensure_ascii=False))
            assert response.status_code == 200
            assert result["status"] == "0"
            assert result["info"] == "INVALID_PARAMS"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（起始地类型为空）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（参数无效）", allure.attachment_type.JSON)

    @allure.story("异常用例：目的地类型为空")
    @allure.title("验证目的地类型为空字符串，返回参数无效提示")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_direction_driving_invalid_04(self, direction_driving, session, read_config):
        """目的地类型为空的逆向用例"""
        with allure.step("步骤1：构造「目的地类型为空」的请求参数"):
            params = {
                "origin": "103.731471,29.559818",
                "destination": "zmx.zmxzmx,cj.vvvvvv",
                "origintype": "140100",
                "destinationtype": "",
                "strategy": "10",
                "province": "川",
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], direction_driving["driving_url"])

        with allure.step("步骤2：发送请求并记录日志"):
            looger.log_request(full_url, params)
            response = session.get(url=full_url, params=params)
            looger.log_response(response)

        with allure.step("步骤3：提取结果并断言"):
            result = response.json()
            print("返回的响应结果:", json.dumps(result, indent=2, ensure_ascii=False))
            assert response.status_code == 200
            assert result["status"] == "0"
            assert result["info"] == "INVALID_PARAMS"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（目的地类型为空）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（参数无效）", allure.attachment_type.JSON)

    @allure.story("异常用例：省份与坐标不匹配")
    @allure.title("验证省份与经纬度不匹配，返回参数无效提示")
    @allure.severity(allure.severity_level.NORMAL)  # 优先级：普通级
    def test_direction_driving_invalid_05(self, direction_driving, session, read_config):
        """填入非该坐标所属的省份的逆向值"""
        with allure.step("步骤1：构造「省份不匹配」的请求参数"):
            params = {
                "origin": "103.731471,29.559818",
                "destination": "zmx.zmxzmx,cj.vvvvvv",
                "origintype": "140100",
                "destinationtype": "060100",
                "strategy": "10",
                "province": "云",
                "output": "JSON",
                "key": read_config["api_key"]
            }
            full_url = urljoin(read_config["base_url"], direction_driving["driving_url"])

        with allure.step("步骤2：发送请求并记录日志"):
            looger.log_request(full_url, params)
            response = session.get(url=full_url, params=params)
            looger.log_response(response)

        with allure.step("步骤3：提取结果并断言"):
            result = response.json()
            print("返回的响应结果:", json.dumps(result, indent=2, ensure_ascii=False))
            assert response.status_code == 200
            assert result["status"] == "0"
            assert result["info"] == "INVALID_PARAMS"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（省份不匹配）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（参数无效）", allure.attachment_type.JSON)

    @allure.story("异常用例：缺少API Key")
    @allure.title("验证缺少Key参数，返回用户Key无效提示")
    @allure.severity(allure.severity_level.BLOCKER)  # 优先级：阻塞级（无Key无法调用接口）
    def test_direction_driving_invalid_06(self, direction_driving, session, read_config):
        """缺少key值的逆向用例"""
        with allure.step("步骤1：构造「缺少Key」的请求参数"):
            params = {
                "origin": "103.731471,29.559818",
                "destination": "zmx.zmxzmx,cj.vvvvvv",
                "origintype": "140100",
                "destinationtype": "060100",
                "strategy": "10",
                "province": "川",
                "output": "JSON"
            }
            full_url = urljoin(read_config["base_url"], direction_driving["driving_url"])

        with allure.step("步骤2：发送请求并记录日志"):
            looger.log_request(full_url, params)
            response = session.get(url=full_url, params=params)
            looger.log_response(response)

        with allure.step("步骤3：提取结果并断言"):
            result = response.json()
            print("返回的响应结果:", json.dumps(result, indent=2, ensure_ascii=False))
            assert response.status_code == 200
            assert result["status"] == "0"
            assert result["info"] == "INVALID_USER_KEY"

        with allure.step("步骤4：添加附件到报告"):
            allure.attach(json.dumps(params, ensure_ascii=False, indent=2), "请求参数（缺少Key）", allure.attachment_type.JSON)
            allure.attach(json.dumps(result, ensure_ascii=False, indent=2), "响应结果（Key无效）", allure.attachment_type.JSON)