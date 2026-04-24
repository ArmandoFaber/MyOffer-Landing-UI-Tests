class JoinAuctionModal:

    def __init__(self, page):
        self.page = page

    def container(self):
        return self.page.locator(".auction-modal")

    def phone_input(self):
        return self.container().get_by_text("Номер телефона")

    def title(self):
        return self.container().get_by_text("Заявка на вступление в аукцион")

    def name_input(self):
        return self.container().get_by_label("Ваше имя")

    def city_input(self):
        return self.container().get_by_label("Город")

    def promo_input(self):
        return self.container().get_by_label("Промокод")

    def promo_text_container(self):
        return self.container().locator(".info-label")

    def promo_text(self):
        return self.promo_text_container().locator("small")

    def button(self):
        return self.container().get_by_role("button", name="Далее")

class CityModal:

    def __init__(self, page):
        self.page = page

    # контейнер
    def cities_container(self):
        return self.page.locator(".auction-modal")

    # заголовок
    def cities_title(self):
        return self.cities_container().get_by_text("Город")

    # поиск
    def search_input(self):
        return self.cities_container().get_by_label("Поиск")

    # все города
    def city_items(self):
        return self.cities_container().locator("span")

    # конкретный город
    def city_item(self, name: str):
        return self.cities_container().get_by_text(name)

    # выбор города
    def select_city(self, name: str):
        self.city_item(name).click()


class OfferModal:

    def __init__(self, page):
        self.page = page

    def container(self):
        return self.page.locator(".auction-modal")

    def title(self):
        return self.container().get_by_text("Оферта")

    def content(self):
        return self.container().locator(".overflow-y-auto")

    def accept_button(self):
        return self.container().get_by_role("button", name="Согласен")

    def progress_bar(self):
        return self.container().locator(".progress-line")