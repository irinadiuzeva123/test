import urllib.request
from pathlib import Path

url = "https://www.cbr.ru/CreditInfoWebServ/CreditOrgInfo.asmx"

xml = """<?xml version="1.0" encoding="utf-8"?>
<soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/">
<soap:Body>
<Form101IndicatorsEnum xmlns="http://web.cbr.ru/" />
</soap:Body>
</soap:Envelope>"""

request = urllib.request.Request(
    url,
    data=xml.encode("utf-8"),
    headers={
        "Content-Type": "text/xml; charset=utf-8",
        "SOAPAction": "http://web.cbr.ru/Form101IndicatorsEnum"
    }
)

try:
    with urllib.request.urlopen(request, timeout=60) as response:
        result = response.read()

    Path("data/raw/cbr/dictionary_response.xml").write_bytes(result)

    print("Ответ получен.")
    print("Размер:", len(result), "байт")
    print(result.decode("utf-8")[:3000])

except Exception as error:
    print("Ошибка:", error)
