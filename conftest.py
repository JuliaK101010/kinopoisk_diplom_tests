from typing import Generator
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.remote.webdriver import WebDriver


@pytest.fixture(scope="function")
def driver() -> Generator[WebDriver, None, None]:
    """Создаёт и закрывает экземпляр браузера Chrome для каждого теста."""
    options = Options()
    options.add_argument("--start-maximized")
    options.add_argument("--disable-blink-features=AutomationControlled")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])

    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()
