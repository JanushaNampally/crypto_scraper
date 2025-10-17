from django.db import models

class CryptoData(models.Model):
    name = models.CharField(max_length=100)
    symbol = models.CharField(max_length=10)
    price_usd = models.FloatField()
    market_cap = models.BigIntegerField()
    last_updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.symbol})"
