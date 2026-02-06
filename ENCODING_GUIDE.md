# UTF-8 编码配置指南

## 概述

本项目确保所有文件、测试和 CI 流程都使用 UTF-8 编码，以支持中文和其他国际字符。

---

## 1. 文件编码配置

### 1.1 Python 文件编码声明

所有 Python 文件 (`.py`) 的第一行都包含 UTF-8 编码声明：

```python
# -*- coding: utf-8 -*-
```

### 1.2 支持的文件类型

以下文件类型一律使用 UTF-8 编码：

- `.py` - Python 源档
- `.toml` - 项目配置（pyproject.toml）
- `.json` - JSON 数据文件（fluids.json）
- `.md` - Markdown 文档
- `.txt` - 文本档案
- `.yaml`, `.yml` - YAML 配置
- `.sh` - Shell 脚本
- `.bat` - Batch 脚本
- `.ini` - 配置档案

---

## 2. 文件读写编码指定

### 2.1 Python 文件读写

所有文件操作都明确指定 `encoding="utf-8"`：

```python
# 读取文件
with open(file_path, 'r', encoding='utf-8') as f:
    content = f.read()

# 写入文件
with open(file_path, 'w', encoding='utf-8') as f:
    f.write(content)

# 追加写入
with open(file_path, 'a', encoding='utf-8') as f:
    f.write(content)
```

### 2.2 JSON 文件操作

```python
import json

# 读取 JSON
with open('data/fluids.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# 写入 JSON
with open('data/fluids.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, indent=2, ensure_ascii=False)
```

---

## 3. 测试编码配置

### 3.1 运行测试

#### Windows：
```batch
test.bat
```

#### Linux/Mac：
```bash
bash test.sh
```

#### 直接使用 uv：
```bash
PYTHONIOENCODING=utf-8 uv run python test_core.py
```

### 3.2 pytest 配置

`pytest.ini` 包含以下配置：

```ini
[pytest]
pythonioencoding = utf-8
std_captured_log_encoding = utf-8
```

### 3.3 conftest.py

自动配置 pytest 会话的 UTF-8 编码。

---

## 4. CI/CD 编码配置

### 4.1 GitHub Actions

CI 工作流在 `.github/workflows/ci.yml` 中配置：

#### Linux 特定设置：
```yaml
- name: Set UTF-8 environment (Linux)
  run: |
    echo "LANG=en_US.UTF-8" >> $GITHUB_ENV
    echo "LC_ALL=en_US.UTF-8" >> $GITHUB_ENV
    echo "PYTHONIOENCODING=utf-8" >> $GITHUB_ENV
```

#### Windows 特定设置：
```yaml
- name: Set UTF-8 environment (Windows)
  run: |
    echo "PYTHONIOENCODING=utf-8" | Out-File -FilePath $env:GITHUB_ENV -Encoding utf8 -Append
  shell: powershell
```

#### macOS 特定设置：
```yaml
- name: Set UTF-8 environment (macOS)
  run: |
    echo "LANG=en_US.UTF-8" >> $GITHUB_ENV
    echo "LC_ALL=en_US.UTF-8" >> $GITHUB_ENV
    echo "PYTHONIOENCODING=utf-8" >> $GITHUB_ENV
```

---

## 5. 编码验证

### 5.1 验证项目编码

运行编码检查脚本：

```bash
python check_encoding.py
```

输出示例：
```
============================================================
CFD y+ Calculator - 编码验证
============================================================

检查 45 个文件的编码...

✓ main.py                                          [UTF-8]
✓ src/calculator.py                                [UTF-8]
✓ data/fluids.json                                 [UTF-8]
✓ README.md                                        [UTF-8]

============================================================
✓ 所有文件都已使用 UTF-8 编码
============================================================
```

### 5.2 手动检查文件编码

#### Linux/Mac：
```bash
file -b --mime-encoding *.py
```

#### Windows PowerShell：
```powershell
Get-Content -Path *.py -Encoding UTF8
```

