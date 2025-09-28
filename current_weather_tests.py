import pytest
import requests
import conf

def get_current_weather(city_name, city_lat, city_lon, api_key):
    """Get current weather"""
    params = {
        'appid': api_key
    }
    if city_name:
        params['q'] = city_name
    elif city_lat is not None and city_lon is not None:
        params['lat'] = city_lat
        params['lon'] = city_lon

    return requests.get(conf.URL, params)

def current_weather_response_fields(response_data, required_fields):
    """Check required fields in response"""
    for field in required_fields:
        assert field in response_data, f'{list(response_data.kyes())}, {field} is missing'




# --- Assertions ---

def positive_assert_city_name(city: str):
    """Check that a valid city name returns status 200 and correct city in response"""
    response = get_current_weather(city_name=city, city_lat=None, city_lon=None, api_key=conf.API_key)

    assert response.status_code == 200, f'Status code is {response.status_code}, expected 200'
    assert response.json(), f'Response is empty'

    data = response.json()
    current_weather_response_fields(data, ['name', 'coord', 'weather'])

    assert data['name'] == city, f'City name is {data["name"]}, expected {city}'
    assert 'lat' in data['coord'], f'Latitude is missing'
    assert 'lon' in data['coord'], f'Longitude is missing'

def negative_assert_city_name(city: str):
    """Check that an invalid city name returns 404 and correct error message"""
    response = get_current_weather(city_name=city, city_lat=None, city_lon=None, api_key=conf.API_key)

    assert response.status_code == 404, f'Status code is {response.status_code}, expected 404'
    assert response.json(), f'Response is empty'

    data = response.json()
    current_weather_response_fields(data, ['cod', 'message'])

    assert data['cod'] == '404', f'Response cod is {data["cod"]}, expected "404"'
    assert data['message'] == 'city not found', f'Response message is {data["message"]}, expected "city not found"'

def positive_assert_city_coordinates(lat: float, lon: float):
    """Check that valid coordinates return status 200 and coordinates within tolerance"""
    response = get_current_weather(city_name=None, city_lat=lat, city_lon=lon, api_key=conf.API_key)

    assert response.status_code == 200, f'Status code is {response.status_code}, expected 200'
    assert response.json(), f'Response is empty'

    data = response.json()
    current_weather_response_fields(data, ['name', 'coord', 'weather'])

    assert abs(data['coord']['lat'] - lat) < 0.1, f'City latitude is {data["coord"]["lat"]}, expected {lat}'
    assert abs(data['coord']['lon'] - lon) < 0.1, f'City longitude is {data["coord"]["lon"]}, expected {lon}'

def negative_assert_city_lat(lat: float, lon: float):
    """Check that an invalid latitude returns 400 and correct error message"""
    response = get_current_weather(city_name=None, city_lat=lat, city_lon=lon, api_key=conf.API_key)

    assert response.status_code == 400, f'Status code is {response.status_code}, expected 400'
    assert response.json(), f'Response is empty'

    data = response.json()
    current_weather_response_fields(data, ['cod', 'message'])

    assert data['cod'] == '400', f'Response cod is {data["cod"]}, expected "400"'
    assert data['message'] == 'wrong latitude', f'Response message is {data["message"]}, expected "wrong latitude"'

def negative_assert_city_lon(lat: float, lon: float):
    """Check that an invalid longitude returns 400 and correct error message"""
    response = get_current_weather(city_name=None, city_lat=lat, city_lon=lon, api_key=conf.API_key)

    assert response.status_code == 400, f'Status code is {response.status_code}, expected 400'
    assert response.json(), f'Response is empty'

    data = response.json()
    current_weather_response_fields(data, ['cod', 'message'])

    assert data['cod'] == '400', f'Response cod is {data["cod"]}, expected "400"'
    assert data['message'] == 'wrong longitude', f'Response message is {data["message"]}, expected "wrong longitude"'



# --- Tests ---

@pytest.mark.parametrize('city_name', conf.CITIES)
def test_current_weather_valid_city(city_name):
    """Positive test: current weather for valid cities"""
    positive_assert_city_name(city_name)

@pytest.mark.parametrize('city_name', conf.INVALID_CITIES)
def test_current_weather_invalid_city(city_name):
    """Negative test: invalid city name returns 404 and correct error message"""
    negative_assert_city_name(city_name)

def test_current_weather_empty_city_name():
    """Negative test: empty city name returns 400 and correct error message"""
    response = get_current_weather(city_name='', city_lat=None, city_lon=None, api_key=conf.API_key)

    assert response.status_code == 400, f'Status code is {response.status_code}, expected 400'
    assert response.json(), f'Response is empty'

    data = response.json()
    current_weather_response_fields(data, ['cod', 'message'])

    assert data['cod'] == '400', f'Response cod is {data["cod"]}, expected "400"'
    assert data['message'] == 'Nothing to geocode', f'Response message is {data["message"]}, expected "Nothing to geocode"'

@pytest.mark.parametrize('lat, lon', conf.COORDINATES)
def test_current_weather_valid_coordinates(lat, lon):
    """Positive test: current weather for valid coordinates"""
    positive_assert_city_coordinates(lat, lon)

def test_current_weather_invalid_latitude():
    """Negative test: invalid latitude returns 400"""
    negative_assert_city_lat(conf.invalid_city_lat, conf.city_lon)

def test_current_weather_invalid_longitude():
    """Negative test: invalid longitude returns 400"""
    negative_assert_city_lon(conf.city_lat, conf.invalid_city_lon)

def test_current_weather_invalid_api_key():
    """Negative test: invalid API key returns 401 and correct error message"""
    response = get_current_weather(city_name=conf.city_name, city_lat=None, city_lon=None, api_key=conf.invalid_API_key)

    assert response.status_code == 401, f'Status code is {response.status_code}, expected 401'
    assert response.json(), f'Response is empty'

    data = response.json()
    current_weather_response_fields(data, ['cod', 'message'])

    assert data['cod'] == '401', f'Response cod is {data["cod"]}, expected "401"'
    assert data['message'] == 'Invalid API key. Please see https://openweathermap.org/faq#error401 for more info.', f'Response message is {data["message"]}, expected "Invalid API key. Please see https://openweathermap.org/faq#error401 for more info."'

@pytest.mark.parametrize('path, key_type, required', conf.FIELDS)
def test_current_weather_response_fields(path, key_type, required):
    """Validate presence and type of response fields"""
    response = get_current_weather(city_name=conf.city_name, city_lat=None, city_lon=None, api_key=conf.API_key)
    data = response.json()

    try:
        for key in path:
            data = data[key]
    except (KeyError, IndexError):
        if required:
            pytest.fail(f'Missing required field: {".".join(map(str, path))}')
        else:
            pytest.skip(f'Optional field is missing: {".".join(map(str, path))}')
    else:
        assert isinstance(data, key_type), f'Field {".".join(map(str, path))} has wrong type: {type(data)}, expected {key_type}'