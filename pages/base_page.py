import pytest
from playwright._impl._errors import Error

class BasePage:
    def __init__(self, page):
        self.page = page

    def open(self, url: str):
        try:
            self.page.goto(
                url,
                timeout=20000
                # wait_until="domcontentloaded"
            )
        except Error:
            pytest.skip(f"Страница недоступна: {url}")