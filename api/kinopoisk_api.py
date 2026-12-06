from typing import Any, Dict, Optional

import requests


class KinopoiskApiClient:
    """Клиент для работы с REST API Кинопоиска (poiskkino.dev)."""

    BASE_URL: str = "https://api.poiskkino.dev/v1.5"

    def __init__(
        self,
        api_key: Optional[str] = None,
        timeout: int = 15,
    ) -> None:
        self.base_url: str = self.BASE_URL.rstrip("/")
        self.timeout: int = timeout
        self.session: requests.Session = requests.Session()
        self.session.headers.update({"Accept": "application/json"})
        if api_key:
            self.session.headers.update({"X-API-KEY": api_key})

    def _get(
        self,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
        use_auth: bool = True,
    ) -> requests.Response:
        """Выполняет GET-запрос к указанному эндпоинту."""
        url: str = f"{self.base_url}/{endpoint.lstrip('/')}"
        headers: Dict[str, str] = {"Accept": "application/json"}
        if use_auth and "X-API-KEY" in self.session.headers:
            headers["X-API-KEY"] = self.session.headers["X-API-KEY"]
        elif not use_auth:
            return requests.get(
                url,
                params=params,
                headers=headers,
                timeout=self.timeout,
            )
        return self.session.get(url, params=params, timeout=self.timeout)

    def search_movies(
        self,
        query: str,
        page: int = 1,
        limit: int = 10,
        use_auth: bool = True,
    ) -> requests.Response:
        """Поиск фильмов по названию (GET /v1.5/movie/search)."""
        params: Dict[str, Any] = {
            "page": page,
            "limit": limit,
            "query": query,
        }
        return self._get("movie/search", params=params, use_auth=use_auth)

    def get_movie_by_id(
        self,
        movie_id: int,
        use_auth: bool = True,
    ) -> requests.Response:
        """Получение фильма по ID (GET /v1.5/movie/{id})."""
        return self._get(f"movie/{movie_id}", use_auth=use_auth)

    def search_persons(
        self,
        query: str,
        page: int = 1,
        limit: int = 10,
        use_auth: bool = True,
    ) -> requests.Response:
        """Поиск актёров/персон по имени (GET /v1.5/person/search)."""
        params: Dict[str, Any] = {
            "page": page,
            "limit": limit,
            "query": query,
        }
        return self._get("person/search", params=params, use_auth=use_auth)
