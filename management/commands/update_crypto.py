import requests
from django.core.management.base import BaseCommand
from scraper.models import CryptoData
from datetime import datetime

class Command(BaseCommand):
    help = "Fetch live crypto data and update database"

    def handle(self, *args, **kwargs):
        url = "https://api.coingecko.com/api/v3/coins/markets"
        params = {
            "vs_currency": "usd",
            "order": "market_cap_desc",
            "per_page": 10,
            "page": 1,
            "sparkline": "false"
        }

        self.stdout.write("Fetching live crypto data...")

        response = requests.get(url, params=params)
        data = response.json()

        CryptoData.objects.all().delete()  # clear old data

        for coin in data:
            CryptoData.objects.create(
                name=coin['name'],
                symbol=coin['symbol'].upper(),
                price_usd=coin['current_price'],
                market_cap=coin['market_cap'],
                last_updated=datetime.now()
            )

        self.stdout.write(self.style.SUCCESS("✅ Crypto data updated successfully!"))
