import requests
from bs4 import BeautifulSoup
from .models import Crypto

def scrape_crypto():
    url = "https://www.coingecko.com/en"
    headers = {
        "User-Agent": "Mozilla/5.0"
    }
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "lxml")
    
    table = soup.find("table", {"class": "table-scrollable"})
    if not table:
        return

    rows = table.tbody.find_all("tr")[:10]  # Top 10 cryptocurrencies
    for row in rows:
        name = row.find("a", {"class": "tw-hidden lg:tw-flex font-bold tw-items-center tw-justify-between"}).text.strip()
        symbol = row.find("span", {"class": "coin-item-symbol"}).text.strip()
        price = row.find("td", {"class": "td-price"}).text.strip().replace("$", "").replace(",", "")
        price = float(price)
        
        crypto, created = Crypto.objects.update_or_create(
            symbol=symbol,
            defaults={"name": name, "price_usd": price},
        )
