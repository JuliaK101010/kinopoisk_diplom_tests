import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage, Locator


class DetailsPage(BasePage):
    """Page Object карточки фильма, персоны и раздела меню."""

    ALL_HEADINGS: Locator = (By.TAG_NAME, "h1")

    @allure.step("Получить основной заголовок страницы (h1)")
    def get_heading_text(self) -> str:
        self.dismiss_cookie_banner(timeout=2)
        self.find_visible(self.ALL_HEADINGS)
        headings = self.driver.find_elements(*self.ALL_HEADINGS)
        for heading in headings:
            text = " ".join(heading.text.split())
            if (
                heading.is_displayed()
                and text
                and "cookies" not in text.lower()
            ):
                return text
        return " ".join(headings[0].text.split())
