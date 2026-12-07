from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

data_path = Path("data/processed/Nigeria_CPI_2026_Cleaned.xlsx")
out_dir = Path("outputs")
out_dir.mkdir(parents=True, exist_ok=True)

xls = pd.ExcelFile(data_path)
nat = pd.read_excel(xls, sheet_name="National_CPI_Extract").sort_values(
    "Date").reset_index(drop=True)
cat = pd.read_excel(xls, sheet_name="Category_CPI_Extract")
urb = pd.read_excel(xls, sheet_name="Urban_CPI_Extract")
rur = pd.read_excel(xls, sheet_name="Rural_CPI_Extract")
sta = pd.read_excel(xls, sheet_name="State_CPI_Extract")

for df in [nat, cat, urb, rur, sta]:
    df["Date"] = pd.to_datetime(df["Date"])

plt.style.use("seaborn-v0_8-whitegrid")

# 1. National YoY & MoM Trajectory (PS1 & PS2)
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(11, 7.8))
x = np.arange(len(nat))
labels = [d.strftime("%b %y") for d in nat["Date"]]

ax1.plot(x, nat["Headline Inflation YoY (%)"], marker="o",
         linewidth=2.4, color="#1b4965", label="Headline YoY (%)")
ax1.plot(x, nat["Food Inflation YoY (%)"], marker="s",
         linewidth=2.2, color="#d95f02", label="Food YoY (%)")
ax1.plot(x, nat["Core Inflation YoY (%)"], marker="^",
         linewidth=2.2, color="#1b9e77", label="Core YoY (%)")
ax1.set_title("Nigeria National Inflation Trajectory: YoY vs. MoM (Jan 2025 – Jul 2026)",
              fontsize=13, fontweight="bold", pad=10)
ax1.set_ylabel("YoY Inflation (%)", fontsize=10, fontweight="bold")
ax1.set_xticks(x)
ax1.set_xticklabels([])
ax1.legend(loc="upper right", frameon=True)
ax1.annotate("Food trough: 8.89%\n(Jan 2026)", xy=(12, 8.89), xytext=(8.2, 10.2),
             arrowprops=dict(arrowstyle="->", color="#d95f02"), fontsize=8.5, fontweight="bold", color="#d95f02")
ax1.annotate("Food rebound:\n20.31% (Jul 2026)", xy=(18, 20.31), xytext=(14.3, 22.3),
             arrowprops=dict(arrowstyle="->", color="#d95f02"), fontsize=8.5, fontweight="bold", color="#d95f02")

width = 0.28
ax2.bar(x - width, nat["Headline Inflation MoM (%)"],
        width=width, color="#1b4965", label="Headline MoM (%)")
ax2.bar(x, nat["Food Inflation MoM (%)"], width=width,
        color="#d95f02", label="Food MoM (%)")
ax2.bar(x + width, nat["Core Inflation MoM (%)"],
        width=width, color="#1b9e77", label="Core MoM (%)")
ax2.axhline(0, color="black", linewidth=0.9)
ax2.set_ylabel("MoM Change (%)", fontsize=10, fontweight="bold")
ax2.set_xticks(x)
ax2.set_xticklabels(labels, rotation=45, ha="right")
ax2.legend(loc="upper left", frameon=True)

plt.tight_layout()
plt.savefig(out_dir / "01_national_inflation_trends.png", dpi=200)
plt.close()

# 2. Sectoral Growth & Urban vs. Rural Divergence (PS3 & PS4)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.5, 5.2))

cat_piv = cat.pivot(index="Date", columns="Category",
                    values="CPI Index").sort_index()
pct_growth = (((cat_piv.loc["2026-07-01"] - cat_piv.loc["2025-01-01"]
                ) / cat_piv.loc["2025-01-01"]) * 100).sort_values()
colors_bar = ["#6c757d" if c ==
              "All Items" else "#1b4965" for c in pct_growth.index]
bars = ax1.barh(pct_growth.index, pct_growth.values,
                color=colors_bar, height=0.55)
ax1.set_title("Cumulative CPI Growth by Sector\n(Jan 2025 – Jul 2026)",
              fontsize=11.5, fontweight="bold")
