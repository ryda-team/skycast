from skycast.app import _format_temperature, _request_error, _round_values


def test_round_values_keeps_non_numeric_values():
    data = {
        "temperature": 3.6,
        "weather_code": 1,
        "coordinates": [55.75, 37.61],
    }

    assert _round_values(data) == {
        "temperature": 4,
        "weather_code": 1,
        "coordinates": [55.75, 37.61],
    }


def test_format_temperature_marks_positive_values():
    assert _format_temperature(5) == "+5"
    assert _format_temperature(0) == "0"
    assert _format_temperature(-5) == "-5"


def test_request_error_only_returns_explicit_error_data():
    assert _request_error({"error": "request failed"}) == "request failed"
    assert _request_error({"temperature": 10}) is None
    assert _request_error(None) is None
