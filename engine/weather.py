import requests
from apps.envdata import ENV
from datetime import datetime
from translate import Translator

translator = Translator(to_lang="uz")

# Today weather
# ----------------------------------------------------------------------------------------------------------------------
def today_weather(city: str):
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": ENV.api.API_KEY,
        "units": "metric",
        "lang": "ru"
    }
    data = requests.get(url, params=params).json()

    temp = data["main"]["temp"]
    feels_like = data["main"]["feels_like"]
    humidity = data["main"]["humidity"]
    description = data["weather"][0]["description"]
    wind = data["wind"]["speed"]

    uz_desc = translator.translate(description)

    result = (f"🌤 Hozirgi ob-havo:\n"
          f"🌡 Harorat: {temp}°C\n"
          f"🤔 His qilinishi: {feels_like}°C\n"
          f"💧 Namlik: {humidity}%\n"
          f"🌬 Shamol: {wind} m/s\n"
          f"☁️ Holat: {uz_desc}\n"
          )
    return result


# Weekly Weather
# ----------------------------------------------------------------------------------------------------------------------
def weekly_weather(city: str):
    url = "https://api.openweathermap.org/data/2.5/forecast"
    params = {
        "q": city,
        "appid": ENV.api.API_KEY,
        "units": "metric",
        "lang": "ru",
        "cnt": 56
    }
    data = requests.get(url, params=params).json()

    days_uz = {
        "Monday": "Dushanba",
        "Tuesday": "Seshanba",
        "Wednesday": "Chorshanba",
        "Thursday": "Payshanba",
        "Friday": "Juma",
        "Saturday": "Shanba",
        "Sunday": "Yakshanba"
    }

    daily = {}
    for item in data["list"]:
        date = datetime.fromtimestamp(item["dt"]).strftime("%Y-%m-%d")
        if date not in daily:
            daily[date] = {
                "temp_min": item["main"]["temp_min"],
                "temp_max": item["main"]["temp_max"],
                "description": item["weather"][0]["description"]
            }
        else:
            daily[date]["temp_min"] = min(daily[date]["temp_min"], item["main"]["temp_min"])
            daily[date]["temp_max"] = max(daily[date]["temp_max"], item["main"]["temp_max"])

    result = ""
    for date, info in daily.items():
        dt = datetime.strptime(date, "%Y-%m-%d")
        day_name = days_uz[dt.strftime("%A")]
        formatted_date = dt.strftime("%d-%B").replace(
            "January", "yanvar").replace("February", "fevral").replace(
            "March", "mart").replace("April", "aprel").replace(
            "May", "may").replace("June", "iyun").replace(
            "July", "iyul").replace("August", "avgust").replace(
            "September", "sentabr").replace("October", "oktabr").replace(
            "November", "noyabr").replace("December", "dekabr")

        uz_desc = translator.translate(info['description'])
        result += f"📆 {formatted_date} | {day_name} | 🌡 {info['temp_min']}°C — {info['temp_max']}°C | {uz_desc}\n"

    return result
