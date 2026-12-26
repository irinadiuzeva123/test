

import pandas as pd
import matplotlib.pyplot as plt
import os

from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# Предварительные данные за 2024 год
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

# Подготовка данных
X = df[["Активы", "Прибыль"]]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Подбор количества кластеров
inertias = []
silhouettes = []

for k in range(2, 6):
    model = KMeans(n_clusters=k, random_state=42, n_init=20)
    labels = model.fit_predict(X_scaled)

    inertias.append(model.inertia_)
    silhouettes.append(silhouette_score(X_scaled, labels))

# График метода локтя
plt.figure(figsize=(8, 5))
plt.plot(range(2, 6), inertias, marker="o")
plt.title("Метод локтя для выбора количества кластеров")
plt.xlabel("Количество кластеров")
plt.ylabel("Inertia")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("data/processed/elbow_method.png", dpi=300)
plt.close()

# График коэффициента силуэта
plt.figure(figsize=(8, 5))
plt.plot(range(2, 6), silhouettes, marker="o")
plt.title("Оценка качества кластеризации")
plt.xlabel("Количество кластеров")
plt.ylabel("Silhouette Score")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("data/processed/silhouette_score.png", dpi=300)
plt.close()

# Итоговая модель: 3 кластера
model = KMeans(n_clusters=3, random_state=42, n_init=20)
df["Кластер"] = model.fit_predict(X_scaled) + 1

# График кластеров
plt.figure(figsize=(10, 7))

for cluster in sorted(df["Кластер"].unique()):
    part = df[df["Кластер"] == cluster]
    plt.scatter(part["Активы"], part["Прибыль"], s=100,
                label=f"Кластер {cluster}")

    for _, row in part.iterrows():
        plt.annotate(row["Банк"], (row["Активы"], row["Прибыль"]),
                     xytext=(5, 5), textcoords="offset points",
                     fontsize=8)

plt.title("Кластеризация российских банков методом K-means")
plt.xlabel("Активы, млрд рублей")
plt.ylabel("Чистая прибыль, млрд рублей")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.savefig("data/processed/bank_clusters.png", dpi=300)
plt.close()

# Сохранение результатов
df.to_csv("data/processed/clustering_results.csv",
          index=False, encoding="utf-8-sig")

print("\nРЕЗУЛЬТАТЫ КЛАСТЕРИЗАЦИИ")
print(df[["Банк", "Кластер"]].to_string(index=False))

print("\nОЦЕНКА КАЧЕСТВА")
for k, score in zip(range(2, 6), silhouettes):
    print(f"Кластеров: {k}, Silhouette Score: {score:.3f}")

print("\nВсе графики и таблица сохранены в data/processed/")

