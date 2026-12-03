from datetime import datetime, timedelta, timezone
import requests


def get_city_weather(city, api_key):
    response = requests.get(
        f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric&lang=uk"
    )
    data = response.json()

    temp = int(data["main"]["temp"])
    temp_max = int(data["main"]["temp_max"])
    temp_min = int(data["main"]["temp_min"])
    description = data["weather"][0]["description"]
    tz_seconds = data["timezone"]

    city_time = datetime.now(timezone(timedelta(seconds=tz_seconds))).strftime("%H:%M")

    return {
        "time": city_time,
        "weather": description,
        "temp": f"{temp}°",
        "minmax": f"Макс.:{temp_max}°, мін.:{temp_min}°",
    }