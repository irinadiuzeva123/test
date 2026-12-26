
import pandas as pd
import os

# Загружаем данные
df = pd.read_csv("data/processed/clustering_results.csv")
profit_share = pd.read_csv("data/processed/profit_share_2024.csv")

# Рассчитываем доли активов
df["Доля активов, %"] = (
    df["Активы"] / df["Активы"].sum() * 100
).round(2)

# Добавляем доли прибыли
df = df.merge(
    profit_share[["Банк", "Доля"]],
    on="Банк",
    how="left"
)

df = df.rename(columns={"Доля": "Доля прибыли, %"})

# Рассчитываем ROA
df["ROA, %"] = (
    df["Прибыль"] / df["Активы"] * 100
).round(2)

# Сортируем банки по активам
df = df.sort_values("Активы", ascending=False)

# Сохраняем Excel
os.makedirs("data/processed", exist_ok=True)

df.to_excel(
    "data/processed/final_bank_analysis.xlsx",
    index=False
)

print("\nИТОГОВАЯ ТАБЛИЦА")
print(df.to_string(index=False))
print("\nТаблица сохранена в final_bank_analysis.xlsx")
