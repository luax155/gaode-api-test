import pytest
import requests

from Data.read_yaml import read_yaml
"""读取全局配置文件"""
@pytest.fixture(scope="session")
def read_config():
  data=read_yaml("E:\\gaode_api_test\\Data\\test_data.yaml")
  return data["config"]
#读取登录数据
@pytest.fixture(scope="session")
def session():
    #创建一个可复用的session会话
    return requests.Session()
@pytest.fixture(scope="session")
def geocode_data():
    data=read_yaml("E:\\gaode_api_test\\Data\\test_data.yaml")
    return data["geocode"]
@pytest.fixture(scope="session")
def geocode_regeodata():
    data=read_yaml("E:\\gaode_api_test\\Data\\test_data.yaml")
    return data["geocode_regeo"]
@pytest.fixture(scope="session")
def direction_walkingdata():
    data=read_yaml("E:\\gaode_api_test\\Data\\test_data.yaml")
    return data["direction_walking"]
@pytest.fixture(scope="session")
def direction_transitdata():
    data=read_yaml("E:\\gaode_api_test\\Data\\test_data.yaml")
    return data["direction_transit"]
@pytest.fixture(scope="session")
def direction_driving():
    data=read_yaml("E:\\gaode_api_test\\Data\\test_data.yaml")
    return data["direction_driving"]
@pytest.fixture(scope="session")
def distance_measurement():
    data=read_yaml("E:\\gaode_api_test\\Data\\test_data.yaml")
    return data["distance_measurement"]
@pytest.fixture(scope="session")
def get_district():
    data=read_yaml("E:\\gaode_api_test\\Data\\test_data.yaml")
    return data["get_district"]
@pytest.fixture(scope="session")
def get_ip():
    data=read_yaml("E:\\gaode_api_test\\Data\\test_data.yaml")
    return data["get_ip"]