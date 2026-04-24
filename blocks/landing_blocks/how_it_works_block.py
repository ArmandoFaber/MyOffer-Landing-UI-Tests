class HowItWorksBlock:

    def __init__(self, page):
        self.page = page

    def _el(self, locator):
        locator.first.scroll_into_view_if_needed()
        return locator

    def container(self):
        return self.page.locator("div[class*='steps__desktop']")

    def title(self):
        return self.container().locator("h2")

    def slides(self):
        return self.container().locator(".swiper-slide")

    def slide(self, index: int):
        return self.slides().nth(index)

    def active_slide(self):
        return self.container().locator(".swiper-slide-active")

    # def active_slide_title(self):
    #     return self.active_slide().locator("h1")

    def active_slide_title(self):
        return self._el(self.active_slide().locator("h1"))

    def active_slide_description(self):
        return self.active_slide().locator("p")

    def step_numbers(self):
        return self.slides().locator(".step-num")

    def step_titles(self, index: int):
        return self.slides().nth(index).locator("h1")

    def step_descriptions(self):
        return self.slides().locator("p")

    def images(self):
        return self.slides().locator("img")

    def next_button(self):
        return self.container().locator("button[aria-label='right']")

    def prev_button(self):
        return self.container().locator("button[aria-label='left']")

    def bottom_button(self):
        return self.container().get_by_role(
            "button",
            name="Участвовать в аукционе"
        )