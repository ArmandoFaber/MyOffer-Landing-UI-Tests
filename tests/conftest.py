import json
import os
from pathlib import Path

import allure
import pytest
from playwright.sync_api import Page, expect
from pages.landing_page import LandingPage
from utils.application_helper import delete_application_by_phone


ALLURE_TEST_CONTEXT = {
    "test_main_block": ("Главный блок", "Контент"),
    "test_main_block_button": ("Главный блок", "Открытие авторизации"),
    "test_auth_modal_content": ("Авторизация", "Контент модального окна"),
    "test_auth_modal_input": ("Авторизация", "Ввод телефона"),
    "test_verify_modal_content": ("Верификация", "Контент модального окна"),
    "test_verify_success_code_input": ("Верификация", "Успешный код"),
    "test_verify_fail_code_input": ("Верификация", "Неверный код"),
    "test_verify_reset_code": ("Верификация", "Повторная отправка кода"),
    "test_join_auction_form": ("Заявка в аукцион", "Форма заявки"),
    "test_offer_accept_flow": ("Заявка в аукцион", "Оферта"),
    "test_advantages_title": ("Преимущества", "Заголовок"),
    "test_advantages_cards": ("Преимущества", "Карточки"),
    "test_how_it_works_title": ("Как это работает", "Заголовок"),
    "test_how_it_works_cards_content": ("Как это работает", "Карточки"),
    "test_how_it_works_navigation": ("Как это работает", "Навигация"),
    "test_how_it_works_button": ("Как это работает", "Открытие авторизации"),
    "test_preview_lots_title": ("Превью лотов", "Заголовок"),
    "test_preview_lots_content": ("Превью лотов", "Карточки лотов"),
    "test_preview_lots_navigation": ("Превью лотов", "Навигация"),
    "test_docs_title": ("Отчеты", "Заголовок"),
    "test_docs_cards": ("Отчеты", "Карточки"),
    "test_docs_cards_click": ("Отчеты", "Ссылки на PDF"),
    "test_faq_title": ("FAQ", "Заголовок"),
    "test_faq_block": ("FAQ", "Вопросы и ответы"),
}


def pytest_sessionstart(session):
    results_dir = Path("allure-results")
    results_dir.mkdir(exist_ok=True)

    environment = {
        "Project": "Landing 2",
        "Environment": "dev",
        "Base URL": os.getenv("BASE_URL", LandingPage.URL),
        "Browser": os.getenv("BROWSER", "chromium"),
        "Viewport": "1920x1080",
        "SLOW_MO": os.getenv("SLOW_MO", "0"),
    }
    environment_text = "\n".join(f"{key}={value}" for key, value in environment.items())
    (results_dir / "environment.properties").write_text(environment_text, encoding="utf-8")

    categories = [
        {
            "name": "Проблема с локатором или DOM",
            "matchedStatuses": ["failed", "broken"],
            "traceRegex": ".*(Locator|strict mode violation|element\\(s\\) not found).*",
        },
        {
            "name": "Timeout / ожидание UI",
            "matchedStatuses": ["failed", "broken"],
            "messageRegex": ".*Timeout.*",
        },
        {
            "name": "Сетевые или браузерные ошибки",
            "matchedStatuses": ["broken"],
            "traceRegex": ".*(TargetClosedError|BrowserType.launch|net::|ERR_).*",
        },
        {
            "name": "Проверка данных",
            "matchedStatuses": ["failed"],
            "traceRegex": ".*AssertionError.*",
        },
    ]
    (results_dir / "categories.json").write_text(
        json.dumps(categories, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


@pytest.fixture(autouse=True)
def allure_report_context(request, browser_name):
    test_name = getattr(request.node, "originalname", None) or request.node.name.split("[", 1)[0]
    feature, story = ALLURE_TEST_CONTEXT.get(test_name, ("Лендинг", "Общие проверки"))
    allure.dynamic.epic("Лендинг аукциона")
    allure.dynamic.parent_suite("Лендинг аукциона")
    allure.dynamic.suite(feature)
    allure.dynamic.sub_suite(story)
    allure.dynamic.feature(feature)
    allure.dynamic.story(story)
    allure.dynamic.parameter("browser", browser_name)
    allure.dynamic.parameter("base_url", LandingPage.URL)


@pytest.fixture(autouse=True)
def set_timeouts(page: Page):
    page.set_default_timeout(60000)
    page.set_default_navigation_timeout(60000)
    expect.set_options(timeout=30000)


@pytest.fixture
def landing(page):
    lp = LandingPage(page)
    lp.open()
    return lp

@pytest.fixture
def phone_number(landing):
    return "77772073553"


@pytest.fixture
def application_phone(phone_number):
    delete_application_by_phone(phone_number)
    yield phone_number
    delete_application_by_phone(phone_number)
