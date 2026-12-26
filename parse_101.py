import xml.etree.ElementTree as ET
import pandas as pd
from pathlib import Path

file = Path("data/raw/cbr/sberbank_101_response.xml")

root = ET.parse(file).getroot()

rows = []

for element in root.iter():
    if element.tag.endswith("F101"):
        row = {
            child.tag: child.text
            for child in element
        }
        rows.append(row)

df = pd.DataFrame(rows)

if df.empty:
    print("Записи формы 101 не найдены.")
else:
    output = Path("data/processed")
    output.mkdir(parents=True, exist_ok=True)

    df.to_csv(output / "sberbank_101_raw.csv",
              index=False, encoding="utf-8-sig")

    accounts = (
        df.groupby("numsc", dropna=False)
        .agg(
            records=("numsc", "size"),
            vitg_sum=("vitg", lambda x: pd.to_numeric(x).sum()),
            iitg_sum=("iitg", lambda x: pd.to_numeric(x).sum())
        )
        .reset_index()
    )

    accounts.to_csv(
        output / "sberbank_101_accounts.csv",
        index=False,
        encoding="utf-8-sig"
    )

    print("Количество записей:", len(df))
    print("Количество счетов:", df["numsc"].nunique())
    print("Файлы сохранены в data/processed/")
    print(accounts.head(15).to_string(index=False))
