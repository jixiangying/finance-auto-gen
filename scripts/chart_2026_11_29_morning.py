from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib import font_manager

plt.rcParams["font.family"] = "STHeiti"
plt.rcParams["axes.unicode_minus"] = False
prop = font_manager.FontProperties(family="STHeiti")
font_manager.findfont(prop, fallback_to_default=False)

assets = [
    ("标普 500", "7,297.49 点", "+1.60%", "+5.60%"),
    ("纳斯达克综合", "24,129.50 点", "+2.31%", "+6.68%"),
    ("道琼斯工业", "50,774.94 点", "+1.18%", "+5.46%"),
    ("罗素 2000", "2,750.30 点", "+1.71%", "+6.53%"),
    ("上证指数", "3,606.49 点", "+3.73%", "+2.06%"),
    ("深证成指", "10,814.02 点", "+7.24%", "+5.44%"),
    ("创业板指", "2,443.96 点", "+11.61%", "+10.48%"),
    ("科创 50", "1,346.25 点", "+15.07%", "+9.35%"),
    ("恒生指数", "22,694.77 点", "+2.11%", "+1.27%"),
    ("恒生科技", "3,637.88 点", "+6.45%", "+3.61%"),
    ("美国 10 年期国债收益率", "4.94%", "+9 BP", "+2 BP"),
    ("美元指数", "104.01", "+0.33%", "+0.19%"),
    ("COMEX 黄金期货", "3,639.60 美元/盎司", "+2.94%", "+3.53%"),
    ("NYMEX WTI 原油", "83.08 美元/桶", "-0.72%", "-1.07%"),
    ("比特币（周五收盘）", "59,866.37 美元", "-1.04%", "+1.82%"),
    ("USD/CNH（跌=人民币升值）", "6.6480", "-0.16%", "-0.26%"),
]

fig, axes = plt.subplots(4, 4, figsize=(20, 15), facecolor="#F3F5F8")
fig.suptitle("全球核心资产周度复盘｜2026.11.23—11.27", fontsize=30, fontproperties=prop, fontweight="bold", color="#182130", y=1.03)
fig.text(0.5, 0.985, "周五单日与全周累计并列 · 涨红跌绿 · 收盘终值", ha="center", fontsize=16, fontproperties=prop, color="#657084")

for ax, (name, value, day, week) in zip(axes.flat, assets):
    ax.set_facecolor("white")
    for spine in ax.spines.values():
        spine.set_color("#DFE4EB")
        spine.set_linewidth(1.5)
    color = "#D92D20" if not day.startswith("-") else "#079455"
    week_color = "#D92D20" if not week.startswith("-") else "#079455"
    ax.text(0.06, 0.84, name, transform=ax.transAxes, fontsize=16, fontproperties=prop, fontweight="bold", color="#263244", va="top")
    ax.text(0.06, 0.59, value, transform=ax.transAxes, fontsize=19, fontproperties=prop, fontweight="bold", color="#111827", va="center")
    ax.text(0.06, 0.31, "周五单日", transform=ax.transAxes, fontsize=12, fontproperties=prop, color="#7A8494")
    ax.text(0.94, 0.31, day, transform=ax.transAxes, fontsize=18, fontproperties=prop, fontweight="bold", color=color, ha="right")
    ax.text(0.06, 0.11, "全周累计", transform=ax.transAxes, fontsize=12, fontproperties=prop, color="#7A8494")
    ax.text(0.94, 0.11, week, transform=ax.transAxes, fontsize=18, fontproperties=prop, fontweight="bold", color=week_color, ha="right")
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_xticklabels([], fontproperties=prop)
    ax.set_yticklabels([], fontproperties=prop)

fig.text(0.5, 0.018, "数据：Yahoo Finance、东方财富、美国财政部；美债采用官方取整值，BP 为基点", ha="center", fontsize=12, fontproperties=prop, color="#7A8494")
plt.subplots_adjust(left=0.035, right=0.965, top=0.92, bottom=0.055, wspace=0.16, hspace=0.22)
output = Path(__file__).resolve().parents[1] / "images" / "charts" / "chart_2026_11_29_morning.png"
output.parent.mkdir(parents=True, exist_ok=True)
fig.savefig(output, dpi=150, bbox_inches="tight", facecolor=fig.get_facecolor())
print(output)
