import re
from playwright.sync_api import Page, expect
from pages.landing_page import LandingPage
from tests.data import how_it_works_data
from tests.data.how_it_works_data import HowItWorksData
from tests.data.faq_data import FAQData
from utils.auth_helpers import open_auth_modal, go_to_verify, fill_code, assert_code_inputs, login
from utils.city_modal_helpers import select_city
from utils.steps import step
import allure

# @allure.title("Проверка главного блока на лендинге")
# @allure.description("Проверяем заголовок, описание и картинку на лендинге")
# def test_main_block(landing, page):
#     main = landing.main_block
#
#     with step(page, "Проверяем заголовок главного блока"):
#         expect(main.title()).to_be_visible()
#         expect(main.title()).to_contain_text(
#             "Аукцион авто с пробегом для перепродажи",
#             use_inner_text=True
#         )
#
#     with step(page, "Проверяем описание главного блока"):
#         expect(main.description()).to_be_visible()
#         expect(main.description()).to_contain_text(
#             "Более 2000 авто ежемесячно: безопасные сделки и ставки в один клик.",
#             use_inner_text=True
#         )
#
#     with step(page, "Проверяем изображение главного блока"):
#         expect(main.image()).to_be_visible()
#         image_src = main.image().get_attribute("src")
#         assert image_src is not None
#
# @allure.title("Проверка кнопки на главном блоке")
# @allure.description("Проверяем, что кнопка кликабельна и ведёт на страницу авторизации")
# def test_main_block_button(landing, page):
#     main = landing.main_block
#     auth = landing.auth
#
#     with step(page, "Проверка текста кнопки"):
#         expect(main.button()).to_be_visible()
#         expect(main.button()).to_contain_text("Участвовать в аукционе")
#
#     with step(page, "Проверка иконки кнопки"):
#         expect(main.button_icon()).to_be_visible()
#
#     with step(page, "При нажатии на кнопку открывается модальное окно с авторизацией"):
#         expect(main.button()).to_be_enabled()
#         main.button().click()
#         expect(auth.container()).to_be_visible()

@allure.title("Проверка контента в модальном окне авторизации")
@allure.description("Проверка заголовка, описания, состояния кнопки, ссылок")
def test_auth_modal_content(landing, page):
    auth = open_auth_modal(landing)

    title = auth.title()
    description = auth.description()

    with step(page, "Проверка заголовка"):
        expect(title).to_be_visible()
        expect(title).to_contain_text("Авторизация")

    with step(page, "Проверка описания"):
        expect(description).to_be_visible()
        expect(description).to_contain_text("Введите номер телефона")

    with step(page, "Проверка инпута номера телефона и состояния неактивной кнопки"):
        expect(auth.phone_input()).to_be_visible()
        expect(auth.next_button()).to_be_disabled()

    with step(page, "Проверка наличия ссылок о пользовательском соглашении"):
        expect(auth.personal_data_link()).to_be_visible()
        expect(auth.privacy_policy_link()).to_be_visible()
        expect(auth.terms_link()).to_be_visible()