---

## 6. 编辑器配置

### 6.1 EditorConfig

项目包含 `.editorconfig` 文件，自动配置支持的编辑器：

```bash
# Visual Studio Code：安装 EditorConfig for VS Code 扩展
# 然后编辑器会自动应用配置

# JetBrains IDEs（PyCharm 等）：内置支持
# sublime Text：安装 EditorConfig 插件
```

### 6.2 VS Code 设置

在 `.vscode/settings.json` 中添加：

```json
{
  "files.encoding": "utf8",
  "files.autoGuessEncoding": false,
  "python.defaultInterpreterPath": ".venv314",
  "[python]": {
    "files.encoding": "utf8"
  }
}
```

### 6.3 PyCharm 设置

1. 打开 Settings → Editor → File Encodings
2. 设置：
   - IDE Encoding: **UTF-8**
   - Project Encoding: **UTF-8**
   - Default encoding for properties files: **UTF-8**

---

## 7. 常见问题

### Q1：如何将现有文件转换为 UTF-8？

#### Linux/Mac：
```bash
# 单个文件
iconv -f GBK -t UTF-8 old_file.py -o new_file.py

# 批量转换
for f in *.py; do iconv -f GBK -t UTF-8 "$f" -o "$f.utf8"; mv "$f.utf8" "$f"; done
```

#### Windows PowerShell：
```powershell
# 使用 Python 脚本
python -c "
import sys
with open('file.py', 'rb') as f:
    content = f.read()
with open('file.py', 'w', encoding='utf-8') as f:
    f.write(content.decode('gbk'))
"
```

### Q2：为什么测试输出出现乱码？

设置环境变量：

#### Windows (cmd)：
```cmd
chcp 65001
set PYTHONIOENCODING=utf-8
python test_core.py
```

#### Windows (PowerShell)：
```powershell
$env:PYTHONIOENCODING = "utf-8"
python test_core.py
```

#### Linux/Mac (bash)：
```bash
export LANG=en_US.UTF-8
export LC_ALL=en_US.UTF-8
export PYTHONIOENCODING=utf-8
python test_core.py
```

### Q3：JSON 读写时中文显示为 Unicode 转义序列？

使用 `ensure_ascii=False` 参数：

```python
import json

with open('fluids.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
```

### Q4：如何在 CI/CD 中验证编码？

CI 工作流已包含自动编码检查：

```bash
find . -name "*.py" -type f | while read file; do
  encoding=$(file -b --mime-encoding "$file")
  if [ "$encoding" != "utf-8" ]; then
    echo "WARNING: $file has encoding: $encoding"
  fi
done
```

---

## 8. 最佳实践

### 8.1 开发指南

1. **在保存文件时**：确保编辑器设置为 UTF-8
2. **编写中文注释**：无需变通，正常填写即可
3. **处理文件**：总是指定 `encoding="utf-8"`
4. **提交代码**：所有文件应该是 UTF-8

### 8.2 代码审查清单

- [ ] 所有 Python 文件以 `# -*- coding: utf-8 -*-` 开头
- [ ] 所有文件操作指定 `encoding="utf-8"`
- [ ] 中文字符串可以直接使用（无需 u"..." 前缀）
- [ ] JSON 文件使用 `ensure_ascii=False` 保留中文

### 8.3 提交前检查

运行编码验证：

```bash
python check_encoding.py
```

确保输出显示所有文件都是 UTF-8。

---

## 9. 参考资源

- [Python UTF-8 官方文档](https://www.python.org/dev/peps/pep-0263/)
- [EditorConfig](https://editorconfig.org/)
- [GitHub Actions 环境变量](https://docs.github.com/en/actions/learn-github-actions/environment-variables)
- [UTF-8 编码维基百科](https://en.wikipedia.org/wiki/UTF-8)

---

**最后更新**：2026 年 2 月 6 日  
**版本**：1.0.0
