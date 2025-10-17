import requests
from django.core.management.base import BaseCommand
from scraper.models import CryptoData

class Command(BaseCommand):
    help = "Fetch live cryptocurrency data from CoinGecko API"

    def handle(self, *args, **options):
        url = "https://api.coingecko.com/api/v3/coins/markets"
        params = {
            "vs_currency": "usd",
            "order": "market_cap_desc",
            "per_page": 10,
            "page": 1,
            "sparkline": "false"
        }

        self.stdout.write("Fetching live cryptocurrency data...")

        response = requests.get(url, params=params)
        data = response.json()

        for coin in data:
            CryptoData.objects.update_or_create(
                symbol=coin["symbol"].upper(),
                defaults={
                    "name": coin["name"],
                    "price_usd": coin["current_price"],
                    "market_cap": coin["market_cap"],
                },
            )

        self.stdout.write(self.style.SUCCESS("✅ Successfully updated crypto data!"))
