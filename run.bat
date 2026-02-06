@echo off
REM CFD y+ Calculator 启动脚本（Windows）
REM UTF-8 编码支持

setlocal enabledelayedexpansion

REM 设置 UTF-8 编码
chcp 65001 >nul 2>&1
set PYTHONIOENCODING=utf-8

echo.
echo ========================================
echo   CFD y+ Calculator v1.0.0
echo   [UTF-8 Encoding Enabled]
echo ========================================
echo.

REM 检查虚拟环境
if not exist ".venv314" (
    echo 错误：虚拟环境 .venv314 不存在
    echo 请先运行：uv venv .venv314 --python 3.14
    echo.
    pause
    exit /b 1
)

echo 启动应用程式...
echo.

REM 使用 uv 运行应用
uv run python main.py

if %ERRORLEVEL% neq 0 (
    echo.
    echo 应用程式运行出错（错误代码: %ERRORLEVEL%）
    echo.
    pause
    exit /b %ERRORLEVEL%
)

exit /b 0
