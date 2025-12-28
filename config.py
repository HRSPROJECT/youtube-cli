"""Configuration settings for YouTube CLI tool."""

import os
from pathlib import Path

# Application directories
APP_DIR = Path.home() / '.yt-cli'
CREDENTIALS_FILE = APP_DIR / 'credentials.json'
TOKEN_FILE = APP_DIR / 'token.json'
GEOMETRY_FILE = APP_DIR / 'player_geometry.txt'

# YouTube API settings
SCOPES = [
    'https://www.googleapis.com/auth/youtube.force-ssl'
]

API_SERVICE_NAME = 'youtube'
API_VERSION = 'v3'

# Client secrets file (user needs to download this from Google Cloud Console)
CLIENT_SECRETS_FILE = 'client_secrets.json'

# Player settings
PLAYER_COMMAND = 'mpv'

# Search settings
MAX_SEARCH_RESULTS = 20
MAX_HISTORY_RESULTS = 50

# Video duration threshold for shorts (in seconds)
SHORTS_DURATION_THRESHOLD = 60

def ensure_app_dir():
    """Ensure application directory exists."""
    APP_DIR.mkdir(parents=True, exist_ok=True)
