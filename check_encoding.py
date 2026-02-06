# -*- coding: utf-8 -*-
"""
编码验证脚本
验证项目所有文件的 UTF-8 编码
"""

import sys
from pathlib import Path


def check_file_encoding(file_path):
    """检查文件编码"""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            f.read()
        return True, "UTF-8"
    except UnicodeDecodeError:
        try:
            with open(file_path, "r", encoding="gbk") as f:
                f.read()
            return False, "GBK"
        except Exception:
            try:
                with open(file_path, "r", encoding="latin-1") as f:
                    f.read()
                return False, "Latin-1"
            except Exception:
                return False, "Unknown"


def main():
    """主函数"""
    print("=" * 60)
    print("CFD y+ Calculator - 编码验证")
    print("=" * 60)
    print()

    # 检查的文件类型
    extensions = {
        ".py",
        ".toml",
        ".json",
        ".md",
        ".txt",
        ".yaml",
        ".yml",
        ".sh",
        ".bat",
        ".ini",
    }

    # 排除的目录
    exclude_dirs = {
        ".venv314",
        ".venv",
        ".git",
        "__pycache__",
        ".pytest_cache",
        "node_modules",
    }

    root = Path(".")
    files_to_check = []

    # 收集所有需要检查的文件
    for file in root.rglob("*"):
        if file.is_file():
            # 检查是否在排除目录中
            if any(exclude in file.parts for exclude in exclude_dirs):
                continue

            # 检查扩展名
            if file.suffix in extensions:
                files_to_check.append(file)

    # 检查编码
    num_files = len(files_to_check)
    print(f"检查 {num_files} 个文件的编码...")
    print()

    all_utf8 = True
    errors = []

    for idx, file in enumerate(sorted(files_to_check), 1):
        is_utf8, encoding = check_file_encoding(file)

        status = "✓" if is_utf8 else "✗"
        relative_path = str(file.relative_to(root))

        # 显示进度（每 10 个或最后一个）
        if idx % 10 == 0 or idx == num_files:
            print(f"[{idx}/{num_files}] {status} {relative_path} [{encoding}]")

        if not is_utf8:
            all_utf8 = False
            errors.append(relative_path)

    print()
    print("=" * 60)

    if all_utf8:
        print("✓ 所有文件都已使用 UTF-8 编码")
        print("=" * 60)
        return 0
    else:
        print(f"✗ 发现 {len(errors)} 个非 UTF-8 文件：")
        for error_file in errors:
            print(f"  - {str(error_file)}")
        print("=" * 60)
        print("\n建议使用以下命令转换编码：")
        for error_file in errors:
            print(f"  iconv -f GBK -t UTF-8 {str(error_file)} -o {str(error_file)}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
