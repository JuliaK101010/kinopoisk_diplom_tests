import os
from typing import Optional

import pytest

from api.kinopoisk_api import KinopoiskApiClient


def _resolve_api_key() -> Optional[str]:
    """Читает API-ключ из переменных окружения."""
    for env_name in ("KINOPOISK_API_KEY", "POISKKINO_API_KEY", "API_TOKEN"):
        value = os.getenv(env_name)
        if value and value.strip():
            return value.strip()
    return None


@pytest.fixture(scope="module")
def api_client() -> KinopoiskApiClient:
    """Возвращает настроенный клиент API Кинопоиска."""
    api_key: Optional[str] = _resolve_api_key()
    if not api_key:
        pytest.skip(
            "Не задан токен API (KINOPOISK_API_KEY / POISKKINO_API_KEY / "
            "API_TOKEN)."
        )
    return KinopoiskApiClient(api_key=api_key)
