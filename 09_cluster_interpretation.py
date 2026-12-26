
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
import os

# Загружаем исходную таблицу
df = pd.read_csv("data/processed/clustering_results.csv")

# Рассчитываем рентабельность активов
df["ROA, %"] = df["Прибыль"] / df["Активы"] * 100

# Подготавливаем показатели для кластеризации
X = df[["Активы", "Прибыль"]]
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Сравниваем два варианта кластеризации
results = {}

for k in [2, 3]:
    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=20
    )

    df[f"Кластер_{k}"] = model.fit_predict(X_scaled) + 1

    profile = df.groupby(f"Кластер_{k}").agg(
        Количество_банков=("Банк", "count"),
        Средние_активы=("Активы", "mean"),
        Средняя_прибыль=("Прибыль", "mean"),
        Средний_ROA=("ROA, %", "mean")
    ).round(2)

    results[k] = profile

# Сохраняем результаты в Excel
os.makedirs("data/processed", exist_ok=True)

with pd.ExcelWriter(
    "data/processed/cluster_interpretation.xlsx"
) as writer:

    df.to_excel(writer, sheet_name="Банки и кластеры", index=False)
    results[2].to_excel(writer, sheet_name="Профиль 2 кластеров")
    results[3].to_excel(writer, sheet_name="Профиль 3 кластеров")

print("ТАБЛИЦА БАНКОВ")
print(df.to_string(index=False))

print("\nПРОФИЛЬ 2 КЛАСТЕРОВ")
print(results[2])

print("\nПРОФИЛЬ 3 КЛАСТЕРОВ")
print(results[3])

print("\nФайл сохранён: data/processed/cluster_interpretation.xlsx")
