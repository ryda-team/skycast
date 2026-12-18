from datetime import date, timedelta
from pathlib import Path

import geocoder
import openmeteo_requests
import requests_cache
from retry_requests import retry

FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
DEFAULT_COORDINATES = (54.02, 54.02)
CACHE_EXPIRATION_SECONDS = 3600

CURRENT_VARIABLES = [
    "temperature_2m",
    "precipitation",
    "weather_code",
    "wind_speed_10m",
    "relative_humidity_2m",
    "cloud_cover",
    "rain",
    "apparent_temperature",
    "wind_gusts_10m",
    "is_day",
    "snowfall",
    "wind_direction_10m",
]
DAILY_VARIABLES = [
    "temperature_2m_max",
    "temperature_2m_min",
    "precipitation_sum",
    "weather_code",
    "wind_speed_10m_max",
]

REQUEST_EXCEPTIONS = (
    AttributeError,
    IndexError,
    KeyError,
    OSError,
    TypeError,
    ValueError,
)


def _resolve_coordinates(mode, coordinates):
    if mode == "me":
        return geocoder.ip("me").latlng
    return DEFAULT_COORDINATES if coordinates is None else coordinates


def _create_open_meteo_client():
    cache_session = requests_cache.CachedSession(
        str(Path.home() / ".cache" / "skycast" / "weather"),
        expire_after=CACHE_EXPIRATION_SECONDS,
    )
    retry_session = retry(cache_session, retries=5, backoff_factor=0.2)
    return openmeteo_requests.Client(session=retry_session)


def _forecast_params(latitude, longitude, start_date, end_date, *, current, daily):
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": start_date.isoformat(),
        "end_date": end_date.isoformat(),
        "timezone": "auto",
    }
    if current:
        params["current"] = current
    if daily:
        params["daily"] = daily
    return params


def _fetch_response(mode, coordinates, params):
    latitude, longitude = _resolve_coordinates(mode, coordinates)
    client = _create_open_meteo_client()
    return client.weather_api(FORECAST_URL, params=params(latitude, longitude))[0]


def _error_response(error):
    return {"error": f"Ошибка: {error!s}"}


def get_request_today(mode="me", coordinates=None):
    try:
        today = date.today()

        def params(latitude, longitude):
            return _forecast_params(
                latitude,
                longitude,
                today,
                today + timedelta(days=1),
                current=CURRENT_VARIABLES,
                daily=DAILY_VARIABLES,
            )

        response = _fetch_response(mode, coordinates, params)
        current = response.Current()
        values = [current.Variables(index).Value() for index in range(12)]

        return {
            "coordinates": [response.Latitude(), response.Longitude()],
            "elevation": response.Elevation(),
            "timezone": [response.Timezone(), response.TimezoneAbbreviation()],
            "timezone_dif": response.UtcOffsetSeconds(),
            "time": current.Time(),
            "temperature": values[0],
            "precipitation": values[1],
            "weather_code": values[2],
            "wind_speed": values[3],
            "relative_humidity": values[4],
            "cloud_cover": values[5],
            "rain": values[6],
            "feeling_temperature": values[7],
            "wind_gusts": values[8],
            "is_day": values[9],
            "snowfall": values[10],
            "wind_direction": values[11],
        }
    except REQUEST_EXCEPTIONS as error:
        return _error_response(error)


def _get_daily_request(mode, coordinates, *, start_date, end_date, day_index):
    try:

        def params(latitude, longitude):
            return _forecast_params(
                latitude,
                longitude,
                start_date,
                end_date,
                current=CURRENT_VARIABLES,
                daily=DAILY_VARIABLES,
            )

        response = _fetch_response(mode, coordinates, params)
        daily = response.Daily()
        values = [
            daily.Variables(index).ValuesAsNumpy()[day_index] for index in range(5)
        ]

        return {
            "date": (start_date + timedelta(days=day_index)).isoformat(),
            "temperature_max": values[0],
            "temperature_min": values[1],
            "precipitation_sum": values[2],
            "weather_code": values[3],
            "wind_speed_max": values[4],
        }
    except REQUEST_EXCEPTIONS as error:
        return _error_response(error)


def get_request_next(mode="me", coordinates=None):
    today = date.today()
    tomorrow = today + timedelta(days=1)
    return _get_daily_request(
        mode,
        coordinates,
        start_date=tomorrow,
        end_date=tomorrow,
        day_index=0,
    )


def get_request_next2(mode="me", coordinates=None):
    today = date.today()
    tomorrow = today + timedelta(days=1)
    return _get_daily_request(
        mode,
        coordinates,
        start_date=tomorrow,
        end_date=today + timedelta(days=3),
        day_index=1,
    )


def get_request_next3(mode="me", coordinates=None):
    today = date.today()
    tomorrow = today + timedelta(days=1)
    return _get_daily_request(
        mode,
        coordinates,
        start_date=tomorrow,
        end_date=today + timedelta(days=3),
        day_index=2,
    )


def get_request_biggest_cities(coordinates):
    try:
        today = date.today()

        def params(latitude, longitude):
            return _forecast_params(
                latitude,
                longitude,
                today,
                today + timedelta(days=1),
                current=["temperature_2m", "weather_code"],
                daily=[],
            )

        response = _fetch_response("coordinates", coordinates, params)
        current = response.Current()
        return {
            "temperature": current.Variables(0).Value(),
            "weather_code": current.Variables(1).Value(),
        }
    except REQUEST_EXCEPTIONS as error:
        return _error_response(error)
