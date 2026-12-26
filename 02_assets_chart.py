
import pandas as pd
import matplotlib.pyplot as plt
import os

# Данные на 01.01.2025, млрд рублей
data = {
    "Банк": [
        "Сбербанк", "ВТБ", "Газпромбанк", "Альфа-Банк",
        "ПСБ", "Россельхозбанк", "МКБ",
        "Совкомбанк", "Т-Банк", "Банк ДОМ.РФ"
    ],
    "Активы": [
        58073.01, 33033.19, 17624.61, 11342.07,
        10125.98, 5542.12, 5104.26, 3826.80,
        3758.67, 3562.90
    ]
}

df = pd.DataFrame(data)

# Сортировка банков
df = df.sort_values("Активы")

# Построение графика
plt.figure(figsize=(11, 7))
plt.barh(df["Банк"], df["Активы"])

plt.title("Активы крупнейших банков России по итогам 2024 года")
plt.xlabel("Активы, млрд рублей")
plt.ylabel("Банк")
plt.grid(axis="x", alpha=0.3)
plt.tight_layout()

os.makedirs("data/processed", exist_ok=True)
plt.savefig("data/processed/assets_top10_2024.png", dpi=300)
plt.show()

# Анализ
print("\nАНАЛИЗ АКТИВОВ")
print("Лидер:", df.iloc[-1]["Банк"])
print("Активы лидера:", round(df.iloc[-1]["Активы"], 2), "млрд руб.")
print("Минимальные активы:", round(df.iloc[0]["Активы"], 2), "млрд руб.")
print(
    "Разница между лидером и последним банком:",
    round(df.iloc[-1]["Активы"] / df.iloc[0]["Активы"], 2),
    "раз"
)

