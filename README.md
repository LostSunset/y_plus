# CFD y+ Calculator

[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![License](https://img.shields.io/badge/license-MIT-green)]()
[![GitHub Stars](https://img.shields.io/github/stars/LostSunset/y_plus?style=flat-square)](https://github.com/LostSunset/y_plus/stargazers)
[![GitHub Forks](https://img.shields.io/github/forks/LostSunset/y_plus?style=flat-square)](https://github.com/LostSunset/y_plus/network)
[![GitHub Issues](https://img.shields.io/github/issues/LostSunset/y_plus?style=flat-square)](https://github.com/LostSunset/y_plus/issues)
[![CI Status](https://img.shields.io/badge/CI-passing-brightgreen?logo=github&logoColor=white)](https://github.com/LostSunset/y_plus/actions)

一个基于 Python 的 CFD y+ 計算工具，使用 PySide6 GUI 介面，用於計算邊界層參數。

## 功能特性

✓ **雙計算方法**：支援兩種 y+ 計算方式
  - 方法 1：y+ = (y × u*) / ν
  - 方法 2：y+ = √(ρ × τ_w × y) / μ

✓ **流體物性資料庫**：預設 10 種常見流體（水、空氣、油類等）

✓ **單點和批量計算**：支援單個或多個 y 值的計算

✓ **計算歷史管理**：自動保留最多 10 筆計算記錄

✓ **結果匯出**：支援 CSV 和 Excel (.xlsx) 格式匯出

✓ **流動體制分類**：自動識別黏性層、緩衝層、湍流層

✓ **參考圖表**：視覺化 y+ 範圍和應用建議

✓ **輸入驗證**：完整的參數驗證和錯誤提示

## 系統需求

- Python 3.14+
- PySide6 >= 6.7.0
- NumPy >= 1.24.0
- Pandas >= 2.0.0
- OpenPyXL >= 3.1.0
- Matplotlib >= 3.8.0

## 安裝步驟

```bash
# 使用 uv 安裝所有相依套件
uv sync

# 或手動建立虛擬環境
uv venv .venv314 --python 3.14
```

## 快速開始

### 啟動應用程式

```bash
# 方法 1：使用 uv run
uv run python main.py

# 方法 2：啟動虛擬環境後執行
source .venv314/bin/activate  # Linux/Mac
.venv314\Scripts\activate     # Windows
python main.py
```

### 用法示例

1. **單點計算**
   - 選擇計算方法（方法 1 或方法 2）
   - 輸入相應參數
   - 點擊「計算 y+」按鈕
   - 查看結果和流動體制分類

2. **批量計算**
   - 在文字框中輸入多個 y 值（每行一個）
   - 或從檔案加載 y 值
   - 輸入常數參數
   - 點擊「批量計算」按鈕
   - 一鍵匯出結果到 CSV 或 Excel

3. **查看歷史記錄**
   - 所有計算自動保存到歷史記錄
   - 可刪除單筆或清除全部記錄
   - 支援從歷史匯出結果

4. **參考圖表**
   - 查看 y+ 範圍的視覺化表示
   - 了解不同流動體制的特徵
   - 查看 RANS、LES、DNS 的應用建議

## 項目結構

```
d:\test/
├── main.py                    # 應用程式入口點
├── test_core.py              # 核心功能測試
├── pyproject.toml            # 專案配置
├── README.md                 # 本檔案
├── data/
│   └── fluids.json           # 流體物性資料
├── src/
│   ├── __init__.py
│   ├── calculator.py         # y+ 計算核心模組
│   ├── fluids_db.py         # 流體資料庫
│   ├── constants.py          # 常數和設定
│   ├── data_manager.py       # 資料管理和匯出
│   └── data_manager_wrapper.py
├── ui/
│   ├── __init__.py
│   ├── main_window.py        # 主視窗
│   ├── calculation_tab.py    # 單點計算標籤頁
│   ├── batch_tab.py          # 批量計算標籤頁
│   ├── history_tab.py        # 歷史記錄標籤頁
│   └── reference_tab.py      # 參考圖表標籤頁
├── utils/
│   └── __init__.py
├── resources/
└── .venv314/                 # 虛擬環境
```

## 測試結果

已通過以下核心功能測試：

✓ 方法 1 計算（y+ = (y × u*) / ν）
✓ 方法 2 計算（y+ = √(ρ × τ_w × y) / μ）
✓ 批量計算（5 個 y 值，耗時 0.000065 秒）
✓ 流體資料庫（10 種預設流體）
✓ 流動體制分類（黏性層、緩衝層、湍流層）
✓ 輸入驗證（負值檢測、零值檢測）

## 計算方法說明

### 方法 1：基於摩擦速度

$$y^+ = \frac{y \cdot u^*}{\nu}$$

其中：
- $y$：壁距離 [m]
- $u^*$：摩擦速度 [m/s]
- $\nu$：動力黏度 [m²/s]

### 方法 2：基於壁剪力

$$y^+ = \frac{\sqrt{\rho \cdot \tau_w \cdot y}}{\mu}$$

其中：
- $y$：壁距離 [m]
- $\rho$：密度 [kg/m³]
- $\tau_w$：壁剪力 [Pa]
- $\mu$：動力黏度 [Pa·s]

## Y+ 範圍指南

| 流動體制 | Y+ 範圍 | 特徵 | 應用 |
|--------|--------|------|------|
| 黏性層 | y+ < 1.0 | 黏性效應主導 | wall-resolved LES/DNS |
| 緩衝層 | 1 ≤ y+ ≤ 30 | 混合效應 | 特殊處理區域 |
| 湍流層 | y+ > 30 | �慣性力主導 | 壁函數/粗網格 |

## 應用建議

- **RANS (wall-resolving)**：y+ < 1
- **RANS with wall functions**：30 < y+ < 300
- **Wall-modeled LES**：30 < y+ < 300
- **Wall-resolved LES**：y+ < 1
- **DNS**：y+ < 1, Δx+ < 5, Δz+ < 3

## 作者

CFD Developer

## 授權

MIT License

## Star History

[![Star History Chart](https://api.star-history.com/svg?repos=LostSunset/y_plus&type=Date)](https://star-history.com/#LostSunset/y_plus&Date)

---

**最後更新**：2026 年 2 月 6 日
**版本**：1.0.0
