import requests
from telegram import Update
from telegram.ext import Application, CommandHandler, ContextTypes

import os
BOT_TOKEN = os.getenv("BOT_TOKEN")

GEO_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"
JOKE_URL = "https://official-joke-api.appspot.com/random_joke"

# Город по умолчанию: Орал (Уральск)
DEFAULT_CITY = {"name": "Орал", "lat": 51.2333, "lon": 51.3667}


def find_city(name):
    """Ищет город по названию на сайте Open-Meteo."""
    r = requests.get(
        GEO_URL,
        params={"name": name, "count": 1, "language": "ru"},
        timeout=5,
    )
    r.raise_for_status()
    results = r.json().get("results")
    if not results:
        return None
    c = results[0]
    return {"name": c["name"], "lat": c["latitude"], "lon": c["longitude"]}


def get_weather(city_name=None):
    try:
        if city_name:
            city = find_city(city_name)
            if city is None:
                return f"Город «{city_name}» не найден."
        else:
            city = DEFAULT_CITY

        r = requests.get(
            WEATHER_URL,
            params={
                "latitude": city["lat"],
                "longitude": city["lon"],
                "current": "temperature_2m,apparent_temperature,wind_speed_10m",
            },
            timeout=5,
        )
        r.raise_for_status()
        cur = r.json()["current"]
        return (
            f"🌤 {city['name']}: сейчас {cur['temperature_2m']}°C\n"
            f"Ощущается как {cur['apparent_temperature']}°C\n"
            f"Ветер: {cur['wind_speed_10m']} км/ч"
        )
    except (requests.RequestException, KeyError, ValueError):
        return "Не удалось получить погоду, попробуй позже."


def get_joke():
    try:
        r = requests.get(JOKE_URL, timeout=5)
        r.raise_for_status()
        data = r.json()
        return f"😄 {data['setup']}\n\n{data['punchline']}"
    except (requests.RequestException, KeyError, ValueError):
        return "Не удалось получить шутку, попробуй позже."


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! Команды:\n"
        "/weather — погода в Орале\n"
        "/city Астана — погода в другом городе\n"
        "/joke — случайная шутка"
    )


async def weather(update: Update, context: ContextTypes.DEFAULT_TYPE):
    answer = get_weather()  # всегда Орал
    await update.message.reply_text(answer)


async def city(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.args:
        await update.message.reply_text("Укажи город, например: /city Астана")
        return
    answer = get_weather(" ".join(context.args))
    await update.message.reply_text(answer)


async def joke(update: Update, context: ContextTypes.DEFAULT_TYPE):
    answer = get_joke()
    await update.message.reply_text(answer)


def main():
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("weather", weather))
    app.add_handler(CommandHandler("city", city))
    app.add_handler(CommandHandler("joke", joke))
    app.run_polling()


if __name__ == "__main__":
    main()
