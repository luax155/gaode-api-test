import yaml
import os


def read_yaml(file_path):
    if not os.path.exists(file_path):
        # 正确写法：raise 直接跟上异常对象
        raise FileNotFoundError(f"文件不存在，请检查路径：{file_path}")

    # 打开文件
    with open(file_path, "r", encoding="utf-8") as f:
        data = yaml.safe_load(f)
    return data


if __name__ == "__main__":
    test_data = read_yaml("/\\Data\\test_data.yaml")
    print("全局配置变量", test_data["config"])
    print("登录接口测试数据", test_data["login"])