import pandas as pd
from pathlib import Path

# Путь к проекту
BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "processed" / "bank_data.csv"
OUTPUT_DIR = BASE_DIR / "outputs"

# Загружаем таблицу
df = pd.read_csv(DATA_FILE)

print("Количество банков:", len(df))
print("\nДанные:")
print(df.head())

# Проверяем пропуски
print("\nПропущенные значения:")
print(df.isnull().sum())

# Рассчитываем показатели
df["retail_loans_share"] = (
    df["loans_individuals_net"] / df["total_assets"] * 100
)

df["corporate_loans_share"] = (
    df["loans_legal_entities_net"] / df["total_assets"] * 100
)

df["retail_funding_share"] = (
    df["funds_individuals"] / df["total_liabilities"] * 100
)

df["corporate_funding_share"] = (
    df["funds_legal_entities"] / df["total_liabilities"] * 100
)

# Сохраняем результаты
OUTPUT_DIR.mkdir(exist_ok=True)

df.to_csv(
    OUTPUT_DIR / "bank_metrics.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nРасчёты завершены!")
print("Результат сохранён в outputs/bank_metrics.csv")