# def test_auth_modal_input(landing):
#     auth = open_auth_modal(landing)
#
#     expect(auth.clear_input_button()).not_to_be_visible()
#
#     auth.enter_phone("7777777777")
#     expect(auth.clear_input_button()).to_be_visible()
#
#     auth.clear_input_button().click()
#     expect(auth.phone_input()).to_have_value("+7 (")
#
#     auth.enter_phone("7777777777777777779999")
#     expect(auth.phone_input()).to_have_value(re.compile(r".{0,18}"))
#
#     auth.enter_phone("77082510068")
#     expect(auth.next_button()).to_be_enabled()
#
# def test_auth_modal_button(landing):
#     auth = open_auth_modal(landing)
#
#     expect(auth.next_button()).to_be_disabled()
#
#     auth.enter_phone("123")
#     expect(auth.next_button()).to_be_disabled()
#
#     auth.clear_input_button().click()
#
#     auth.enter_phone("77082510068")
#     expect(auth.next_button()).to_be_enabled()
#
# def test_verify_modal_content(landing):
#     auth = open_auth_modal(landing)
#
#     go_to_verify(auth, "77082510068")
#
#     expect(auth.verify_title()).to_contain_text("Код подтверждения")
#     expect(auth.verify_description()).to_contain_text("Введите SMS-код")
#
#     assert_code_inputs(auth)
#
# def test_verify_success_code_input(landing):
#     auth = open_auth_modal(landing)
#     auction_form = landing.auction_form
#
#     go_to_verify(auth, "77082510068")
#
#     fill_code(auth, "0000")
#
#     expect(auction_form.container()).to_be_visible()
#     expect(auth.verify_container()).not_to_be_visible()
#
# def test_verify_fail_code_input(landing):
#     auth = open_auth_modal(landing)
#     auction_form = landing.auction_form
#
#     go_to_verify(auth, "77082510068")
#
#     fill_code(auth, "1234")
#
#     expect(auth.error_text()).to_contain_text("Код неправильный")
#     expect(auth.error_icon()).to_be_visible()
#
#     expect(auction_form.container()).not_to_be_visible()
#
# def test_verify_reset_code(landing):
#     auth = open_auth_modal(landing)
#     auction_form = landing.auction_form
#
#     go_to_verify(auth, "77082510068")
#
#     expect(auth.resend_button()).to_be_visible(timeout=65000)
#     auth.resend_button().click()
#
#     expect(auth.timer()).to_be_visible()
#
#     fill_code(auth, "0000")
#
#     expect(auction_form.container()).to_be_visible()
#     expect(auth.verify_container()).not_to_be_visible()
#
# def test_join_auction_form(landing):
#     form = landing.auction_form
#     city_modal = landing.auction_form_cities
#
#     login(landing)
#
#     expect(form.button()).to_be_visible()
#     expect(form.button()).not_to_be_enabled()
#
#     expect(form.container()).to_be_visible()
#     expect(form.title()).to_be_visible()
#     expect(form.title()).to_contain_text("Заявка на вступление в аукцион")
#
#     expect(form.phone_input()).to_be_visible()
#     expect(form.phone_input()).to_contain_text("Номер телефона")
#     form.phone_input().focus()
#     expect(form.phone_input()).not_to_be_focused()
#
#     expect(form.name_input()).to_be_visible()
#     expect(form.name_input()).to_be_enabled()
#
#     expect(form.city_input()).to_be_visible()
#     expect(form.city_input()).to_be_enabled()
#     select_city(form, city_modal, "Алматы", "Шымкент")
#     expect(form.button()).to_be_enabled()
#
#     expect(form.promo_input()).to_be_visible()
#     expect(form.promo_input()).to_be_enabled()
#     expect(form.promo_text()).to_contain_text("Если у вас есть промокод от блогера или партнёра, введите его здесь")
#     form.promo_input().focus()
#     expect(form.promo_input()).to_be_focused()
#     form.promo_input().fill("test")
#     expect(form.promo_input()).to_have_value("test")

# def test_offer_accept_flow(landing):
#     form = landing.auction_form
#     offer = landing.auction_form_offer
#     city_modal = landing.auction_form_cities
#
#     login(landing)
#     expect(form.container()).to_be_visible()
#     select_city(form, city_modal, "Алматы", "Шымкент")
#     form.button().click()
#
#     expect(offer.container()).to_be_visible()
#     expect(offer.accept_button()).to_be_disabled()
#
#     offer.content().evaluate("el => el.scrollTo(0, el.scrollHeight)")
#
#     expect(offer.accept_button()).to_be_enabled()
#
#     offer.accept_button().click()




#
#
#
#
#
#
#
#
# def test_advantages_title(landing):
#     title = landing.advantages.title()
#
#     expect(title).to_be_visible()
#     expect(title).to_have_text("Преимущества")
#
# def test_advantages_cards(landing):
#     advantages = landing.advantages
#
#     expect(advantages.cards()).to_have_count(4)
#
#     expected_titles = [
#         "Полный акт осмотра авто",
#         "Удобно с телефона",
#         "Быстрые торги до 2 часов",
#         "Юридическая чистота"
#     ]
#
#     cards = advantages.cards()
#     for i, title in enumerate(expected_titles):
#         card = cards.filter(has_text=title)
#         expect(card).to_be_visible()
#         expect(card.locator("img")).to_be_visible()
#         expect(card.locator("h5")).to_contain_text(title)
#
#     expect(advantages.footer_icon()).to_be_visible()
#     expect(advantages.footer_text()).to_have_text(
#         "Аукцион доступен только для участников, занимающихся перепродажей авто")
#
# def test_how_it_works_title(landing):
#     how_it_works = landing.how_it_works
#
#     expect(how_it_works.title()).to_be_visible()
#     expect(how_it_works.title()).to_have_text("Как работает аукцион?")
#

