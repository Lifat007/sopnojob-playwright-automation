"""Environment configuration. Override BASE_URL to run against staging."""

import os

BASE_URL = os.getenv("BASE_URL", "https://sopnojob.com").rstrip("/")
DEFAULT_TIMEOUT_MS = int(os.getenv("DEFAULT_TIMEOUT_MS", "15000"))
