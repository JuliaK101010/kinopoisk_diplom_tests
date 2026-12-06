# Kinopoisk UI & API Test Automation Project

Дипломный проект по автоматизации тестирования веб-интерфейса и API Кинопоиска с использованием **Python**, **pytest**, **Selenium WebDriver (Page Object Model)**, **requests** и **Allure Report**.

## Состав тестового покрытия

* **UI-тесты (`tests/ui/test_kinopoisk_ui.py`) — 5 тестов:**
  * поиск фильма по названию;
  * переход на карточку фильма из выпадающих подсказок поиска;
  * поиск персоны и открытие её карточки;
  * поиск по несуществующему запросу и проверка сообщения об отсутствии результатов;
  * переход в раздел билетов / афиши.
* **API-тесты (`tests/api/test_kinopoisk_api.py`) — 6 тестов:**
  * поиск фильма по названию;
  * получение данных фильма по ID;
  * поиск персоны по имени;
  * негативный сценарий с некорректным номером страницы (`400`);
  * проверка превышения лимита параметров запроса;
  * запрос без токена авторизации (`401`).

## Структура проекта

* `api/` — клиенты и методы работы с API;
* `config/` — настройки и конфигурация окружения;
* `pages/` — Page Object классы (`BasePage`, `MainPage`, `SearchResultsPage`, `DetailsPage`);
* `tests/api/` — API-тесты и фикстуры;
* `tests/ui/` — UI-тесты;
* `conftest.py` — общие фикстуры pytest (настройка WebDriver и др.);
* `pytest.ini` — конфигурация pytest и регистрация маркеров (`ui`, `api`);
* `requirements.txt` — зависимости проекта.

## Установка зависимостей

1. Клонируйте репозиторий и перейдите в папку проекта:

   git clone https://github.com/JuliaK101010/kinopoisk_diplom_tests.git
   cd kinopoisk_diplom_tests

2. Создайте и активируйте виртуальное окружение:

   python -m venv .venv
   .\.venv\Scripts\Activate.ps1

3. Установите зависимости из `requirements.txt`:

   pip install -r requirements.txt

## Переменные окружения

Для запуска API-тестов задайте токен доступа в переменной окружения `KINOPOISK_API_KEY`:

   $env:KINOPOISK_API_KEY="ВАШ_API_КЛЮЧ"

## Запуск тестов

* Запустить все тесты (UI + API): `pytest -v --tb=short`
* Запустить только UI-тесты: `pytest -m ui -v --tb=short`
* Запустить только API-тесты: `pytest -m api -v --tb=short`
* Проверить стиль кода по PEP 8: `flake8 .`

## Формирование Allure-отчёта

1. Очистить старые результаты и запустить тесты со сбором данных для отчёта:

   Remove-Item -Recurse -Force allure-results -ErrorAction SilentlyContinue
   pytest -v --alluredir=allure-results

2. Открыть отчёт в браузере:

   allure serve allure-results
