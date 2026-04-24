class AuthBlock:

    def __init__(self, page):
        self.page = page

    def container(self):
        return self.page.locator(".modal-content__slot")

    def title(self):
        return self.container().locator("h2")

    def description(self):
        return self.container().locator(".text-body2.mb-6")

    def phone_input(self):
        return self.container().get_by_label("Введите номер телефона")

    def next_button(self):
        return self.container().get_by_role("button", name="Далее")

    def close_button(self):
        return self.container().locator(".modal-content__close")

    def clear_input_button(self):
        return self.container().locator(".clear-input")

    def personal_data_link(self):
        return self.container().get_by_role("link", name="Сбор и обработку персональных данных")

    def privacy_policy_link(self):
        return self.container().get_by_role("link", name="Политику конфиденциальности")

    def terms_link(self):
        return self.container().get_by_role("link", name="Условиями пользовательского соглашения")

    def enter_phone(self, phone: str):
        self.phone_input().fill(phone)

    def click_next(self):
        self.next_button().click()

    def close(self):
        self.close_button().click()

    def clear_input(self):
        self.clear_input_button().click()

    def verify_container(self):
        return self.container().locator(".step-verify")

    def verify_title(self):
        return self.verify_container().locator("h2")

    def verify_description(self):
        return self.verify_container().locator("p")

    def code_inputs(self):
        return self.verify_container().locator("input")

    def code_input(self, index: int):
        return self.code_inputs().nth(index)

    def error_text(self):
        return self.verify_container().locator(".error.text-body3")

    def error_icon(self):
        return self.error_text().locator("svg")

    def timer(self):
        return self.verify_container().locator("span")

    def resend_button(self):
        return self.verify_container().get_by_role("button", name="Выслать повторно код")

    # === Actions ===
    def enter_code(self, code: str):
        for i, digit in enumerate(code):
            self.code_input(i).fill(digit)

    def enter_code_slow(self, code: str):
        # если вдруг автофокус/переход между полями
        for i, digit in enumerate(code):
            self.code_input(i).click()
            self.code_input(i).fill(digit)