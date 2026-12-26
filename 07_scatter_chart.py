import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import os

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
    ],
    "Прибыль": [
        1562.38, 609.97, 209.48, 199.61,
        104.49, 49.65, 31.85, 42.82,
        60.72, 45.82
    ]
}

df = pd.DataFrame(data)

plt.figure(figsize=(11, 7))
plt.scatter(df["Активы"], df["Прибыль"], s=90)

for _, row in df.iterrows():
    plt.annotate(
        row["Банк"],
        (row["Активы"], row["Прибыль"]),
        xytext=(5, 5),
        textcoords="offset points",
        fontsize=8
    )

plt.title("Зависимость чистой прибыли от активов банков")
plt.xlabel("Активы, млрд рублей")
plt.ylabel("Чистая прибыль, млрд рублей")
plt.grid(alpha=0.3)
plt.tight_layout()

os.makedirs("data/processed", exist_ok=True)
plt.savefig("data/processed/assets_profit_scatter.png", dpi=300)

correlation = df["Активы"].corr(df["Прибыль"])
print("Корреляция активов и прибыли:", round(correlation, 3))
print("\nГрафик сохранён в data/processed/assets_profit_scatter.png")
