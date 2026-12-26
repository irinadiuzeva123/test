import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

source = Path("data/processed/sberbank_101_accounts.csv")
charts = Path("outputs/charts")
tables = Path("outputs/tables")

charts.mkdir(parents=True, exist_ok=True)
tables.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(source)

for col in ["vitg_sum", "iitg_sum"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df["numsc"] = df["numsc"].astype(str)
df["difference"] = df["vitg_sum"] - df["iitg_sum"]

df = df.sort_values("vitg_sum", ascending=False)

# Таблица топ-15 счетов
top = df.head(15).copy()
top.to_excel(tables / "sberbank_top15.xlsx", index=False)

# Общий стиль
plt.rcParams["figure.figsize"] = (12, 7)
plt.rcParams["font.size"] = 10

# График 1. Топ-15 счетов по vitg
fig, ax = plt.subplots()
plot_data = top.sort_values("vitg_sum")

ax.barh(plot_data["numsc"], plot_data["vitg_sum"])
ax.set_title("Сбербанк: 15 крупнейших счетов по показателю vitg")
ax.set_xlabel("Значение vitg")
ax.set_ylabel("Номер счёта")
ax.grid(axis="x", alpha=0.25)
fig.tight_layout()
fig.savefig(charts / "01_top_accounts.png", dpi=300)
plt.close(fig)

# График 2. Сравнение vitg и iitg
fig, ax = plt.subplots()

positions = range(len(top))
height = 0.38

ax.barh(
    [p - height/2 for p in positions],
    top["vitg_sum"], height, label="vitg"
)
ax.barh(
    [p + height/2 for p in positions],
    top["iitg_sum"], height, label="iitg"
)

ax.set_yticks(list(positions))
ax.set_yticklabels(top["numsc"])
ax.set_title("Сравнение показателей vitg и iitg")
ax.set_xlabel("Значение")
ax.set_ylabel("Номер счёта")
ax.legend()
ax.grid(axis="x", alpha=0.25)
fig.tight_layout()
fig.savefig(charts / "02_comparison.png", dpi=300)
plt.close(fig)

# График 3. Количество записей по счетам
fig, ax = plt.subplots()
count_data = df.sort_values("records", ascending=False).head(15)
count_data = count_data.sort_values("records")

ax.barh(count_data["numsc"], count_data["records"])
ax.set_title("15 счетов с наибольшим количеством записей")
ax.set_xlabel("Количество записей")
ax.set_ylabel("Номер счёта")
ax.grid(axis="x", alpha=0.25)
fig.tight_layout()
fig.savefig(charts / "03_records.png", dpi=300)
plt.close(fig)

print("Готово! Созданы 3 диаграммы и таблица Excel.")
print("Графики:", charts)
print("Таблица:", tables)