# @allure.title("Проверка контента карточек блока 'Как это работает?'")
# def test_how_it_works_cards_content(landing, page):
#     slider = landing.how_it_works
#     steps = HowItWorksData.STEPS
#
#     for i, step_data in enumerate(steps):
#         with step(page, f"Карточка {i + 1}: {step_data['title']}", screenshot=False):
#
#             slide = slider.slide(i)
#
#             title = slide.locator("h1")
#             description = slide.locator("p")
#
#             expect(title).to_have_text(step_data["title"])
#             expect(description).to_have_text(step_data["description"])
#             expect(slide.locator("img")).to_be_visible()
#
#             if step_data["number"]:
#                 expect(slide.locator(".step-num span")).to_have_text(step_data["number"])
#             else:
#                 expect(slide.locator(".step-num svg")).to_be_visible()
#
#             allure.attach(
#                 f"Title: {title.inner_text()}\n"
#                 f"Description: {description.inner_text()}",
#                 name=f"Данные карточки {i + 1}",
#                 attachment_type=allure.attachment_type.TEXT
#             )
# def test_how_it_works_cards_content(landing, page):
#     slider = landing.how_it_works
#
#     steps = HowItWorksData.STEPS
#
#     for i, step_data in enumerate(steps):
#             slide = slider.slide(i)
#
#             expect(slide.locator("h1")).to_have_text(step_data["title"])
#             expect(slide.locator("p")).to_have_text(step_data["description"])
#             expect(slide.locator("img")).to_be_visible()
#
#             if step_data["number"]:
#                 expect(slide.locator(".step-num span")).to_have_text(step_data["number"])
#             else:
#                 expect(slide.locator(".step-num svg")).to_be_visible()
#
#     expect(slider.prev_button()).to_be_visible()
#     expect(slider.prev_button()).to_be_disabled()
#
#     expect(slider.next_button()).to_be_visible()
#     expect(slider.next_button()).to_be_enabled()
#
# @allure.title("Проверка навигации слайдера 'Как это работает?'")
# def test_how_it_works_navigation(landing, page):
#     slider = landing.how_it_works
#     data = HowItWorksData.STEPS
#
#     def assert_active(index):
#         expect(slider.active_slide_title()).to_contain_text((data[index]["title"]))
#         expect(slider.active_slide_description()).to_contain_text(data[index]["description"])
#
#     # initial
#     with step(page, "Проверка стартового состояния"):
#         assert_active(0)
#
#     with step(page, "Проверка карточек после одного клика"):
#         slider.next_button().click()
#         assert_active(3)
#
#     with step(page, "Проверка карточек после второго клика"):
#         slider.next_button().click()
#         assert_active(4)
#
#     with step(page, "Проверка карточек после одного клика назад"):
#         slider.prev_button().click()
#         assert_active(3)
#
#     with step(page, "Проверка карточек после второго клика назад"):
#         slider.prev_button().click()
#         assert_active(0)
#
# def test_how_it_works_button(landing):
#     slider = landing.how_it_works
#     auth_block = landing.auth
#     button = slider.bottom_button()
#
#     expect(button).to_be_visible()
#     expect(button).to_be_enabled()
#     expect(button).to_have_text("Участвовать в аукционе")
#     slider.bottom_button().click()
#
#     expect(auth_block.title()).to_be_visible()
#     expect(auth_block.phone_input()).to_be_visible()
#     expect(auth_block.submit_button()).to_be_disabled()
#
# def test_preview_lots_title(landing):
#     title = landing.preview_lots.title()
#
#     expect(title).to_be_visible()
#     expect(title).to_have_text("Забирайте лучшие лоты первыми")
#
#
# def test_preview_lots_content(landing):
#     container = landing.preview_lots
#
#     # --- кнопки ---
#     expect(container.prev_button()).to_be_visible()
#     expect(container.prev_button()).to_be_disabled()
#
#     expect(container.next_button()).to_be_visible()
#     expect(container.next_button()).to_be_enabled()
#
#     # --- карточки ---
#     cards = container.cards()
#     expect(cards).to_have_count(5)
#
#     for i in range(cards.count()):
#         # --- изображения ---
#         expect(container.card_images(i)).to_have_count(2)
#         expect(container.card_left_image(i)).to_be_visible()
#         expect(container.card_right_image(i)).to_be_visible()
#
#         # --- основной контент ---
#         expect(container.card_title(i)).to_be_visible()
#         expect(container.card_price(i)).to_be_visible()
#         texts = container.car_info_texts(i)
#         expect(texts).to_have_count(5)
#
#         for j in range(texts.count()):
#             expect(texts.nth(j)).to_be_visible()
#
#         # --- футер ---
#         expect(container.card_id(i)).to_be_visible()
#         expect(container.card_city(i)).to_be_visible()
#         expect(container.bidders_icon(i)).to_be_visible()
#         expect(container.bidders_text(i)).to_contain_text("участник")
#
#
#
#
# @allure.title("Проверка навигации слайдера")
# def test_preview_lots_navigation(landing, page):
#     slider = landing.preview_lots
#     cards = slider.cards()
#     cards.first.scroll_into_view_if_needed()
#
#     def assert_classes(active, next_, prev=None):
#         expect(cards.nth(active)).to_have_class(re.compile("active"))
#         expect(cards.nth(next_)).to_have_class(re.compile("next"))
#
#         if prev is not None:
#             expect(cards.nth(prev)).to_have_class(re.compile("prev"))
#         else:
#             for i in range(cards.count()):
#                 expect(cards.nth(i)).not_to_have_class(re.compile("prev"))
#
#     # стартовое состояние
#     with step(page, "Проверка стартового состояния"):
#         assert_classes(active=0, next_=1)
#
#     # после 1 клика
#     with step(page, "Проверка после одного клика"):
#         slider.next_button().click()
#         assert_classes(active=1, next_=2, prev=0)
#
#     # после 2 клика
#     with step(page, "Проверка после второго клика"):
#         slider.next_button().click()
#         assert_classes(active=2, next_=3, prev=1)
#
#     # назад
#     with step(page, "Проверка клика назад"):
#         slider.prev_button().click()
#         assert_classes(active=1, next_=2, prev=0)
#
# def test_docs_title(landing):
#     title = landing.docs.title()
#     expect(title).to_be_visible()
#     expect(title).to_have_text("Проверяем каждый лот")
#
# def test_docs_cards(landing):
#     docs = landing.docs
#
#     expect(docs.cards()).to_have_count(3)
#
#     count = docs.cards().count()
#
#     for i in range(count):
#         card = docs.card(i)
#
#         expect(card).to_be_visible()
#         expect(card.locator("a")).to_be_visible()
#
#     expected_card_title = [
#         "Пример акта осмотра",
#         "Отчёт по базам РК",
#         "Отчёт по базам РФ"
#     ]
#
#     expected_card_description = [
#         "Техническое состояние кузова и салона",
#         "История владения, обременения и совладельцы",
#         "Проверка на обременения, залоги и угоны"
#     ]
#
#     for i, (title, description) in enumerate(zip(expected_card_title, expected_card_description)):
#         # title
#         card_title = docs.card_title(i)
#         expect(card_title).to_be_visible()
#         expect(card_title).to_have_text(title)
#
#         # description
#         card_description = docs.card_description(i)
#         expect(card_description).to_be_visible()
#         expect(card_description).to_have_text(description)
#
#         # image
#         card_image = docs.card_image(i)
#         expect(card_image).to_be_visible()
#
#
# def test_docs_cards_click(landing, page):
#     docs = landing.docs
#
#     expected_urls = [
#         "ACT.pdf",
#         "REPORT_RK.pdf",
#         "REPORT_RF.pdf"
#     ]
#
#     for i, expected in enumerate(expected_urls):
#         with page.expect_popup() as popup_info:
#             docs.card(i).click()
#
#         new_page = popup_info.value
#         new_page.wait_for_load_state()
#
#         assert expected in new_page.url
#
# def test_faq_title(landing):
#     title = landing.faq.title()
#     expect(title).to_be_visible()
#     expect(title).to_have_text("Популярные вопросы")
#
# def test_faq_block(landing):
#     faq = landing.faq
#     faq_items = FAQData.ITEMS
#
#     expect(faq.items()).to_have_count(len(faq_items))
#
#     for i, item in enumerate(faq_items):
#         expect(faq.question(i)).to_have_text(item["question"])
#         faq.item(i).click()
#         answer = item["answer"]
#         if isinstance(answer, list):
#             for text in answer:
#                 expect(faq.answer(i)).to_contain_text(text)
#         else:
#             expect(faq.answer(i)).to_have_text(answer)