
import pandas as pd
import matplotlib.pyplot as plt
import os

data = {
    "Банк": [
        "Сбербанк", "ВТБ", "Газпромбанк", "Альфа-Банк",
        "ПСБ", "Россельхозбанк", "МКБ",
        "Совкомбанк", "Т-Банк", "Банк ДОМ.РФ"
    ],
    "Прибыль": [
        1562.38, 609.97, 209.48, 199.61,
        104.49, 49.65, 31.85, 42.82, 60.72, 45.82
    ]
}

df = pd.DataFrame(data)
df = df.sort_values("Прибыль")

plt.figure(figsize=(11, 7))
plt.barh(df["Банк"], df["Прибыль"])

plt.title("Чистая прибыль крупнейших банков России за 2024 год")
plt.xlabel("Прибыль, млрд рублей")
plt.ylabel("Банк")
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()

os.makedirs("data/processed", exist_ok=True)
plt.savefig("data/processed/profit_top10_2024.png", dpi=300)
plt.show()

print("\nАНАЛИЗ ПРИБЫЛИ")
print("Лидер:", df.iloc[-1]["Банк"])
print("Максимальная прибыль:", df["Прибыль"].max(), "млрд руб.")
print("Минимальная прибыль:", df["Прибыль"].min(), "млрд руб.")
print("Средняя прибыль:", round(df["Прибыль"].mean(), 2), "млрд руб.")
print(
    "Доля Сбербанка в прибыли выборки:",
    round(df.loc[df["Банк"] == "Сбербанк", "Прибыль"].iloc[0]
          / df["Прибыль"].sum() * 100, 2),
    "%"
)
