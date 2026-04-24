class AdvantagesBlock:

    def __init__(self, page):
        self.page = page

    def container(self):
        return self.page.locator("div[class*='advantages__desktop']")

    def title(self):
        return self.container().locator("h2")

    def cards(self):
        return self.container().locator(".grid > div")

    def card(self, index: int):
        return self.cards().nth(index)

    def card_image(self, index: int):
        return self.card(index).locator("img")

    def card_title(self, index: int):
        return self.card(index).locator("h5")

    def footer_block(self):
        return self.container().locator(
            "div.justify-center.flex.items-center.gap-2"
        )

    def footer_icon(self):
        return self.footer_block().locator("svg")

    def footer_text(self):
        return self.footer_block().locator("p")