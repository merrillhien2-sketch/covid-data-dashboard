# -*- coding: utf-8 -*-
"""生成模拟多国疫情时间序列数据（多波次传播 + 疫苗接种抑制死亡的动力学逻辑）"""
import numpy as np
import pandas as pd
from pathlib import Path

rng = np.random.default_rng(23)

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

DATES = pd.date_range("2021-01-01", "2022-12-31", freq="D")
T = len(DATES)

countries = {
    "甲国": {"pop": 1400, "waves": [(60, 90, 60), (280, 120, 80), (500, 150, 110), (680, 100, 150)]},
    "乙国": {"pop": 330, "waves": [(30, 100, 50), (240, 130, 90), (480, 170, 120), (660, 120, 200)]},
    "丙国": {"pop": 660, "waves": [(80, 110, 40), (300, 140, 70), (520, 160, 100), (700, 110, 130)]},
    "丁国": {"pop": 125, "waves": [(120, 90, 30), (330, 130, 50), (560, 150, 70)]},
    "戊国": {"pop": 210, "waves": [(150, 100, 25), (360, 150, 60), (590, 140, 80)]},
    "己国": {"pop": 470, "waves": [(90, 120, 35), (310, 150, 55), (540, 170, 85), (690, 90, 140)]},
    "庚国": {"pop": 84, "waves": [(100, 110, 20), (350, 140, 40), (570, 160, 60)]},
    "辛国": {"pop": 145, "waves": [(130, 100, 28), (380, 150, 45), (600, 130, 70)]},
}
vax_speed = {"甲国": 0.010, "乙国": 0.008, "丙国": 0.009, "丁国": 0.011,
             "戊国": 0.007, "己国": 0.008, "庚国": 0.009, "辛国": 0.006}

rows = []
for country, cfg in countries.items():
    daily_new = np.zeros(T)
    for peak_day, width, scale in cfg["waves"]:
        daily_new += scale * np.exp(-((np.arange(T) - peak_day) ** 2) / (2 * width ** 2))
    daily_new *= cfg["pop"] / 100
    daily_new = (daily_new * rng.lognormal(0, 0.25, T)).astype(int)
    daily_new = np.clip(daily_new, 0, None)

    vax = 1 / (1 + np.exp(-(np.arange(T) - 120) * vax_speed[country] * 30))
    cfr_base = rng.uniform(0.012, 0.022)
    deaths_shifted = np.roll(daily_new, 14)
    deaths_shifted[:14] = 0
    cfr_series = cfr_base * (1 - 0.65 * vax)
    daily_deaths = (deaths_shifted * cfr_series * rng.lognormal(0, 0.2, T)).astype(int)
    daily_deaths = np.clip(daily_deaths, 0, None)

    for i in range(T):
        rows.append({
            "date": DATES[i].strftime("%Y-%m-%d"),
            "country": country,
            "new_cases": daily_new[i],
            "new_deaths": daily_deaths[i],
            "vaccination_rate": round(float(vax[i]), 4),
        })

df = pd.DataFrame(rows)
df["cum_cases"] = df.groupby("country")["new_cases"].cumsum()
df["cum_deaths"] = df.groupby("country")["new_deaths"].cumsum()
df.to_csv(DATA_DIR / "epidemic_data.csv", index=False, encoding="utf-8-sig")
print(f"生成 {len(df)} 行数据，覆盖 {df['country'].nunique()} 个国家 "
      f"({df['date'].min()} ~ {df['date'].max()}) -> data/epidemic_data.csv")
