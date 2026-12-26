import pandas as pd
import matplotlib.pyplot as plt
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
    ]
}

df = pd.DataFrame(data)

total = df["Активы"].sum()
df["Доля"] = df["Активы"] / total * 100

plt.figure(figsize=(10, 8))
plt.pie(
    df["Активы"],
    labels=df["Банк"],
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Доли крупнейших банков в совокупных активах десятки")
plt.tight_layout()

os.makedirs("data/processed", exist_ok=True)
plt.savefig("data/processed/market_share_2024.png", dpi=300)

print("\nДОЛИ БАНКОВ В СОВОКУПНЫХ АКТИВАХ")
print(df[["Банк", "Доля"]].sort_values("Доля", ascending=False).to_string(
    index=False,
    formatters={"Доля": "{:.2f}%".format}
))
print("\nСовокупные активы:", round(total, 2), "млрд рублей")
