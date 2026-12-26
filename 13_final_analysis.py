
import pandas as pd
from pathlib import Path

# ==========================================
# 1. ЗАГРУЗКА ДАННЫХ
# ==========================================

FILE = Path("data/processed/final_bank_analysis.xlsx")

df = pd.read_excel(FILE)

df = df.sort_values("Активы", ascending=False).reset_index(drop=True)

# ==========================================
# 2. ОСНОВНЫЕ ПОКАЗАТЕЛИ
# ==========================================

total_assets = df["Активы"].sum()
total_profit = df["Прибыль"].sum()

top3_assets = df.head(3)["Активы"].sum()
top5_assets = df.head(5)["Активы"].sum()

top3_share = top3_assets / total_assets * 100
top5_share = top5_assets / total_assets * 100

print("\n" + "=" * 60)
print("1. КОНЦЕНТРАЦИЯ АКТИВОВ")
print("=" * 60)

print(f"Совокупные активы банков: {total_assets:,.2f} млрд руб.")
print(f"Совокупная прибыль банков: {total_profit:,.2f} млрд руб.")
print(f"Доля трех крупнейших банков: {top3_share:.2f}%")
print(f"Доля пяти крупнейших банков: {top5_share:.2f}%")

# ==========================================
# 3. СРАВНЕНИЕ АКТИВОВ И ПРИБЫЛИ
# ==========================================

df["Разница долей"] = (
    df["Доля прибыли, %"] - df["Доля активов, %"]
)

print("\n" + "=" * 60)
print("2. СООТНОШЕНИЕ ДОЛЕЙ АКТИВОВ И ПРИБЫЛИ")
print("=" * 60)

for _, row in df.iterrows():
    if row["Разница долей"] > 0:
        result = "Доля прибыли выше доли активов"
    elif row["Разница долей"] < 0:
        result = "Доля прибыли ниже доли активов"
    else:
        result = "Доли практически равны"

    print(
        f"{row['Банк']}: "
        f"{row['Разница долей']:+.2f} п.п. — {result}"
    )

# ==========================================
# 4. АНАЛИЗ РЕНТАБЕЛЬНОСТИ
# ==========================================

print("\n" + "=" * 60)
print("3. РЕНТАБЕЛЬНОСТЬ АКТИВОВ (ROA)")
print("=" * 60)

print(f"Среднее значение ROA: {df['ROA, %'].mean():.2f}%")
print(f"Максимальное ROA: {df.loc[df['ROA, %'].idxmax(), 'Банк']} "
      f"({df['ROA, %'].max():.2f}%)")
print(f"Минимальное ROA: {df.loc[df['ROA, %'].idxmin(), 'Банк']} "
      f"({df['ROA, %'].min():.2f}%)")

# ==========================================
# 5. АНАЛИЗ КЛАСТЕРОВ
# ==========================================

print("\n" + "=" * 60)
print("4. ХАРАКТЕРИСТИКА КЛАСТЕРОВ")
print("=" * 60)

cluster_profile = df.groupby("Кластер").agg(
    Количество_банков=("Банк", "count"),
    Средние_активы=("Активы", "mean"),
    Средняя_прибыль=("Прибыль", "mean"),
    Среднее_ROA=("ROA, %", "mean"),
    Суммарные_активы=("Активы", "sum"),
    Суммарная_прибыль=("Прибыль", "sum")
)

cluster_profile["Доля активов, %"] = (
    cluster_profile["Суммарные_активы"] / total_assets * 100
)

cluster_profile["Доля прибыли, %"] = (
    cluster_profile["Суммарная_прибыль"] / total_profit * 100
)

print(cluster_profile.round(2).to_string())

# ==========================================
# 6. СОСТАВ КЛАСТЕРОВ
# ==========================================

print("\n" + "=" * 60)
print("5. СОСТАВ КАЖДОГО КЛАСТЕРА")
print("=" * 60)

for cluster in sorted(df["Кластер"].unique()):
    banks = df.loc[
        df["Кластер"] == cluster, "Банк"
    ].tolist()

    print(f"\nКластер {cluster}:")
    for bank in banks:
        print(f" - {bank}")

# ==========================================
# 7. СОХРАНЕНИЕ РЕЗУЛЬТАТОВ
# ==========================================

OUTPUT = Path("data/processed/final_analysis.xlsx")

with pd.ExcelWriter(OUTPUT) as writer:
    df.to_excel(
        writer,
        sheet_name="Анализ банков",
        index=False
    )

    cluster_profile.round(2).to_excel(
        writer,
        sheet_name="Профили кластеров"
    )

print("\n" + "=" * 60)
print("АНАЛИЗ ЗАВЕРШЁН")
print(f"Результаты сохранены: {OUTPUT}")
print("=" * 60)
