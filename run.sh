#!/bin/bash
# CFD y+ Calculator 启动脚本 (Linux/Mac)
# UTF-8 编码支持

# 设置 UTF-8 编码环境
export LANG=en_US.UTF-8
export LC_ALL=en_US.UTF-8
export PYTHONIOENCODING=utf-8

echo ""
echo "========================================"
echo "   CFD y+ Calculator v1.0.0"
echo "   [UTF-8 Encoding Enabled]"
echo "========================================"
echo ""

# 检查虚拟环境
if [ ! -d ".venv314" ]; then
    echo "错误：虚拟环境 .venv314 不存在"
    echo "请先运行：uv venv .venv314 --python 3.14"
    echo ""
    exit 1
fi

echo "启动应用程式..."
echo ""

# 使用 uv 运行应用
uv run python main.py

if [ $? -ne 0 ]; then
    echo ""
    echo "应用程式运行出错（错误代码: $?）"
    echo ""
    exit $?
fi

exit 0
