"""Application settings and configuration"""

import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Telegram Configuration
TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN", "8606689063:AAGnIoqSTSkVO1DL8Gq4CWuDyPmB_ZkqECs")
TELEGRAM_API_URL = "https://api.telegram.org"

# NBA API Configuration
NBA_API_BASE_URL = "https://api.balldontlie.io/api"
NBA_API_KEY = os.getenv("NBA_API_KEY", "a75a5d41-77aa-4282-b377-8836c1b1707a")
BASKETBALL_API_VERSION = "v1"

# Bot Configuration
BOT_POLLING_INTERVAL = 1  # seconds
DEBUG = os.getenv("DEBUG", True)

# Logging
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
