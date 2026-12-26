
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# Загружаем данные
df = pd.read_excel("data/processed/final_bank_analysis.xlsx")

# Подготовка показателей
X = df[["Активы", "Прибыль"]]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Сравнение моделей
results = []

for k in [2, 3]:
    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    labels = model.fit_predict(X_scaled)
    score = silhouette_score(X_scaled, labels)

    results.append({
        "Количество кластеров": k,
        "Коэффициент силуэта": round(score, 3)
    })

    print(f"{k} кластера: коэффициент силуэта = {score:.3f}")

# Сохраняем результаты
result_df = pd.DataFrame(results)

result_df.to_excel(
    "data/processed/cluster_comparison.xlsx",
    index=False
)

print("\nСравнение сохранено в cluster_comparison.xlsx")
