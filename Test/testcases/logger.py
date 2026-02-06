# logger.py
import logging
import json
import os


def setup_logger(log_file_name="default_api_test.log"):
    """
    初始化日志器，支持自定义日志文件名
    :param log_file_name: 日志文件名（含相对路径）
    :return: 配置好的日志器
    """
    # 1. 定义日志器，避免重复添加处理器
    logger_name = f"api_test_logger_{os.path.basename(log_file_name)}"
    logger = logging.getLogger(logger_name)
    if logger.handlers:
        return logger

    logger.setLevel(logging.INFO)
    logger.propagate = False  # 禁止向上传播，避免被pytest干扰

    # 2. 检查并创建日志目录（从日志文件名中提取目录路径）
    log_file_path = log_file_name
    log_dir = os.path.dirname(log_file_path)
    if log_dir and not os.path.exists(log_dir):  # 有目录路径且目录不存在时创建
        os.makedirs(log_dir)

    # 3. 配置文件处理器（使用传入的日志文件名）
    file_handler = logging.FileHandler(log_file_path, encoding="utf-8")
    file_handler.setLevel(logging.INFO)

    # 4. 配置控制台处理器
    console_handler = logging.StreamHandler()
    console_handler.setLevel(logging.INFO)

    # 5. 配置日志格式
    formatter = logging.Formatter(
        "%(asctime)s - %(levelname)s - %(message)s",
        "%Y-%m-%d %H:%M:%S"
    )
    file_handler.setFormatter(formatter)
    console_handler.setFormatter(formatter)

    # 6. 添加处理器
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger


# 定义全局日志类，支持接收自定义日志器
class Logger:
    def __init__(self, logger):
        self.logger = logger

    @classmethod
    def create(cls, log_file_name="logs/default_api_test.log"):
        """
        创建Logger实例，指定专属日志文件
        :param log_file_name: 日志文件名（如 "logs/place_search.log"）
        :return: Logger实例
        """
        custom_logger = setup_logger(log_file_name)
        return cls(custom_logger)

    def log_request(self, url, params):
        self.logger.info(f"请求URL: {url}")
        self.logger.info(f"请求参数: {json.dumps(params, ensure_ascii=False, indent=2)}")


    def log_response(self, response):
        self.logger.info(f"响应状态码: {response.status_code}")
        try:
            result = response.json()
            self.logger.info(f"响应体: {json.dumps(result, ensure_ascii=False, indent=2)}")
        except ValueError:
            self.logger.info(f"响应体(非JSON): {response.text}")
