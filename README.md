<div align="center">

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

---

## About

**Skycast** is a lightweight desktop application that lets you check current weather conditions using geographic coordinates.

Built with Python and powered by the [Open-Meteo API](https://open-meteo.com/), Skycast focuses on simplicity, speed, and privacy — without unnecessary features or user tracking.

## Table of Contents

- [Features](#features)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [Weather API](#weather-api)
- [User Interface](#user-interface)
- [Privacy](#privacy)
- [Project Structure](#project-structure)
- [Contributing](#contributing)
- [License](#license)
- [Contact](#contact)

## Features

- 🌍 **Worldwide coverage** — Check the weather using latitude and longitude.
- 🌡️ **Current temperature** — View current temperature in degrees Celsius.
- 💧 **Humidity** — Monitor relative humidity levels.
- 💨 **Wind speed** — Check current wind conditions.
- 🌤️ **Weather icons** — Quickly identify weather conditions.
- 🌓 **Theme support** — Switch between light and dark modes.
- 🌐 **Multilingual interface** — Available in English and Russian.
- ✅ **Input validation** — Prevent invalid coordinate entries.
- 🛡️ **Error handling** — Handle weather API errors gracefully.
- 🔒 **Privacy-friendly** — No user tracking.
- 🔑 **No API key required** — Get started without creating an account for standard non-commercial use.

## Requirements

Before installing Skycast, make sure you have the following:

| Requirement | Version | Download |
|---|---|---|
| Python | 3.13 or later | [Download](https://www.python.org/downloads/) |
| Git | Latest recommended | [Download](https://git-scm.com/downloads) |
| pip | Compatible with your Python version | [Documentation](https://pip.pypa.io/en/stable/) |

An active internet connection is required to retrieve weather data.

All required Python packages are listed in [`requirements.txt`](requirements.txt).

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/omniuser209/skycast.git
cd skycast
```

### 2. Create and activate a virtual environment

Using a virtual environment is recommended to keep project dependencies isolated.

#### Windows — Command Prompt

```cmd
python -m venv venv
venv\Scripts\activate.bat
```

#### Windows — PowerShell

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

#### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Launch Skycast

```bash
python UI_thread.py
```

## Usage

1. Launch Skycast.
2. Enter the latitude and longitude of your desired location in the right-hand panel.
3. Click **Refresh**.
4. View the current weather conditions.

### Coordinate format

Enter coordinates in the following format:

```text
latitude, longitude
```

For example:

```text
55.7558, 37.6173
```

### Example coordinates

| City | Country | Coordinates |
|---|---|---|
| Moscow | Russia | `55.7558, 37.6173` |
| London | United Kingdom | `51.5074, -0.1278` |
| New York | United States | `40.7128, -74.0060` |
| Tokyo | Japan | `35.6762, 139.6503` |
| Paris | France | `48.8566, 2.3522` |
| Sydney | Australia | `-33.8688, 151.2093` |
| Berlin | Germany | `52.5200, 13.4050` |

> [!NOTE]
> Latitude must be between `-90` and `90`.
> Longitude must be between `-180` and `180`.
> Use a period (`.`) as the decimal separator.

### Example weather report

| Parameter | Value |
|---|---|
| 📍 Location | Moscow |
| 🌡️ Temperature | 20 °C |
| ☀️ Weather | Clear |
| 💧 Humidity | 60% |
| 💨 Wind speed | 5 m/s |

*The values above are provided for demonstration purposes only.*

## Weather API

Skycast uses the [Open-Meteo API](https://open-meteo.com/) to retrieve weather information.

Open-Meteo provides weather data without requiring an API key for standard non-commercial use.

### Request parameters

| Parameter | Description |
|---|---|
| `latitude` | Geographic latitude of the location |
| `longitude` | Geographic longitude of the location |

### Weather data

| Data | Description |
|---|---|
| Temperature | Current air temperature |
| Humidity | Relative humidity |
| Wind speed | Current wind speed |
| Weather conditions | Description of current weather conditions |

### Resources

- [Open-Meteo website](https://open-meteo.com/)
- [API documentation](https://open-meteo.com/en/docs)
- [Terms of use](https://open-meteo.com/en/terms)
- [Privacy policy](https://open-meteo.com/en/privacy)

## User Interface

Skycast provides a simple graphical user interface designed to make checking the weather quick and intuitive.

### Main components

| Component | Description |
|---|---|
| Coordinate input | Enter latitude and longitude |
| Refresh button | Retrieve the latest weather data |
| Location display | Display the city name |
| Temperature display | Show the current temperature |
| Weather description | Display current weather conditions |
| Weather icon | Visually represent weather conditions |
| Humidity indicator | Display relative humidity |
| Wind indicator | Display current wind speed |

### Themes

- ☀️ Light mode
- 🌙 Dark mode

### Supported languages

| Language | Native name |
|---|---|
| English | English |
| Russian | Русский |

## Privacy

Skycast is designed with user privacy in mind.

- No user tracking.
- No unnecessary personal information required.
- Weather requests use the coordinates you provide.

> [!IMPORTANT]
> To retrieve weather information, Skycast sends the coordinates you enter
> to the Open-Meteo API. These requests are subject to
> [Open-Meteo's privacy policy](https://open-meteo.com/en/privacy).

## Project Structure

```text
skycast/
├── skycast/
│   └── images/             # Application icons and images
│       └── logo_icon.ico   # Application logo
├── UI_thread.py            # GUI application entry point
├── requirements.txt        # Python dependencies
├── .gitignore              # Files and directories ignored by Git
├── LICENSE                 # GNU GPL v3.0 license
└── README.md               # Project documentation
```

## Contributing

Contributions are welcome! Whether you're fixing a bug, improving documentation, or adding a new feature, your help is appreciated.

### How to contribute

1. Fork the repository.

2. Clone your fork:

   ```bash
   git clone https://github.com/YOUR_USERNAME/skycast.git
   cd skycast
   ```

3. Create a new branch:

   ```bash
   git switch -c feature/your-feature-name
   ```

4. Make your changes and test them locally.

5. Commit your changes:

   ```bash
   git add .
   git commit -m "feat: add your feature"
   ```

6. Push your branch:

   ```bash
   git push -u origin feature/your-feature-name
   ```

7. Open a pull request.

### Development guidelines

- Follow [PEP 8](https://peps.python.org/pep-0008/) coding conventions.
- Use clear and descriptive variable and function names.
- Keep commits focused and meaningful.
- Test your changes before submitting a pull request.
- Update documentation when necessary.
- Avoid introducing unnecessary dependencies.
- Do not commit virtual environments, cache files, or sensitive information.

### Reporting issues

Found a bug or have a feature request?

[Open an issue](https://github.com/omniuser209/skycast/issues/new) and provide as much relevant information as possible.

For bug reports, please include:

- Operating system and version.
- Python version.
- Steps to reproduce the issue.
- Expected behavior.
- Actual behavior.
- Screenshots or error messages, if applicable.

## License

Copyright © 2025 [Omniuser209](https://github.com/omniuser209).

Skycast is free and open-source software licensed under the
**GNU General Public License v3.0 (GPL-3.0)**.

See the [LICENSE](LICENSE) file for more information.

## Contact

Have a question, suggestion, or feedback? Feel free to get in touch.

| Platform | Link |
|---|---|
| GitHub | [@omniuser209](https://github.com/omniuser209) |
| Telegram | [@psevdocoders](https://t.me/psevdocoders) |
| Email | [psevdocoders.dev@gmail.com](mailto:psevdocoders.dev@gmail.com) |
| Issues | [GitHub Issues](https://github.com/omniuser209/skycast/issues) |

---

<div align="center">

**Skycast — Weather made simple.**

Powered by [Open-Meteo](https://open-meteo.com/).

⭐ If you find Skycast useful, consider giving the repository a star!

[Back to top ↑](#skycast)

</div>