import requests
from typing import Dict, Any, Optional


def get_weather(city: str, api_key: str) -> Optional[Dict[str, Any]]:
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        'q': city,
        'appid': api_key,
        'units': 'metric',
        'lang': 'ru'
    }

    try:
        response = requests.get(url, params=params, timeout=10)

        if response.status_code == 401:
            print("Неверный API ключ")
            return None

        if response.status_code == 404:
            print(f"'{city}' не найден")
            return None

        response.raise_for_status()
        data = response.json()

        return {
            'city': data['name'],
            'temperature': data['main']['temp'],
            'description': data['weather'][0]['description'],
            'humidity': data['main']['humidity'],
            'wind': data['wind']['speed']
        }

    except requests.exceptions.Timeout:
        print("сервер не ответил за 10 сек")
        return None
    except requests.exceptions.ConnectionError:
        print("проверьте интернет или доступность API")
        return None
    except (TimeoutError, OSError) as e:
        print(f"Сетевая ошибка: {e}")
        return None
    except requests.exceptions.RequestException as e:
        print(f"Ошибка запроса: {e}")
        return None




API_KEY = "046813a0416a793efb1a775ce7f7d7a8"

city = input("Введите город: ")
print(f"Погода в городе: {city}")


weather = get_weather(city, API_KEY)

if weather:
    print(f"Город:        {weather['city']}")
    print(f"Температура:  {weather['temperature']}C")
    print(f"Описание:     {weather['description']}")
    print(f"Влажность:    {weather['humidity']}%")
    print(f"Ветер:        {weather['wind']} м/с")
else:
    print("Не удалось получить данные о погоде")