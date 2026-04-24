# import allure
# import time
#
#
# def step(page, name: str, wait_for: str | None = None, screenshot: bool = True):
#     class Step:
#         def __enter__(self):
#             self.ctx = allure.step(name)
#             self.ctx.__enter__()
#
#         def __exit__(self, exc_type, exc_val, exc_tb):
#             if wait_for:
#                 try:
#                     locator = page.locator(wait_for).first
#                     locator.scroll_into_view_if_needed()
#                     locator.wait_for(state="visible", timeout=10000)
#                 except:
#                     pass
#
#             page.wait_for_load_state("networkidle")
#
#             time.sleep(1)
#
#             if screenshot:
#                 allure.attach(
#                     page.screenshot(),
#                     name=f"{name} | {page.url}",
#                     attachment_type=allure.attachment_type.PNG
#                 )
#
#             self.ctx.__exit__(exc_type, exc_val, exc_tb)
#
#     return Step()


import allure


def step(page, name: str, wait_for: str | None = None, screenshot: bool = True):
    class Step:
        def __enter__(self):
            self.ctx = allure.step(name)
            self.ctx.__enter__()

            if wait_for:
                locator = page.locator(wait_for).first
                locator.wait_for(state="visible", timeout=10000)

            return self

        def __exit__(self, exc_type, exc_val, exc_tb):
            if screenshot:
                allure.attach(
                    page.screenshot(),
                    name=f"{name} | {page.url}",
                    attachment_type=allure.attachment_type.PNG
                )

            self.ctx.__exit__(exc_type, exc_val, exc_tb)

    return Step()