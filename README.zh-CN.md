# 交互式绘图与 CPPI 蒙特卡罗模拟

本项目提供一组金融风险与资产配置工具函数，以及一个可交互的 Jupyter Notebook，用于展示 GBM（几何布朗运动）价格模拟和 CPPI 策略的蒙特卡罗回测。

## 功能概览

- GBM 价格路径与收益路径模拟
- CPPI 策略回测与可视化
- 组合优化与风险度量（VaR/CVaR、偏度、峰度、夏普等）
- 债券定价与久期相关工具

## 目录结构

- `edhec_risk_kit.py`：核心函数库
- `notebook.ipynb`：交互式演示
- `tests/`：基础单元测试

## 安装

建议使用虚拟环境：

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

如果需要运行 Notebook：

```bash
pip install -e .[notebook]
```

## 快速上手

```python
import pandas as pd
import edhec_risk_kit as erk

prices = erk.gbm(n_years=1, n_scenarios=10, s_0=100)
returns = prices.pct_change().dropna()

result = erk.run_cppi(returns, m=3, start=100, floor=0.8)
wealth = result["Wealth"]
```

## 运行 Notebook

在项目根目录执行：

```bash
jupyter notebook notebook.ipynb
```

## 运行测试

```bash
pytest
```

或使用脚本：

```bash
./scripts/run_tests.sh
```

## 数据说明

部分函数（如 Fama-French、行业组合等）依赖外部数据文件（例如 `data/` 目录）。当前仓库未包含这些数据，使用相关函数前请按需补齐数据路径。
