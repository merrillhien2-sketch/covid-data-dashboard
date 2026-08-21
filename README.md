# 疫情数据可视化分析 | Epidemic Data Visualization

构建多国疫情时间序列数据集（8 国 × 730 天），完成全球趋势、国家对比、疫苗效果评估等多维度可视化分析，量化疫苗接种对病死率的影响。

## 业务问题

- 疫情在全球的传播呈现怎样的波次规律？
- 国家之间的严重程度和病死率差异有多大？
- 疫苗接种是否有效降低了病死率？能量化吗？

## 核心结果

| 指标 | 数值 |
|------|------|
| 数据规模 | 5,840 行（8 国 × 730 天） |
| 时间跨度 | 2021-01-01 ~ 2022-12-31 |
| 累计确诊 | 314 万例 |
| 整体病死率 | 0.53% |
| **接种率 vs 病死率相关系数** | **r = −0.41（显著负相关）** |

关键发现：三波明显的全球传播高峰；死亡曲线系统性滞后确诊曲线约 2 周；分季度散点分析显示疫苗接种率与病死率显著负相关，验证疫苗对重症死亡的保护效果。

## 目录结构

```
covid-data-dashboard/
├── src/
│   ├── generate_data.py   # 生成多波次传播+疫苗动力学的疫情时间序列
│   └── analysis.py        # 全球趋势/国家对比/滚动对比/疫苗效果回归分析
├── data/
├── output/
└── README.md
```

## 快速开始

```bash
pip install -r requirements.txt
python src/generate_data.py
python src/analysis.py
```

## 输出示例

- `output/01_global_trend.png` — 全球周新增确诊与死亡趋势
- `output/02_country_compare.png` — 各国累计确诊与病死率对比
- `output/03_six_countries.png` — 主要国家 7 日滚动新增对比
- `output/04_vaccine_effect.png` — 接种率与病死率散点回归（分季度着色）
- `output/summary_report.md` — 完整分析报告

## 技术栈

Python · Pandas · 时间序列分析 · 滚动窗口平滑 · 相关分析 · 线性回归 · Matplotlib

## 说明

数据为模拟生成（传播采用多波高斯叠加模拟变异株更替，死亡按 14 天滞后 × 病死率生成，病死率随接种率上升而衰减），`generate_data.py` 可复现。分析流程可直接替换为 [Our World in Data COVID-19](https://github.com/owid/covid-19-data) 等真实开源数据集。
