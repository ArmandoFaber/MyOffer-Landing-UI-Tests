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

    def dropdown(self):
        return self.page.locator(r"body > div.fixed.bg-neutral-base-container.rounded-2xl.shadow-xl.max-h-\[280px\]"
                                 r".dropdown-scroll.overflow-auto")

    def city_item(self, index):
        return self.dropdown().locator("> div").nth(index)

    def category_input(self):
        return self.container().get_by_label("Кем вы являетесь?")

    def category_item(self, index):
        return self.dropdown().locator("> div").nth(index)

    def promo_input(self):
        return self.container().get_by_label("Промокод")

    def promo_text_container(self):
        return self.container().locator(".info-label")

    def promo_text(self):
        return self.promo_text_container().locator("small")

    def button(self):
        return self.container().get_by_role("button", name="Далее")


class OfferModal:

    def __init__(self, page):
        self.page = page

    def container(self):
        return self.page.locator(".auction-modal")

    def title(self):
        return self.container().get_by_text("Оферта")

    def content(self):
        return self.container().locator(".overflow-y-auto")

    def scroll_content_to_bottom(self):
        self.container().evaluate("""modal => {
            const scrollable = modal.querySelector('.overflow-y-auto')
                || [...modal.querySelectorAll('*')].find(el => el.scrollHeight > el.clientHeight);

            if (!scrollable) {
                throw new Error('Scrollable offer content was not found');
            }

            scrollable.scrollTo(0, scrollable.scrollHeight);
            scrollable.dispatchEvent(new Event('scroll', { bubbles: true }));
        }""")

    def accept_button(self):
        return self.container().get_by_role("button", name="Согласен")

    def progress_bar(self):
        return self.container().locator(".progress-line")

    def success_title(self):
        return self.container().get_by_text("Ваша заявка принята!")

    def success_text(self):
        return self.container().get_by_text("Свяжемся с вами в течение 3 рабочих дней").nth(1)

    def success_icon(self):
        return self.container().locator("svg").nth(1)

    def success_close_button(self):
        return self.container().get_by_role("button", name="Закрыть")

    def close_icon_button(self):
        return self.container().get_by_role("button").filter(has=self.page.locator("svg"))
