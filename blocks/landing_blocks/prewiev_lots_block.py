# class PreviewLots:
#     def __init__(self, page):
#         self.page = page
#
#     def container(self):
#         return self.page.locator("div[class*='lots__desktop']")
#
#     def title(self):
#         return self.container().locator("h2")
#
#     def container_buttons(self):
#         return self.container().locator(".slider-layout")
#
#     def left_button(self):
#         return self.container().locator("button[aria-label='left']")
#
#     def right_button(self):
#         return self.container().locator("button[aria-label='right']")
#
#     def cards(self):
#         return self.container().locator(".swiper-slide")
#
#     def card(self, index: int):
#         return self.cards().nth(index)
#
#     def card_images(self, index: int):
#         return self.card(index).locator("img")
#
#     def card_left_image(self, index: int):
#         return self.card(index).locator("img.car-card__img--left")
#
#     def card_right_image(self, index: int):
#         return self.card(index).locator("img.car-card__img--right")
#
#     def card_info(self, index: int):
#         return self.card(index).locator(".p-3")
#
#     def card_title_container(self, index: int):
#         return self.card(index).locator(".flex.items-center.justify-between").nth(0)
#
#     def card_title(self, index: int):
#         return self.card_title_container(index).locator("p")
#
#     def card_price(self, index: int):
#         return self.card_info(index).locator("h4")
#
#     def card_car_info(self, index: int):
#         return self.card_info(index).locator("ul").nth(0)
#
#     def car_info(self, index: int):
#         return self.card_car_info(index).locator("li")
#
#     def car_info_text(self, index: int):
#         return self.car_info(index).locator("p")
#
#     def card_footer_container(self, index: int):
#         # return self.card_info(index).locator("ul").nth(1)
#         return self.card_info(index).locator(".border-t.border-stroke-inverse-8.flex.mt-2.pt-2."
#                                              "items-center.justify-between.text-body2.text-neutral-tertiary")
#
#     def card_footer_origin_id(self, index: int):
#         return self.card_footer_container(index).locator("li").nth(0)
#
#     def card_footer_city(self, index: int):
#         return self.card_footer_container(index).locator("li").nth(1)
#
#     def card_bidders_info(self, index: int):
#         return self.card_footer_container(index).locator(".flex.items-center.gap-1")
#
#     def bidders_icon(self, index: int):
#         return self.card_footer_container(index).locator("svg")
#
#     def bidders_info(self, index: int):
#         return self.card_footer_container(index).locator("p")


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
        return self.car_info_items(index).locator("p")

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