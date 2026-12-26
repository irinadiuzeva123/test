import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

url = "https://www.cbr.ru/CreditInfoWebServ/CreditOrgInfo.asmx"

xml = """<?xml version="1.0" encoding="utf-8"?>
<soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/">
<soap:Body>
<Form101IndicatorsEnumXML xmlns="http://web.cbr.ru/" />
</soap:Body>
</soap:Envelope>"""

request = urllib.request.Request(
    url,
    data=xml.encode("utf-8"),
    headers={
        "Content-Type": "text/xml; charset=utf-8",
        "SOAPAction": "http://web.cbr.ru/Form101IndicatorsEnumXML"
    }
)

try:
    with urllib.request.urlopen(request, timeout=60) as response:
        result = response.read()

    root = ET.fromstring(result)

    element = next(
        (item for item in root.iter()
         if item.tag.endswith("Form101IndicatorsEnumXMLResult")),
        None
    )

    if element is None:
        print("Справочник не найден в ответе.")
        print(result.decode("utf-8")[:2000])
    else:
        data = element.text or ""
        path = Path("data/raw/cbr/form101_dictionary.xml")
        path.write_text(data, encoding="utf-8")

        print("Справочник получен!")
        print("Размер:", len(data), "символов")
        print(data[:1500])

except Exception as error:
    print("Ошибка:", error)
