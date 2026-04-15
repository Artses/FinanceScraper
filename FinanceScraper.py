import requests
from bs4 import BeautifulSoup
import re
import json

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1"
}

session = requests.Session()
session.headers.update(headers)
url = f'https://finance.yahoo.com/quote/PETR4.SA/'
response = session.get(url)

soup = BeautifulSoup(response.text, 'html.parser')
is_lookup = re.match(r'^https:\/\/finance\.yahoo\.com\/lookup\/\?s=[^\/]+$', response.url)
precos = None

if is_lookup is not None:
    print("Ativo não encontrado")
else:
    qsp_price = soup.find(attrs={"data-testid": "qsp-price"})
    qsp_price_change = soup.find(attrs={"data-testid": "qsp-price-change"})
    qsp_price_change_percent = soup.find(attrs={"data-testid": "qsp-price-change-percent"})
    qsp_overnight_price = soup.find(attrs={"data-testid": "qsp-overnight-price"})
    qsp_overnight_price_change = soup.find(attrs={"data-testid": "qsp-overnight-price-change"})
    qsp_overnight_price_change_percent = soup.find(attrs={"data-testid": "qsp-overnight-price-change-percent"})
    
    precos = {
        "status_req": response.status_code,
        "last_price": qsp_price.get_text(strip=True) if qsp_price else None,
        "price_change": qsp_price_change.get_text(strip=True) if qsp_price_change else None,
        "price_change_percent": qsp_price_change_percent.get_text(strip=True) if qsp_price_change_percent else None,
        "ovn_last_price": qsp_overnight_price.get_text(strip=True) if qsp_overnight_price else None,
        "ovn_price_change": qsp_overnight_price_change.get_text(strip=True) if qsp_overnight_price_change else None,
        "ovn_price_change_percent": qsp_overnight_price_change_percent.get_text(strip=True) if qsp_overnight_price_change_percent else None
    }

print(json.dumps(precos))


