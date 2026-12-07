from typing import Tuple

import allure
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

Locator = Tuple[str, str]


class BasePage:
    """Базовый Page Object для страниц Кинопоиска."""

    COOKIE_ALLOW_BUTTON: Locator = (
        By.XPATH,
        "//button[contains(., 'Allow all') "
        "or contains(., 'Allow essential cookies') "
        "or contains(., 'Accept') or contains(., 'Принять')]",
    )

    POPUP_CLOSE_BUTTON: Locator = (By.CSS_SELECTOR, "[data-tid='CloseButton']")

    def __init__(self, driver: WebDriver, timeout: int = 10) -> None:
        self.driver: WebDriver = driver
        self.timeout: int = timeout
        self.wait: WebDriverWait = WebDriverWait(driver, timeout)

    @allure.step("Открыть страницу: {url}")
    def open(self, url: str) -> None:
        self.driver.get(url)
        self.dismiss_cookie_banner()
        self.dismiss_popup_banner()

    def find_visible(self, locator: Locator) -> WebElement:
        """Ожидает появления видимого элемента и возвращает его."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_clickable(self, locator: Locator) -> WebElement:
        """Ожидает готовности элемента к клику и возвращает его."""
        return self.wait.until(EC.element_to_be_clickable(locator))

    def click(self, locator: Locator) -> None:
        """Прокручивает к элементу при необходимости и кликает по нему."""
        element = self.find_clickable(locator)
        self.driver.execute_script(
            "arguments[0].scrollIntoView({block: 'center'});",
            element,
        )
        element.click()

    def type_text(
        self,
        locator: Locator,
        text: str,
        clear_first: bool = True,
    ) -> None:
        """Вводит текст в поле ввода."""
        element = self.find_visible(locator)
        if clear_first:
            element.clear()
        element.send_keys(text)

    def fill(
        self,
        locator: Locator,
        text: str,
        clear_first: bool = True,
    ) -> None:
        """Алиас для type_text: вводит текст в поле ввода."""
        self.type_text(locator, text, clear_first=clear_first)

    def get_text(self, locator: Locator) -> str:
        """Возвращает очищенный текст видимого элемента."""
        return self.find_visible(locator).text.strip()

    def get_current_url(self) -> str:
        """Возвращает текущий URL страницы."""
        return self.driver.current_url

    def dismiss_cookie_banner(self, timeout: int = 3) -> None:
        """Закрывает окно согласия на cookie, если оно отображается."""
        try:
            button = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(self.COOKIE_ALLOW_BUTTON)
            )
            button.click()
        except TimeoutException:
            pass

    def dismiss_popup_banner(self, timeout: int = 3) -> None:
        """Закрывает всплывающее промо-окно, если оно отображается."""
        try:
            button = WebDriverWait(self.driver, timeout).until(
                EC.element_to_be_clickable(self.POPUP_CLOSE_BUTTON)
            )
            button.click()
        except TimeoutException:
            pass

    def attach_screenshot(self, name: str = "screenshot") -> None:
        """Прикрепляет скриншот текущего экрана к отчёту Allure."""
        allure.attach(
            self.driver.get_screenshot_as_png(),
            name=name,
            attachment_type=allure.attachment_type.PNG,
        )
