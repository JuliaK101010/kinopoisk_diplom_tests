import allure
import pytest
from selenium.webdriver.remote.webdriver import WebDriver

from pages.details_page import DetailsPage
from pages.main_page import MainPage
from pages.search_results_page import SearchResultsPage


@allure.feature("UI Тестирование Кинопоиска")
class TestKinopoiskUI:
    """Набор из 5 независимых UI-автотестов для сайта kinopoisk.ru."""

    @allure.title("Поиск фильма по названию («Аватар»)")
    @pytest.mark.ui
    def test_search_movie_by_title(self, driver: WebDriver) -> None:
        main_page = MainPage(driver)
        results_page = SearchResultsPage(driver)

        main_page.open_main()
        main_page.search_by_submit("Аватар")

        first_title = results_page.get_first_result_title(
            expected_substring="Аватар",
        )

        assert "Аватар" in first_title, (
            f"Ожидался фильм «Аватар» первым в выдаче, "
            f"получено: «{first_title}»"
        )

    @allure.title("Переход на страницу фильма из подсказок («Девчата»)")
    @pytest.mark.ui
    def test_open_movie_from_search_suggest(
        self, driver: WebDriver
    ) -> None:
        main_page = MainPage(driver)
        details_page = DetailsPage(driver)

        main_page.open_main()
        main_page.select_from_suggest("Девчата")

        heading = details_page.get_heading_text()
        assert "Девчата" in heading, (
            f"Ожидался заголовок карточки «Девчата», "
            f"получено: «{heading}»"
        )

    @allure.title("Поиск персоны и переход в карточку («Леонардо Ди Каприо»)")
    @pytest.mark.ui
    def test_search_person_and_open_card(
        self, driver: WebDriver
    ) -> None:
        main_page = MainPage(driver)
        results_page = SearchResultsPage(driver)
        details_page = DetailsPage(driver)

        main_page.open_main()
        main_page.search_by_submit("Леонардо Ди Каприо")
        results_page.open_first_person_result()

        heading = details_page.get_heading_text()
        assert "Леонардо" in heading and "Каприо" in heading, (
            f"Ожидалась карточка «Леонардо Ди Каприо», "
            f"получено: «{heading}»"
        )

    @allure.title("Негативный поиск несуществующего запроса («Порри Гаттер»)")
    @pytest.mark.ui
    def test_search_nonexistent_query(self, driver: WebDriver) -> None:
        main_page = MainPage(driver)
        results_page = SearchResultsPage(driver)

        main_page.open_main()
        main_page.search_by_submit("Порри Гаттер")

        empty_message = results_page.get_empty_result_text()
        assert "ничего не найдено" in empty_message.lower(), (
            f"Ожидалось сообщение об отсутствии результатов, "
            f"получено: «{empty_message}»"
        )

    @allure.title("Переход в раздел «Билеты в кино» с главной страницы")
    @pytest.mark.ui
    def test_navigate_to_tickets_section(self, driver: WebDriver) -> None:
        main_page = MainPage(driver)
        details_page = DetailsPage(driver)

        main_page.open_main()
        main_page.click_tickets_menu()

        heading = details_page.get_heading_text()
        current_url = details_page.get_current_url()
        is_tickets_page = (
            "afisha" in current_url
            or "билет" in heading.lower()
            or "кино" in heading.lower()
        )
        assert is_tickets_page, (
            f"Ожидался переход в раздел «Билеты в кино», "
            f"URL: {current_url}, заголовок: «{heading}»"
        )
