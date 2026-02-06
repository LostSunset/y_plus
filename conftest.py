# -*- coding: utf-8 -*-
"""
pytest 配置文件
确保所有测试以 UTF-8 编码运行
"""

import sys
import os

# 确保 UTF-8 编码
if sys.stdout.encoding != "utf-8":
    import io

    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")
    sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding="utf-8")

# 设置环境变量
os.environ["PYTHONIOENCODING"] = "utf-8"


def pytest_configure(config):
    """Pytest 配置钩子"""
    # 强制 UTF-8 编码

    # 尝试设置默认编码为 UTF-8
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if hasattr(sys.stderr, "reconfigure"):
        sys.stderr.reconfigure(encoding="utf-8")

    # 添加标记
    config.addinivalue_line("markers", "chinese: 测试包含中文字符的功能")


# 集合数据收集时使用 UTF-8
def pytest_collection(session):
    """确保测试收集时使用 UTF-8"""
    pass
