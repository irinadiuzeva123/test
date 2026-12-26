import pandas as pd
import matplotlib.pyplot as plt

data = {
    "Банк": [
        "Сбербанк", "ВТБ", "Газпромбанк", "Альфа-Банк",
        "ПСБ", "Россельхозбанк", "МКБ", "Совкомбанк",
        "Т-Банк", "Банк ДОМ.РФ"
    ],
    "Капитал": [
        6941.3, 2029.4, 1420.4, 967.0,
        637.9, 564.5, 382.4, 369.2,
        310.4, 345.9
    ]
}

df = pd.DataFrame(data)
df = df.sort_values("Капитал")

plt.figure(figsize=(11, 7))
plt.barh(df["Банк"], df["Капитал"])
plt.title("Капитал крупнейших российских банков на 01.01.2025")
plt.xlabel("Млрд рублей")
plt.ylabel("Банк")
plt.tight_layout()

plt.savefig("data/processed/capital_top10_2024.png", dpi=300)
plt.show()
