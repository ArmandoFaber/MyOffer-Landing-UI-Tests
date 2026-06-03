import allure


def _wait_for_visual_stability(page):
    page.wait_for_timeout(300)
    page.evaluate(
        """() => Promise.race([
            Promise.all(
                document.getAnimations()
                    .filter(animation => animation.playState !== 'finished')
                    .map(animation => animation.finished.catch(() => null))
            ),
            new Promise(resolve => setTimeout(resolve, 700))
        ])"""
    )


def _has_visible_dialog(page):
    try:
        dialogs = page.locator("#auth-modal, .auction-modal, [role='dialog']")
        for i in range(dialogs.count()):
            if dialogs.nth(i).is_visible(timeout=100):
                return True
    except Exception:
        return False


def step(page, name: str, wait_for: str | None = None, screenshot: bool = True, target_page=None):
    class Step:
        def __enter__(self):
            self.ctx = allure.step(name)
            self.ctx.__enter__()

            self._page = target_page or page

            if wait_for:
                locator = page.locator(wait_for).first
                locator.scroll_into_view_if_needed()
                locator.wait_for(state="visible", timeout=10000)

            return self

        def __exit__(self, exc_type, exc_val, exc_tb):
            if screenshot:
                try:
                    _wait_for_visual_stability(self._page)
                    full_page = not _has_visible_dialog(self._page)
                    allure.attach(
                        self._page.screenshot(full_page=full_page, animations="disabled"),
                        name=f"Скриншот шага: {name}",
                        attachment_type=allure.attachment_type.PNG
                    )
                    allure.attach(
                        self._page.url,
                        name=f"URL страницы: {name}",
                        attachment_type=allure.attachment_type.TEXT
                    )
                except Exception as screenshot_error:
                    allure.attach(
                        str(screenshot_error),
                        name=f"{name} | screenshot error",
                        attachment_type=allure.attachment_type.TEXT
                    )

            self.ctx.__exit__(exc_type, exc_val, exc_tb)

    return Step()
