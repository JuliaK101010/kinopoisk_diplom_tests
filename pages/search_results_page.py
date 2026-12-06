import allure
from selenium.webdriver.common.by import By
from typing import Optional
from pages.base_page import BasePage, Locator


class SearchResultsPage(BasePage):
    """Page Object страницы результатов поиска."""

    RESULT_LINKS: Locator = (
        By.CSS_SELECTOR,
        "main a[href*='/film/'], main a[href*='/series/'], "
        "main a[href*='/name/'], "
        "a[href*='/film/'], a[href*='/series/'], a[href*='/name/']",
    )
    PERSON_LINKS: Locator = (
        By.CSS_SELECTOR,
        "a[href*='/name/']",
    )
    LEGACY_FIRST_TITLE: Locator = (
        By.CSS_SELECTOR,
        ".search_results .element .name a",
    )
    EMPTY_RESULT_MESSAGE: Locator = (
        By.XPATH,
        "//*[contains(text(), 'По вашему запросу ничего не найдено') "
        "or contains(text(), 'ничего не найдено')]",
    )

    def _find_titled_link(self, locator: Locator):
        """Возвращает первую видимую ссылку результата с непустым текстом."""
        self.find_visible(locator)
        links = self.driver.find_elements(*locator)
        for link in links:
            text = " ".join(link.text.split())
            if not text or not link.is_displayed():
                continue
            in_header_or_promo = self.driver.execute_script(
                "return Boolean("
                "arguments[0].closest("
                "'header, [class*=\"promo\"], [class*=\"banner\"]'"
                "));",
                link,
            )
            if not in_header_or_promo:
                return link
        for link in links:
            text = " ".join(link.text.split())
            if text and link.is_displayed():
                return link
        return self.find_visible(self.LEGACY_FIRST_TITLE)

    @allure.step("Получить название первого найденного результата")
    def get_first_result_title(
        self,
        expected_substring: Optional[str] = None,
    ) -> str:
        """Возвращает заголовок первого результата поиска."""
        if expected_substring:
            needle = expected_substring.lower()

            def _matched_link(drv):
                elements = drv.find_elements(*self.RESULT_LINKS)
                for item in elements:
                    label = " ".join(item.text.split())
                    if not label or not item.is_displayed():
                        continue
                    skip = drv.execute_script(
                        "return Boolean(arguments[0].closest("
                        "'header, [class*=\"promo\"], [class*=\"banner\"]'"
                        "));",
                        item,
                    )
                    if not skip and needle in label.lower():
                        return label
                return False

            found = self.wait.until(_matched_link)
            return str(found)
        return " ".join(self._find_titled_link(self.RESULT_LINKS).text.split())

    @allure.step("Кликнуть по первому результату в списке")
    def open_first_result(self) -> None:
        self._find_titled_link(self.RESULT_LINKS).click()

    @allure.step("Кликнуть по первой персоне в результатах поиска")
    def open_first_person_result(self) -> None:
        self._find_titled_link(self.PERSON_LINKS).click()

    @allure.step("Получить сообщение об отсутствии результатов поиска")
    def get_empty_result_text(self) -> str:
        return self.get_text(self.EMPTY_RESULT_MESSAGE)
