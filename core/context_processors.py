import datetime
import requests

from django.db.models.aggregates import Count

from core.models import Category


def get_time(request):
    return {
        "today": datetime.datetime.today(),
    }

def get_categories(request):
    return {
        "categories": Category.objects.annotate(articles=Count('article')).order_by("-articles")
    }

def get_weather(request):
    response = requests.get("https://api.weatherapi.com/v1/current.json?q=fergana&key=3eead9e64e5248bcbf8112613241811")
    temp_c = response.json()["current"]["temp_c"]
    weather_icon = response.json()["current"]["condition"]["icon"]
    return {
        "temp_c": temp_c,
        "weather_icon": weather_icon,
    }