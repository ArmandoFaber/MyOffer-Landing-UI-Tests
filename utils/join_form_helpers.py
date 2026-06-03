from playwright.sync_api import expect

from utils.auth_helpers import login_flow


def join_flow(landing, phone_number):
    login_flow(landing, phone_number)
    form = landing.auction_form

    form.name_input().fill("Тест")

    form.city_input().click()
    form.city_item(2).click()
    form.category_input().click()
    form.category_item(1).click()
    form.promo_input().fill("тест")

    expect(form.button()).to_be_enabled()
    form.button().click()
