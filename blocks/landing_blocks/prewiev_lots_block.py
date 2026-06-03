class PreviewLots:
    def __init__(self, page):
        self.page = page

    # --- контейнер ---
    def container(self):
        return self.page.locator("div[class*='lots__desktop']")

    def title(self):
        return self.container().locator("h2")

    # --- кнопки ---
    def prev_button(self):
        return self.container().locator("button[aria-label='left']")

    def next_button(self):
        return self.container().locator("button[aria-label='right']")

    # --- карточки ---
    def cards(self):
        return self.container().locator(".swiper-slide")

    def card(self, index: int):
        return self.cards().nth(index)

    # --- изображения ---
    def card_images(self, index: int):
        return self.card(index).locator("img")

    def card_left_image(self, index: int):
        return self.card(index).locator("img.car-card__img--left")

    def card_right_image(self, index: int):
        return self.card(index).locator("img.car-card__img--right")

    # --- основной контент ---
    def card_body(self, index: int):
        return self.card(index).locator(".p-3")

    def card_title(self, index: int):
        return self.card_body(index).locator("p.font-medium")

    def card_price(self, index: int):
        return self.card_body(index).locator("h4")

    # --- характеристики ---
    def car_info_items(self, index: int):
        return self.card_body(index).locator("ul").first.locator("li")

    def car_info_texts(self, index: int):
        return self.car_info_items(index)

    # --- футер ---
    def card_footer(self, index: int):
        return self.card_body(index).locator("div.border-t")

    def card_id(self, index: int):
        return self.card_footer(index).locator("li").nth(0)

    def card_city(self, index: int):
        return self.card_footer(index).locator("li").nth(1)

    # --- участники ---
    def bidders_block(self, index: int):
        return self.card_footer(index).locator(".flex.items-center")

    def bidders_icon(self, index: int):
        return self.bidders_block(index).locator("svg")

    def bidders_text(self, index: int):
        return self.bidders_block(index).locator("p")
