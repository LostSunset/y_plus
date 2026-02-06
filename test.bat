@echo off
REM 测试运行脚本（Windows）
REM UTF-8 编码支持

setlocal enabledelayedexpansion

REM 设置 UTF-8 编码
chcp 65001 >nul 2>&1
set PYTHONIOENCODING=utf-8

echo.
echo ========================================
echo   CFD y+ Calculator - Test Suite
echo   [UTF-8 Encoding Enabled]
echo ========================================
echo.

REM 运行核心测试
echo 运行核心功能测试...
echo.

uv run python test_core.py

if %ERRORLEVEL% neq 0 (
    echo.
    echo 测试失败（错误代码: %ERRORLEVEL%）
    echo.
    pause
    exit /b %ERRORLEVEL%
)

echo.
echo ========================================
echo   所有测试通过！
echo ========================================
echo.

pause
exit /b 0