ax1.set_xlabel("Cumulative Index Growth (%)", fontsize=10, fontweight="bold")
ax1.set_xlim(0, 46)
for bar in bars:
    w = bar.get_width()
    ax1.text(w + 0.8, bar.get_y() + bar.get_height() / 2,
             f"{w:.1f}%", va="center", fontsize=9.5, fontweight="bold")

ur_all = pd.merge(urb[urb["Category"] == "All Items"],
                  rur[rur["Category"] == "All Items"], on="Date").sort_values("Date")
ur_food = pd.merge(urb[urb["Category"] == "Food"],
                   rur[rur["Category"] == "Food"], on="Date").sort_values("Date")

ax2.plot(x, ur_all["Urban CPI Index"], marker="o",
         linewidth=2.2, color="#1b4965", label="Urban All Items")
ax2.plot(x, ur_all["Rural CPI Index"], marker="o", linestyle="--",
         linewidth=2.2, color="#62b6cb", label="Rural All Items")
ax2.plot(x, ur_food["Urban CPI Index"], marker="s",
         linewidth=2.2, color="#d95f02", label="Urban Food")
ax2.plot(x, ur_food["Rural CPI Index"], marker="s", linestyle="--",
         linewidth=2.2, color="#fc8d62", label="Rural Food")
ax2.set_title("Urban vs. Rural CPI Trajectory\n(Base: 2024 = 100)",
              fontsize=11.5, fontweight="bold")
ax2.set_ylabel("CPI Index", fontsize=10, fontweight="bold")
ax2.set_xticks(x[::2])
ax2.set_xticklabels([labels[i] for i in range(
    0, len(labels), 2)], rotation=45, ha="right")
ax2.legend(loc="upper left", fontsize=8.5, frameon=True)

plt.tight_layout()
plt.savefig(out_dir / "02_sectoral_and_urban_rural.png", dpi=200)
plt.close()

# 3. State Hotspots & Food-over-Headline Spread (PS5 & PS6)
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 6))

top_bottom_all = pd.concat([
    sta.sort_values("All Items Inflation YoY(%)", ascending=False).head(6),
    sta.sort_values("All Items Inflation YoY(%)", ascending=False).tail(5)
]).sort_values("All Items Inflation YoY(%)", ascending=True)

bar_colors = ["#2a9d8f" if v <
              15.43 else "#e76f51" for v in top_bottom_all["All Items Inflation YoY(%)"]]
bars1 = ax1.barh(
    top_bottom_all["State"], top_bottom_all["All Items Inflation YoY(%)"], color=bar_colors, height=0.62)
ax1.axvline(15.43, color="#1b4965", linestyle="--",
            linewidth=1.3, label="National YoY (15.43%)")
ax1.set_title("Top & Bottom States: All Items YoY %\n(July 2026)",
              fontsize=11.5, fontweight="bold")
ax1.set_xlabel("All Items YoY Inflation (%)", fontsize=10, fontweight="bold")
ax1.set_xlim(0, 39)
ax1.legend(loc="lower right", fontsize=8.5)
for bar in bars1:
    w = bar.get_width()
    ax1.text(w + 0.5, bar.get_y() + bar.get_height() / 2,
             f"{w:.1f}%", va="center", fontsize=8.5, fontweight="bold")

sta["Food_Spread"] = sta["Food Inflation YoY(%)"] - \
    sta["All Items Inflation YoY(%)"]
top_spread = sta.sort_values("Food_Spread", ascending=False).head(
    10).sort_values("Food_Spread", ascending=True)
y_pos = np.arange(len(top_spread))
ax2.barh(y_pos - 0.18, top_spread["Food Inflation YoY(%)"],
         height=0.35, color="#d95f02", label="Food YoY (%)")
ax2.barh(y_pos + 0.18, top_spread["All Items Inflation YoY(%)"],
         height=0.35, color="#1b4965", label="All Items YoY (%)")
ax2.set_yticks(y_pos)
ax2.set_yticklabels(top_spread["State"])
ax2.set_title("Top 10 States by Food-over-Headline Spread\n(July 2026)",
              fontsize=11.5, fontweight="bold")
ax2.set_xlabel("YoY Inflation (%)", fontsize=10, fontweight="bold")
ax2.legend(loc="lower right", fontsize=8.5)

plt.tight_layout()
plt.savefig(out_dir / "03_state_hotspots_and_food_spread.png", dpi=200)
plt.close()

print("Charts saved successfully to outputs/")
