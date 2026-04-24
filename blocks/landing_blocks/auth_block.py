# class AuthBlock:
#
#     def __init__(self, page):
#         self.page = page
#
#     def auth_background(self):
#         return self.page.locator()
#
#     def title(self):
#         return self.page.get_by_role("heading", name="Авторизация")
#
#     def phone_input(self):
#         return self.page.get_by_label("Введите номер телефона")
#
#     def submit_button(self):
#         return self.page.get_by_role("button", name="Далее")