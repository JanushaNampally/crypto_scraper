from django.urls import path
from . import views

app_name = "scraper"

urlpatterns = [
    path("", views.crypto_list, name="crypto_list"),  # homepage of scraper
]
