class MainBlock:

    def __init__(self, page):
        self.page = page

    def container(self):
        return self.page.locator("div[class*='visual__desktop']")

    def image(self):
        return self.container().locator("img")

    def content_block(self):
        return self.container().locator(".absolute.inset-0.flex.flex-col.justify-between.p-10")

    def info_block(self):
        return self.content_block().locator("> div").nth(0)

    def button_block(self):
        return self.content_block().locator("> div").nth(1)

    def title(self):
        return self.info_block().locator("h1")

    def description(self):
        return self.info_block().locator("p")

    def button(self):
        return self.container().get_by_role("button", name="Участвовать в аукционе")

    def button_text(self):
        return self.button().locator("p")

    def button_icon(self):
        return self.button().locator("svg")
