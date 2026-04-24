class FAQBlock:
    def __init__(self, page):
        self.page = page

    def container(self):
        return self.page.locator("div[class*='faq__desktop']")

    def title(self):
        return self.container().locator("h2")

    def items(self):
        return self.container().locator('.border-solid.border-b.border-stroke-inverse-8')

    def item(self, index):
        return self.items().nth(index)

    def question(self, index):
        return self.item(index).locator("h5")

    def icon(self, index):
        return self.item(index).locator("svg")

    def answer(self, index):
        return self.item(index).locator("div").nth(1)