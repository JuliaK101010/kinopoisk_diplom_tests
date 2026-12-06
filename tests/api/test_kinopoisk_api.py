from typing import Any, Dict, List

import allure
import pytest

from api.kinopoisk_api import KinopoiskApiClient


def _extract_items(payload: Dict[str, Any]) -> List[Dict[str, Any]]:
    """Извлекает список элементов из ответа поиска."""
    docs = payload.get("docs")
    return docs if isinstance(docs, list) else []


@allure.feature("API Кинопоиска")
class TestKinopoiskApi:
    """Автотесты REST API Кинопоиска на основе API-тест-кейсов."""

    @allure.title("Поиск фильмов по названию («Harry Potter»)")
    @pytest.mark.api
    def test_search_movie_by_title(
        self,
        api_client: KinopoiskApiClient,
    ) -> None:
        response = api_client.search_movies(
            query="Harry Potter",
            page=1,
            limit=10,
        )
        assert response.status_code == 200, (
            f"Ожидался статус 200, получен {response.status_code}: "
            f"{response.text}"
        )
        body: Dict[str, Any] = response.json()
        items: List[Dict[str, Any]] = _extract_items(body)
        assert items, "Список найденных фильмов пуст"

        titles_blob = " ".join(
            str(item.get("name", ""))
            + " "
            + str(item.get("alternativeName", ""))
            for item in items
        ).lower()
        assert (
            "harry potter" in titles_blob
            or "гарри поттер" in titles_blob
        ), (
            f"В ответе не найдено название искомого фильма: {titles_blob}"
        )

    @allure.title("Поиск фильма по ID (id=5555)")
    @pytest.mark.api
    def test_get_movie_by_id(
        self,
        api_client: KinopoiskApiClient,
    ) -> None:
        movie_id: int = 5555
        response = api_client.get_movie_by_id(movie_id=movie_id)
        assert response.status_code == 200, (
            f"Ожидался статус 200, получен {response.status_code}: "
            f"{response.text}"
        )
        body: Dict[str, Any] = response.json()
        title = str(
            body.get("name") or body.get("alternativeName") or ""
        ).strip()
        assert title, f"В ответе отсутствует название фильма: {body}"

    @allure.title("Поиск актёров по имени («Brad Pitt»)")
    @pytest.mark.api
    def test_search_person_by_name(
        self,
        api_client: KinopoiskApiClient,
    ) -> None:
        response = api_client.search_persons(
            query="Brad Pitt",
            page=1,
            limit=10,
        )
        assert response.status_code == 200, (
            f"Ожидался статус 200, получен {response.status_code}: "
            f"{response.text}"
        )
        body: Dict[str, Any] = response.json()
        items: List[Dict[str, Any]] = _extract_items(body)
        assert items, "Список найденных персон пуст"

        persons_blob = " ".join(
            str(item.get("name", "")) + " " + str(item.get("enName", ""))
            for item in items
        ).lower()
        assert "brad pitt" in persons_blob or "брэд питт" in persons_blob, (
            f"В ответе отсутствует информация об актёре: {persons_blob}"
        )

    @allure.title("Поиск фильмов с отрицательным номером страницы (page=-1)")
    @pytest.mark.api
    def test_search_movie_negative_page(
        self,
        api_client: KinopoiskApiClient,
    ) -> None:
        response = api_client.search_movies(
            query="Harry Potter",
            page=-1,
            limit=10,
        )
        assert response.status_code == 400, (
            f"Ожидался статус 400, получен {response.status_code}: "
            f"{response.text}"
        )
        body: Dict[str, Any] = response.json()
        message_str = str(body.get("message", "")).lower()
        assert "page must not be less than 1" in message_str, (
            f"Неожиданное сообщение об ошибке: {body}"
        )

    @allure.title("Поиск актёров с превышающим лимитом (limit=1000)")
    @pytest.mark.api
    def test_search_person_limit_exceeded(
        self,
        api_client: KinopoiskApiClient,
    ) -> None:
        response = api_client.search_persons(
            query="Vera",
            page=1,
            limit=1000,
        )
        assert response.status_code == 400, (
            f"Ожидался статус 400, получен {response.status_code}: "
            f"{response.text}"
        )
        body: Dict[str, Any] = response.json()
        message_str = str(body.get("message", "")).lower()
        assert "limit must not be greater than 250" in message_str, (
            f"Неожиданное сообщение об ошибке: {body}"
        )

    @allure.title("Запрос фильма по ID без токена авторизации (401)")
    @pytest.mark.api
    def test_get_movie_by_id_without_token(
        self,
        api_client: KinopoiskApiClient,
    ) -> None:
        response = api_client.get_movie_by_id(movie_id=5555, use_auth=False)
        assert response.status_code == 401, (
            f"Ожидался статус 401, получен {response.status_code}: "
            f"{response.text}"
        )
        body: Dict[str, Any] = response.json()
        message_str = str(body.get("message", ""))
        assert "В запросе не указан токен!" in message_str, (
            f"Неожиданное сообщение об ошибке авторизации: {body}"
        )
