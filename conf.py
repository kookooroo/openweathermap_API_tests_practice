URL = 'https://api.openweathermap.org/data/2.5/weather'

city_name = 'Montpelier'
city_lat = 44.2601
city_lon = -72.5754

invalid_city_name = 'Popa'
invalid_city_lat = 1234.5678
invalid_city_lon = 8765.4321

API_key = 'PASTE_YOUR_API_KEY'
invalid_API_key = '000000000000000000000000000000'

FIELDS = [
    (["coord"], dict, True),
    (["coord", "lon"], float, True),
    (["coord", "lat"], float, True),
    (["weather"], list, True),
    (["weather", 0, "id"], int, True),
    (["weather", 0, "main"], str, True),
    (["weather", 0, "description"], str, True),
    (["weather", 0, "icon"], str, True),
    (["base"], str, False),
    (["main"], dict, True),
    (["main", "temp"], (int, float), True),
    (["main", "feels_like"], (int, float), True),
    (["main", "temp_min"], (int, float), True),
    (["main", "temp_max"], (int, float), True),
    (["main", "pressure"], int, True),
    (["main", "humidity"], int, True),
    (["main", "sea_level"], int, False),
    (["main", "grnd_level"], int, False),
    (["visibility"], int, False),
    (["wind"], dict, True),
    (["wind", "speed"], (int, float), True),
    (["wind", "deg"], int, True),
    (["wind", "gust"], (int, float), False),
    (["rain"], dict, False),
    (["rain", "1h"], (int, float), False),
    (["clouds"], dict, True),
    (["clouds", "all"], int, True),
    (["dt"], int, True),
    (["sys"], dict, True),
    (["sys", "type"], int, False),
    (["sys", "id"], int, False),
    (["sys", "country"], str, True),
    (["sys", "sunrise"], int, True),
    (["sys", "sunset"], int, True),
    (["timezone"], int, True),
    (["id"], int, True),
    (["name"], str, True),
    (["cod"], int, True)
]

CITIES = [
    'Moscow',
    'Tokyo',
    'Paris',
    'Montpelier',
    'Wellington'
]

INVALID_CITIES = [
    "!@#$%^&*()",
    "Paris!",
    "L0nd0n",
    "A"*1337,
    "東京123",
    " "
]

COORDINATES = [
    (55.7522, 37.6156),
    (35.6895, 139.6917),
    (48.8534, 2.3488),
    (44.2601, -72.5754),
    (-41.2866, 174.7756)
]