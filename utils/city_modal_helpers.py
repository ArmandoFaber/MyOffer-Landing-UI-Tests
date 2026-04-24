from playwright.sync_api import expect

def select_city(form, city_modal, city_name, wrong_city_name):
    form.city_input().click()
    expect(city_modal.cities_container()).to_be_visible()
    expect(city_modal.cities_title()).to_be_visible()
    expect(city_modal.city_items()).to_have_count(16)
    expect(city_modal.search_input()).to_be_visible()
    city_modal.search_input().fill(city_name)
    expect(city_modal.city_item(city_name)).to_be_visible()
    expect(city_modal.city_item(wrong_city_name)).not_to_be_visible()
    city_modal.select_city(city_name)
    expect(form.city_input()).to_have_value(city_name)