from django.shortcuts import render, redirect
from .models import CryptoData
from django.core.management import call_command

def crypto_list(request):
    cryptos = CryptoData.objects.all().order_by('-market_cap')
    return render(request, 'scraper/crypto_list.html', {'cryptos': cryptos})

def update_crypto_data(request):
    call_command('update_crypto')  # runs the scraper
    return redirect('crypto_list')
