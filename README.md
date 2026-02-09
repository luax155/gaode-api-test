# 高德地图API自动化测试项目

## 项目介绍
基于 **python + pytest + Allure + requests +yaml** 实现的高德地图Web服务API自动化测试框架，覆盖路径规划、地理编码、IP定位、POI搜索、静态地图等核心接口，支持正向/逆向场景验证，可快速生成可视化测试报告。

## 核心功能
- 覆盖高德Web服务API 10+核心接口（驾车/步行/公交路径规划、地理编码/逆地理编码、IP定位、行政区域查询、周边/多边形/关键字POI搜索、静态地图生成等）
- 支持**正向用例**（合法参数验证）和**逆向用例**（非法参数、边界值、缺失Key等异常场景）
- 自动生成结构化日志，便于问题排查
- 集成Allure，生成美观、可追溯的测试报告
- 配置文件与敏感信息分离，通过`.gitignore`保障API Key安全

## 项目结构
```
gaode_api_test/
├── .idea/                    # PyCharm项目配置（已被.gitignore忽略）
├── .pytest_cache/            # pytest缓存目录（已被.gitignore忽略）
├── allure-results/           # Allure测试结果目录（运行测试后生成，已被.gitignore忽略）
├── Data/                     # 测试数据与配置目录
│   ├── __init__.py
│   ├── read_yaml.py          # 读取YAML配置文件的工具模块
│   ├── test_data.yaml        # 本地真实配置文件（含高德API Key，已被.gitignore忽略）
│   └── test_data.yaml.example# 配置示例文件（含Key占位符，提交到仓库供他人参考）
├── logs/                     # 测试运行日志目录（已被.gitignore忽略）
├── Test/                     # 测试用例主目录
│   ├── .pytest_cache/        # 子目录缓存
│   └── testcases/            # 具体测试用例文件
│       ├── .pytest_cache/
│       ├── allure-results/   # 子目录下的结果文件（建议统一使用根目录的allure-results）
│       ├── __init__.py
│       ├── chendu_sillcon_valley_map.png # 静态地图接口生成的示例图片
│       ├── False             # 关闭pytest自带日志的标记文件
│       ├── logger.py         # 日志配置模块
│       ├── test_direction_driving.py     # 驾车路径规划接口测试
│       ├── test_direction_transit.py     # 公交路径规划接口测试
│       ├── test_direction_walking.py     # 步行路径规划接口测试
│       ├── test_distance_measurement.py   # 距离测量接口测试
│       ├── test_geocode.py               # 地理编码/逆地理编码接口测试
│       ├── test_get_district.py          # 行政区域查询接口测试
│       ├── test_get_ip.py                # IP定位接口测试
│       ├── test_get_staticmap.py         # 静态地图接口测试（当前因参数问题已跳过）
│       ├── test_grasproad.py             # 轨迹纠偏接口测试
│       ├── test_place_polygon.py         # 多边形POI搜索接口测试
│       ├── test_place_round.py            # 周边POI搜索接口测试
│       └── test_place_text.py             # 关键字POI搜索接口测试
├── __init__.py
├── conftest.py               # pytest fixture配置（如session、read_config等）
├── False                     # 全局关闭pytest自带日志的标记
├── main.py                   # 项目入口（可选，可用于批量执行测试）
├── pytest.ini                # pytest配置文件
├── .gitignore                # Git忽略规则（敏感文件、缓存、日志、结果目录等）
└── README.md                 # 项目说明文档（即本文件）
```

## 快速开始

### 1. 环境准备
- Python 3.8+
- 安装依赖：
  ```bash
  pip install pytest requests allure-pytest pyyaml
  ```
- 安装Allure（用于生成报告）：参考 [Allure官方文档](https://docs.qameta.io/allure/)

### 2. 配置API Key
1. 复制 `Data/test_data.yaml.example` 并重命名为 `Data/test_data.yaml`
2. 编辑 `test_data.yaml`，填入你的高德Web服务API Key：
   ```yaml
   base_url: "https://restapi.amap.com"
   api_key: "你的真实高德API Key"
   ```

### 3. 运行测试
在项目根目录执行：
```bash
# 执行所有测试用例，并生成Allure结果
python -m pytest Test/testcases -v --alluredir=allure-results

# 查看Allure报告
allure serve allure-results
```

### 4. allure测试报告
allure网页地址:http://127.0.0.1:60394
```python
@pytest.mark.skip(reason="静态地图参数格式暂未调通，暂时跳过该用例")
```

## 注意事项

- **目录规范**：Allure结果目录建议统一使用根目录下的 `allure-results`，避免子目录下的同名目录导致报告读取失败。
- **日志管理**：测试日志自动写入 `logs/` 目录，按接口分类存储，便于排查问题。
- **用例设计**：每个接口均包含正向（合法参数）和逆向（非法参数、缺失Key、边界值等）测试场景，覆盖核心业务逻辑和异常处理。

## 常见问题
1. **Allure报告为空**：检查 `--alluredir` 和 `allure serve` 指向的目录是否一致，确保结果文件生成在正确位置。
2. **图片加载失败**：静态地图接口需严格按照高德API文档拼接 `markers` 和 `labels` 参数，当前用例已标记为跳过，调整参数后可启用。
3. **Git提交敏感文件**：确认 `.gitignore` 已包含 `Data/test_data.yaml`、`logs/`、`allure-results/` 等路径，避免敏感信息泄露。

## 扩展与维护
- 新增接口测试：在 `Test/testcases/` 下新建对应文件，遵循现有用例结构，添加Allure标签和断言。
- 更新依赖：定期检查 `pytest`、`allure-pytest` 等库的版本，保持兼容性。
- 优化用例：根据高德API版本更新，及时调整参数和断言，确保用例有效性。
