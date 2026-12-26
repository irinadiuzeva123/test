
import pandas as pd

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

total = df["Прибыль"].sum()
df["Доля"] = df["Прибыль"] / total * 100

df = df.sort_values("Доля", ascending=False)

print("\nДОЛИ БАНКОВ В СОВОКУПНОЙ ПРИБЫЛИ")
print(df[["Банк", "Доля"]].to_string(
    index=False,
    formatters={"Доля": "{:.2f}%".format}
))

print(f"\nСовокупная прибыль: {total:.2f} млрд рублей")

df.to_csv(
    "data/processed/profit_share_2024.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nТаблица сохранена.")
