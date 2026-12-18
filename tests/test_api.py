from datetime import date

import pytest

from skycast import api


class FrozenDate(date):
    @classmethod
    def today(cls):
        return cls(2026, 1, 10)


class FakeVariable:
    def __init__(self, value):
        self.value = value

    def Value(self):
        return self.value

    def ValuesAsNumpy(self):
        return self.value


class FakeCurrent:
    def __init__(self, values):
        self.values = values

    def Time(self):
        return "2026-01-10T12:00"

    def Variables(self, index):
        return FakeVariable(self.values[index])


class FakeDaily:
    def __init__(self, values):
        self.values = values

    def Variables(self, index):
        return FakeVariable(self.values[index])


class FakeResponse:
    def __init__(self, current_values=None, daily_values=None):
        self.current_values = current_values or [0] * 12
        self.daily_values = daily_values or [[] for _ in range(5)]

    def Latitude(self):
        return 55.75

    def Longitude(self):
        return 37.61

    def Elevation(self):
        return 156

    def Timezone(self):
        return "Europe/Moscow"

    def TimezoneAbbreviation(self):
        return "MSK"

    def UtcOffsetSeconds(self):
        return 10800

    def Current(self):
        return FakeCurrent(self.current_values)

    def Daily(self):
        return FakeDaily(self.daily_values)


class FakeClient:
    def __init__(self, response):
        self.response = response
        self.calls = []

    def weather_api(self, url, params):
        self.calls.append((url, params))
        return [self.response]


def test_today_request_uses_custom_coordinates_and_parses_values(monkeypatch):
    values = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
    client = FakeClient(FakeResponse(current_values=values))
    monkeypatch.setattr(api, "date", FrozenDate)
    monkeypatch.setattr(api, "_create_open_meteo_client", lambda: client)

    result = api.get_request_today("coordinates", [55.75, 37.61])

    assert result["temperature"] == 1
    assert result["feeling_temperature"] == 8
    assert result["coordinates"] == [55.75, 37.61]
    assert result["timezone"] == ["Europe/Moscow", "MSK"]
    url, params = client.calls[0]
    assert url == api.FORECAST_URL
    assert params["latitude"] == 55.75
    assert params["longitude"] == 37.61
    assert params["start_date"] == "2026-01-10"
    assert params["end_date"] == "2026-01-11"
    assert params["current"] == api.CURRENT_VARIABLES
    assert params["daily"] == api.DAILY_VARIABLES


@pytest.mark.parametrize(
    ("request_function", "day_index", "expected_date"),
    [
        (api.get_request_next, 0, "2026-01-11"),
        (api.get_request_next2, 1, "2026-01-12"),
        (api.get_request_next3, 2, "2026-01-13"),
    ],
)
def test_daily_requests_parse_the_requested_day(
    monkeypatch,
    request_function,
    day_index,
    expected_date,
):
    daily_values = [
        [10, 11, 12],
        [5, 6, 7],
        [1, 2, 3],
        [0, 1, 2],
        [20, 21, 22],
    ]
    client = FakeClient(FakeResponse(daily_values=daily_values))
    monkeypatch.setattr(api, "date", FrozenDate)
    monkeypatch.setattr(api, "_create_open_meteo_client", lambda: client)

    result = request_function("coordinates", [55.75, 37.61])

    assert result["date"] == expected_date
    assert result["temperature_max"] == daily_values[0][day_index]
    assert result["temperature_min"] == daily_values[1][day_index]
    assert result["precipitation_sum"] == daily_values[2][day_index]
    assert result["weather_code"] == daily_values[3][day_index]
    assert result["wind_speed_max"] == daily_values[4][day_index]


def test_ip_location_request_uses_detected_coordinates(monkeypatch):
    class Location:
        def __init__(self):
            self.latlng = [51.5, -0.12]

    client = FakeClient(FakeResponse())
    monkeypatch.setattr(api.geocoder, "ip", lambda _: Location())
    monkeypatch.setattr(api, "_create_open_meteo_client", lambda: client)

    api.get_request_biggest_cities([0, 0])
    api.get_request_today("me")

    assert client.calls[1][1]["latitude"] == 51.5
    assert client.calls[1][1]["longitude"] == -0.12


def test_request_failure_returns_an_explicit_error(monkeypatch):
    def fail():
        raise ValueError("invalid coordinates")

    monkeypatch.setattr(api, "_create_open_meteo_client", fail)

    result = api.get_request_today("coordinates", [91, 0])

    assert result == {"error": "Ошибка: invalid coordinates"}
