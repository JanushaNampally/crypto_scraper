
from django.contrib import admin
from .models import CryptoData  # ✅ correct

admin.site.register(CryptoData)
