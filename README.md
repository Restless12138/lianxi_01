# Web 自动化测试框架（Pytest + Selenium + POM）

## 项目介绍

本项目是一个轻量级、可扩展的 Web UI 自动化测试框架，基于 **Python** + **Pytest** + **Selenium** 构建。  
核心特点：

- **Page Object(PO)**：页面对象与测试逻辑分离，提高代码可维护性。
- **数据驱动测试**：通过 JSON 文件管理测试数据，支持多组参数化执行。
- **统一浏览器驱动管理**：`DriverTools` 封装了驱动的初始化、获取和退出，避免重复代码。
- **日志记录**：使用 `log` 模块记录关键步骤和错误信息，便于问题定位。
- **易于集成**：可无缝集成到 Jenkins、GitHub Actions 等系统中。

**代码示例**（来自 `script/test_01_login.py`）展示了完整的测试用例编写方式。

## 技术栈

| 类别           | 技术/库                 |
| -------------- | -------------------- |
| 编程语言       | Python               |
| 测试框架       | pytest               |
| UI 自动化      | selenium             |
| 数据驱动       | JSON（通过 `read_json` 读取） |
| 日志           | Python logging 模块    |
| 浏览器驱动管理 | 自定义 `DriverTools`（支持 Chrome） |
| 报告           | pytest-html |

## 项目目录结构
├── base/ # 基础封装层(公共方法)
├── page/ # 页面对象层
│ ├── init.py
│ └── page_login.py # 登录页面对象
├── script/ # 测试脚本层
│ ├── init.py
│ ├── log.py # 日志配置模块
│ └── test_login.py # 登录测试用例
├── tools/ # 工具类层
│ ├── init.py
│ ├── driver_tools.py # DriverTools 类（驱动管理）
│ └── json_reader.py # read_json 函数（读取测试数据）
├── data/ # 测试数据目录
│ └── login_data.json # 登录测试数据集
├── log/ # 日志输出目录（自动生成）
├── reports/ # 测试报告目录
├── config.py # 全局配置（URL、浏览器类型等）
├── pytest.ini # pytest 配置文件
└── README.md # 项目说明文档
