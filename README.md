<img src="skycast/images/logo_icon.ico" alt="Skycast Logo" width="120" />

# Skycast

**A simple, lightweight, and privacy-friendly weather application.**

Check the weather anywhere in the world using geographic coordinates.

[![Python](https://img.shields.io/badge/Python-3.13%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-GPL%20v3-blue?style=for-the-badge)](LICENSE)
[![Weather API](https://img.shields.io/badge/API-Open--Meteo-orange?style=for-the-badge)](https://open-meteo.com/)
[![Telegram](https://img.shields.io/badge/Telegram-Channel-26A5E4?style=for-the-badge&logo=telegram&logoColor=white)](https://t.me/psevdocoders)

[Features](#features) •
[Installation](#installation) •
[Usage](#usage) •
[Contributing](#contributing) •
[Contact](#contact)

</div>


## Features

- Current temperature, apparent temperature, humidity, wind, precipitation,
  and weather condition
- Three-day forecast with daily maximum/minimum temperatures
- Automatic location detection through your IP address
- Preset locations for several Russian cities
- Custom latitude and longitude lookup
- English and Russian interfaces
- Light, dark, and custom themes
- Local request caching for one hour

## Requirements

- Python 3.15
- [`uv`](https://docs.astral.sh/uv/) for dependency management
- An internet connection for weather requests

The project dependencies are declared in [`pyproject.toml`](pyproject.toml)
and locked in [`uv.lock`](uv.lock).

## Installation

Clone the repository and install the locked dependencies:

```bash
git clone https://github.com/ryda-team/skycast.git
cd skycast
uv sync
```

If you do not have Python 3.15 installed, `uv` can install the required
Python version:

```bash
uv python install 3.15
uv sync
```

## Running

Run Skycast from the `src` directory so its relative settings, translations,
and image paths resolve correctly:

```bash
cd src
uv run python UI_thread.py
```

You can also activate the virtual environment created by `uv` and run the
same entry point directly.

## Usage

When Skycast starts, it requests weather for your detected location. Use the
location selector to choose a preset city or enter custom coordinates.

To use custom coordinates:

1. Select **Custom coordinates** in the location selector.
2. Enter latitude and longitude in the two fields.
3. Click **Refresh**.

Latitude must be between `-90` and `90`, and longitude must be between
`-180` and `180`. Use a period as the decimal separator.

The settings panel can switch the language and theme.

## Project layout

```text
skycast/
├── src/
│   ├── UI_thread.py       # PyQt5 application and entry point
│   ├── util.py            # Open-Meteo requests and caching
│   ├── weather_class.py   # Reusable UI widgets
│   ├── images/            # Application and weather artwork
│   ├── settings/          # Theme color settings
│   └── languages/         # English and Russian translations
├── pyproject.toml         # Project metadata and dependencies
├── uv.lock                # Locked dependency versions
└── README.md
```

The application reads settings, translations, and images from paths relative
to the `src` directory.

## Weather data

Skycast uses the [Open-Meteo Forecast API](https://open-meteo.com/en/docs).
No API key is needed for the standard non-commercial API.

The application sends the selected coordinates to Open-Meteo. Automatic
location detection uses the `geocoder` package to determine coordinates from
your IP address.

Open-Meteo's free API is intended for non-commercial use. Review its
[terms](https://open-meteo.com/en/terms) before using Skycast for any other
purpose.

## Development

The development dependencies include `pytest` and `ruff`. Install them with:

```bash
uv sync --dev
```

Run the available checks:

```bash
uv run ruff check src
uv run pytest
```

## License

Skycast is licensed under the
[GNU General Public License v3.0](LICENSE).
