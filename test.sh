#!/bin/bash
# 测试运行脚本 (Linux/Mac)
# UTF-8 编码支持

# 设置 UTF-8 编码环境
export LANG=en_US.UTF-8
export LC_ALL=en_US.UTF-8
export PYTHONIOENCODING=utf-8

echo ""
echo "========================================"
echo "   CFD y+ Calculator - Test Suite"
echo "   [UTF-8 Encoding Enabled]"
echo "========================================"
echo ""

# 运行核心测试
echo "运行核心功能测试..."
echo ""

uv run python test_core.py

if [ $? -ne 0 ]; then
    echo ""
    echo "测试失败（错误代码: $?）"
    echo ""
    exit $?
fi

echo ""
echo "========================================"
echo "   所有测试通过！"
echo "========================================"
echo ""

exit 0
