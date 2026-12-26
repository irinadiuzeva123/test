import urllib.request
from pathlib import Path

url = "https://www.cbr.ru/CreditInfoWebServ/CreditOrgInfo.asmx"

xml = """<?xml version="1.0" encoding="utf-8"?>
<soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/">
<soap:Body>
<Data101FNewXML xmlns="http://web.cbr.ru/">
<CredorgNumber>1481</CredorgNumber>
<Dt>2025-01-01T00:00:00</Dt>
</Data101FNewXML>
</soap:Body>
</soap:Envelope>"""

request = urllib.request.Request(
    url,
    data=xml.encode("utf-8"),
    headers={
        "Content-Type": "text/xml; charset=utf-8",
        "SOAPAction": "http://web.cbr.ru/Data101FNewXML"
    }
)

try:
    with urllib.request.urlopen(request, timeout=60) as response:
        result = response.read()

    path = Path("data/raw/cbr/sberbank_101_response.xml")
    path.write_bytes(result)

    print("Ответ Банка России получен!")
    print("Размер:", len(result), "байт")
    print("Файл:", path)

except Exception as error:
    print("Ошибка:", error)
