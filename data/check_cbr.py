
import urllib.request

url = "https://www.cbr.ru/CreditInfoWebServ/CreditOrgInfo.asmx"

xml = """<?xml version="1.0" encoding="utf-8"?>
<soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/">
  <soap:Body>
    <SearchByNameXML xmlns="http://web.cbr.ru/">
      <NamePart>Сбербанк</NamePart>
    </SearchByNameXML>
  </soap:Body>
</soap:Envelope>"""

request = urllib.request.Request(
    url,
    data=xml.encode("utf-8"),
    headers={
        "Content-Type": "text/xml; charset=utf-8",
        "SOAPAction": "http://web.cbr.ru/SearchByNameXML"
    }
)

try:
    with urllib.request.urlopen(request, timeout=30) as response:
        result = response.read().decode("utf-8")
        print(result)
except Exception as error:
    print("Ошибка:", error)

