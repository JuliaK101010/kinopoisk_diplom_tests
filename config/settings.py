import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    """Конфигурация проекта для API- и UI-автотестов."""

    API_BASE_URL: str = os.getenv(
        "API_BASE_URL", "https://api.poiskkino.dev/v1.5"
    ).rstrip("/")
    API_KEY: str = os.getenv("KP_API_KEY", "")
    UI_BASE_URL: str = os.getenv(
        "UI_BASE_URL", "https://www.kinopoisk.ru"
    ).rstrip("/")
    REQUEST_TIMEOUT: int = 10
    UI_TIMEOUT: int = 10
