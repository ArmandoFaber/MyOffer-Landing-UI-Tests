class DocsBlock:
    def __init__(self, page):
        self.page = page

    def container(self):
        return self.page.locator("div[class*='docs__desktop']")

    def title(self):
        return self.container().locator("h2")

    def cards(self):
        return self.container().locator(".grid > div")

    def card_link(self, index: int):
        return self.card(index).locator("a")

    def card(self, index: int):
        return self.cards().nth(index)

    def card_content(self, index: int):
        return self.card(index).locator("p.text")

    def card_title(self, index: int):
        return self.card(index).locator("p.font-bold")

    def card_description(self, index: int):
        return self.card(index).locator("p.text-body2")

    def card_image(self, index: int):
        return self.card(index).locator("img")
