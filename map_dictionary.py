import pandas as pd
import xml.etree.ElementTree as ET
from pathlib import Path

# Читаем справочник ЦБ
xml_path = Path("data/raw/cbr/dictionary_response.xml")
root = ET.parse(xml_path).getroot()

rows = []
for item in root.findall(".//EIND"):
    rows.append({
        "IndCode": item.findtext("IndCode"),
        "name": item.findtext("name"),
        "IndType": item.findtext("IndType"),
        "IndChapter": item.findtext("IndChapter")
    })

dictionary = pd.DataFrame(rows)
dictionary.to_csv(
    "data/processed/form101_dictionary.csv",
    index=False,
    encoding="utf-8-sig"
)

# Читаем счета Сбербанка
accounts = pd.read_csv("data/processed/sberbank_101_accounts.csv")

def clean_code(value):
    value = str(value).strip()
    if value.endswith(".0"):
        value = value[:-2]
    return value

dictionary["code"] = dictionary["IndCode"].apply(clean_code)
accounts["code"] = accounts["numsc"].apply(clean_code)

# Добавляем названия счетов
result = accounts.merge(
    dictionary[["code", "name", "IndType", "IndChapter"]],
    on="code",
    how="left"
)

result.to_csv(
    "data/processed/sberbank_101_named.csv",
    index=False,
    encoding="utf-8-sig"
)

print("Строк в справочнике:", len(dictionary))
print("Счетов Сбербанка:", len(result))
print("Без названия:", result["name"].isna().sum())
print("\nПервые 20 счетов:")
print(result[["numsc", "name", "vitg_sum", "iitg_sum"]].head(20).to_string(index=False))
print("\nСчета, для которых не найдено название:")
print(result.loc[result["name"].isna(), "numsc"].to_list())
