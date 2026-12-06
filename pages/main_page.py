import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from config.settings import Settings
from pages.base_page import BasePage, Locator


class MainPage(BasePage):
    """Page Object главной страницы Кинопоиска."""

    SEARCH_INPUT: Locator = (
        By.CSS_SELECTOR,
        "input[placeholder*='Фильмы, сериалы, персоны'], "
        "input[name='kp_query'], "
        "input[type='search']",
    )
    TICKETS_LINK: Locator = (By.LINK_TEXT, "Билеты в кино")

    @staticmethod
    def _suggest_item_by_title(title: str) -> Locator:
        xpath = (
            "//*[contains(@class, 'kinopoisk-header-suggest-item__title')]"
            f"//a[contains(., '{title}')] | "
            "//*[contains(@class, 'kinopoisk-header-suggest-item__title') "
            f"and contains(., '{title}')]//a | "
            "//a[starts-with(@id, 'suggest-item-') "
            f"and contains(., '{title}')]"
        )
        return (By.XPATH, xpath)

    @allure.step("Открыть главную страницу Кинопоиска")
    def open_main(self) -> None:
        self.open(Settings.UI_BASE_URL)

    @allure.step("Ввести запрос «{query}» в строку поиска")
    def enter_search_query(self, query: str) -> None:
        self.click(self.SEARCH_INPUT)
        self.fill(self.SEARCH_INPUT, query)

    @allure.step("Выполнить поиск по запросу «{query}»")
    def search_by_submit(self, query: str) -> None:
        self.enter_search_query(query)
        self.find_visible(self.SEARCH_INPUT).send_keys(Keys.ENTER)

    @allure.step("Выбрать «{title}» из выпадающих подсказок поиска")
    def select_from_suggest(self, title: str) -> None:
        self.enter_search_query(title)
        self.click(self._suggest_item_by_title(title))

    @allure.step("Перейти в раздел «Билеты в кино»")
    def click_tickets_menu(self) -> None:
        self.click(self.TICKETS_LINK)
