import re
from playwright.sync_api import expect
from tests.data.how_it_works_data import HowItWorksData
from tests.data.faq_data import FAQData
from utils.auth_helpers import (open_auth_modal, go_to_verify, assert_code_inputs, login_flow, fill_code, login_fail)
from utils.steps import step
from utils.join_form_helpers import join_flow
import allure
import json

@allure.title("Проверка главного блока на лендинге")
@allure.description("Проверяем заголовок, описание и картинку на лендинге")
def test_main_block(landing, page):
    main = landing.main_block

    with step(page, "Проверяем заголовок главного блока"):
        expect(main.title()).to_be_visible()
        expect(main.title()).to_contain_text(
            "Аукцион авто с пробегом для перепродажи",
            use_inner_text=True
        )

    with step(page, "Проверяем описание главного блока"):
        expect(main.description()).to_be_visible()
        expect(main.description()).to_contain_text(
            "Более 2000 авто ежемесячно: безопасные сделки и ставки в один клик.",
            use_inner_text=True
        )

    with step(page, "Проверяем изображение главного блока"):
        expect(main.image()).to_be_visible()
        image_src = main.image().get_attribute("src")
        assert image_src is not None

@allure.title("Проверка кнопки на главном блоке")
@allure.description("Проверяем, что кнопка кликабельна и ведёт на страницу авторизации")
def test_main_block_button(landing, page):
    main = landing.main_block
    auth = landing.auth

    with step(page, "Проверка текста кнопки"):
        expect(main.button()).to_be_visible()
        expect(main.button()).to_contain_text("Участвовать в аукционе")

    with step(page, "Проверка иконки кнопки"):
        expect(main.button_icon()).to_be_visible()

    with step(page, "При нажатии на кнопку открывается модальное окно с авторизацией"):
        expect(main.button()).to_be_enabled()
        open_auth_modal(landing, page, trigger=main.button())
        expect(auth.container()).to_be_visible()

@allure.title("Проверка контента в модальном окне авторизации")
@allure.description("Проверка заголовка, описания, состояния кнопки, ссылок")
def test_auth_modal_content(landing, page):
    auth = open_auth_modal(landing, page)

    title = auth.title()
    description = auth.description()

    with step(page, "Проверка заголовка"):
        expect(auth.title()).to_be_visible(timeout=10000)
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


@allure.title("Проверка инпута номера телефона, состояние кнопки в модальном окне авторизации")
def test_auth_modal_input(landing, page):
    auth = open_auth_modal(landing)

    with step(page, "Проверка отсутствия кнопки очищения номера при пустом инпуте"):
        expect(auth.clear_input_button()).not_to_be_visible()

    with step(page, "Проверка кнопки далее при отсутствии номера"):
        expect(auth.next_button()).to_be_disabled()

    with step(page, "Проверка наличия кнопки очищения номера при заполненном инпуте"):
        auth.enter_phone("7777777777")
        expect(auth.clear_input_button()).to_be_visible()

    with step(page, "Проверка нажатия кнопки очищения номера при заполненном инпуте"):
        auth.clear_input_button().click()
        expect(auth.phone_input()).to_have_value("+7 (")

    with step(page, "Проверка ввода номера больше чем 12 символов"):
        auth.enter_phone("7777777777777777779999")
        expect(auth.phone_input()).to_have_value("+7 (777) 777 77 77")

    with step(page, "Проверка кнопки далее при заполнении некорректного номера"):
        auth.enter_phone("7777")
        expect(auth.next_button()).to_be_disabled()

    with step(page, "Проверка кнопки далее при заполнении корректного номера"):
        auth.enter_phone("77082510068")
        expect(auth.phone_input()).to_have_value("+7 (708) 251 00 68")
        expect(auth.next_button()).to_be_enabled()

@allure.title("Проверка контента модального окна верификации")
def test_verify_modal_content(landing, page):
    auth = open_auth_modal(landing)

    go_to_verify(auth, "77082510068")

    with step(page, "Проверка заголовка"):
        expect(auth.verify_title()).to_contain_text("Код подтверждения")

    with step(page, "Проверка описания"):
        expect(auth.verify_description()).to_contain_text("Введите SMS-код")

    with step(page, "Проверка отображения инпута для кода"):
        assert_code_inputs(auth)

@allure.title("Проверка успешного ввода кода в модальном окне верификации")
def test_verify_success_code_input(landing, page, phone_number):
    auction_form = landing.auction_form

    login_flow(landing, phone_number)

    with step(page,
    "Проверка успешного перехода на следующий шаг после ввода кода: форма подачи заявки в аукцион"):
        expect(auction_form.container()).to_be_visible()

@allure.title("Проверка неуспешного ввода кода в модальном окне верификации")
def test_verify_fail_code_input(landing, phone_number, page):
    auth = landing.auth
    auction_form = landing.auction_form
    login_fail(landing, phone_number)

    with step(page, "Проверка отображения текста ошибки"):
        expect(auth.error_text()).to_contain_text("Код неправильный")

    with step(page, "Проверка отображения иконки ошибки"):
        expect(auth.error_icon()).to_be_visible()

    expect(auction_form.container()).not_to_be_visible()

@allure.title("Проверка повторной отправки кода в модальном окне верификации")
def test_verify_reset_code(landing, page):
    auth = open_auth_modal(landing)
    auction_form = landing.auction_form

    go_to_verify(auth, "77772073553")

    with step(page, "Проверка отображения кнопки повторной отправки кода"):
        expect(auth.resend_button()).to_be_visible(timeout=65000)

    auth.resend_button().click()

    with step(page, "Проверка отображения таймера"):
        expect(auth.timer()).to_be_visible()

    fill_code(auth, "0000")

    with step(page, "Проверка перехода на следующий шаг после повторного ввода кода"):
        expect(auction_form.container()).to_be_visible()
        expect(auth.verify_container()).not_to_be_visible()

@allure.title("Проверка контента на форме подачи заявки в аукцион без имени в токене")
def test_join_auction_form(landing, page, application_phone):
    form = landing.auction_form
    login_flow(landing, application_phone)



    with step(page,"Проверка отображения блока с формой подачи заявки"):
        expect(form.container()).to_be_visible()

    with step(page,"Проверка кнопки и её стартовое состояние"):
        expect(form.button()).to_be_visible()
        expect(form.button()).not_to_be_enabled()

    with step(page, "Проверка отображения заголовка"):
        expect(form.title()).to_be_visible()

    with step(page, "Проверка отображения инпута номер телефона"):
        expect(form.phone_input()).to_be_visible()


    with step(page, "Проверка невозможности редактирования инпута номер телефона"):
        form.phone_input().focus()
        expect(form.phone_input()).not_to_be_focused()

    with step(page, "Проверка инпута имя"):
        expect(form.name_input()).to_be_visible()
        expect(form.name_input()).to_be_enabled()
        form.name_input().fill("тест")
        expect(form.name_input()).to_have_value("тест")
        expect(form.button()).not_to_be_enabled()

    with step(page, "Проверка отображения поля с выбором города"):
        expect(form.city_input()).to_be_visible()
        expect(form.city_input()).to_be_enabled()

    with step(page, "Проверка отображения поля с выбором категории"):
        expect(form.category_input()).to_be_visible()
        expect(form.category_input()).to_be_enabled()

    with step(page, name="Проверка дропдауна с выбором города"):
        cities_dropdown = form.dropdown()
        form.city_input().click()

        expect(cities_dropdown).to_be_visible()

        for i in range(cities_dropdown.count()):
            expect(form.city_item(i)).to_be_visible()

        city = form.city_item(2)
        selected_city = city.text_content()

        city.click()
        expect(cities_dropdown).not_to_be_visible()
        expect(form.city_input()).to_have_value(selected_city)


    with step(page, "Проверка отображения кнопки Далее после выбора города"):
        expect(form.button()).not_to_be_enabled()

    with step(page, name="Проверка дропдауна с выбором категории"):
        categories_dropdown = form.dropdown()
        categories = ["Перекупщик", "Дилер", "Ищу машину для себя"]

        form.category_input().click()
        expect(categories_dropdown).to_be_visible()

        for i, category in enumerate(categories):
            item = form.category_item(i)
            expect(item).to_be_visible()
            expect(item).to_contain_text(category)

        form.category_item(1).click()
        category = form.category_item(1)
        selected_category = category.text_content()
        category.click()
        expect(categories_dropdown).not_to_be_visible()
        expect(form.category_input()).to_have_value(selected_category)


    with step(page, "Проверка отображения кнопки Далее после выбора категории"):
        expect(form.button()).to_be_enabled()


    with step(page, "Проверка отображения инпута промокод"):
        expect(form.promo_input()).to_be_visible()
        expect(form.promo_input()).to_be_enabled()
        expect(form.promo_text()).to_contain_text("Если у вас есть промокод от блогера или партнёра, введите его здесь")

    with step(page, "Проверка инпута промокод"):
        form.promo_input().focus()
        expect(form.promo_input()).to_be_focused()
        form.promo_input().fill("test")
        expect(form.promo_input()).to_have_value("test")

@allure.title("Проверка успешного флоу оферты")
def test_offer_accept_flow(landing, page, application_phone):
    offer = landing.auction_form_offer
    join_flow(landing, application_phone)

    with step(page, "Проверка отображения блока оферты"):
        expect(offer.container()).to_be_visible()

    with step(page, "Проверка отображения кнопки Согласен в стартовом состоянии"):
        expect(offer.accept_button()).to_be_disabled()

    offer.scroll_content_to_bottom()

    with step(page, "Проверка отображения кнопки Согласен после скролла оферты"):
        expect(offer.accept_button()).to_be_enabled()

    offer.accept_button().click()

    with step(page, "Проверка отображения успешного заголовка"):
            expect(offer.success_title()).to_be_visible()

    with step(page, "Проверка отображения успешного текста"):
        expect(offer.success_text()).to_be_visible()

    with step(page, "Проверка отображения успешной иконки"):
        expect(offer.success_icon()).to_be_visible()

    with step(page, "Проверка отображения кнопки Закрыть"):
        expect(offer.success_close_button()).to_be_visible()
        expect(offer.success_close_button()).to_be_enabled()

    offer.success_close_button().click()

    with step(page, "Проверка закрытия оферты"):
        expect(offer.container()).not_to_be_visible()

@allure.title("Проверка заголовка в блоке Преимущества")
def test_advantages_title(landing, page):
    title = landing.advantages.title()

    with step(page, "Проверка отображения заголовка"):
        expect(title).to_be_visible()
        expect(title).to_have_text("Преимущества")

@allure.title("Проверка наличие карточек и контента")
def test_advantages_cards(landing, page):
    advantages = landing.advantages

    with step(page, "Проверка количества карточек"):
        expect(advantages.cards()).to_have_count(4)

    expected_titles = [
        "Полный акт осмотра авто",
        "Удобно с телефона",
        "Быстрые торги до 2 часов",
        "Юридическая чистота"
    ]

    cards = advantages.cards()
    for i, title in enumerate(expected_titles):
        with step(page, f"Карточка {i + 1}: {title}", screenshot=False):
            card = cards.filter(has_text=title)
            expect(card).to_be_visible()
            expect(card.locator("img")).to_be_visible()
            expect(card.locator("h5")).to_contain_text(title)

            allure.attach(
                f"Title: {card.locator('h5').inner_text()}",
                name=f"Данные карточки {i + 1}",
                attachment_type=allure.attachment_type.TEXT
            )

    with step(page, "Проверка отображения элементов футера"):
        expect(advantages.footer_icon()).to_be_visible()
        expect(advantages.footer_text()).to_have_text(
            "Аукцион доступен только для участников, занимающихся перепродажей авто")

@allure.title("Проверка заголовка блока Как это работает")
def test_how_it_works_title(landing, page):
    how_it_works = landing.how_it_works

    with step(page, "Проверка отображения заголовка"):
        expect(how_it_works.title()).to_be_visible()
        expect(how_it_works.title()).to_have_text("Как работает аукцион?")


@allure.title("Проверка контента карточек блока 'Как это работает?'")
def test_how_it_works_cards_content(landing, page):
    slider = landing.how_it_works
    steps = HowItWorksData.STEPS

    for i, step_data in enumerate(steps):
        with step(page, f"Карточка {i + 1}: {step_data['title']}", screenshot=False):

            slide = slider.slide(i)

            title = slide.locator("h1")
            description = slide.locator("p")

            expect(title).to_have_text(step_data["title"])
            expect(description).to_have_text(step_data["description"])
            expect(slide.locator("img")).to_be_visible()

            if step_data["number"]:
                expect(slide.locator(".step-num span")).to_have_text(step_data["number"])
            else:
                expect(slide.locator(".step-num svg")).to_be_visible()

            allure.attach(
                f"Title: {title.inner_text()}\n"
                f"Description: {description.inner_text()}",
                name=f"Данные карточки {i + 1}",
                attachment_type=allure.attachment_type.TEXT
            )


@allure.title("Проверка навигации слайдера 'Как это работает?'")
def test_how_it_works_navigation(landing, page):
    slider = landing.how_it_works
    data = HowItWorksData.STEPS

    def assert_active(index):
        expect(slider.active_slide_title()).to_contain_text((data[index]["title"]))
        expect(slider.active_slide_description()).to_contain_text(data[index]["description"])

    with step(page, "Проверка стартового состояния"):
        assert_active(0)

    with step(page, "Проверка карточек после одного клика"):
        slider.next_button().click()
        assert_active(3)

    with step(page, "Проверка карточек после второго клика"):
        slider.next_button().click()
        assert_active(4)

    with step(page, "Проверка карточек после одного клика назад"):
        slider.prev_button().click()
        assert_active(3)

    with step(page, "Проверка карточек после второго клика назад"):
        slider.prev_button().click()
        assert_active(0)

@allure.title("Проверка кнопки в блоке Как это работает")
def test_how_it_works_button(landing, page):
    slider = landing.how_it_works
    auth_block = landing.auth
    button = slider.bottom_button()

    with step(page, "Проверка отображения кнопки Участвовать в аукционе"):
        expect(button).to_be_visible()
        expect(button).to_be_enabled()

    open_auth_modal(landing, page, trigger=button)

    with step(page, "Проверка отображения блока авторизации после нажатия на кнопку"):
        expect(auth_block.title()).to_be_visible()
        expect(auth_block.phone_input()).to_be_visible()
        expect(auth_block.next_button()).to_be_disabled()

@allure.title("Проверка заголовка в блоке превью лотов")
def test_preview_lots_title(landing, page):
    title = landing.preview_lots.title()

    with step(page, "Проверка отображения заголовка"):
        expect(title).to_be_visible()
        expect(title).to_have_text("Забирайте лучшие лоты первыми")


@allure.title("Проверка контента в блоке превью лотов")
def test_preview_lots_content(landing, page):
    container = landing.preview_lots

    with step(page, "Проверка отображения и состояния кнопок навигаций слайдеров"):
        expect(container.prev_button()).to_be_visible()
        expect(container.prev_button()).to_be_disabled()

        expect(container.next_button()).to_be_visible()
        expect(container.next_button()).to_be_enabled()

    with step(page, "Проверка наличия 5 карточек"):
        cards = container.cards()
        expect(cards).to_have_count(5)


    for i in range(cards.count()):
        with step(page, f"Карточка {i + 1}", screenshot=False):
            # проверки
            expect(container.card_title(i)).to_be_visible()
            expect(container.card_price(i)).to_be_visible()
            expect(container.card_images(i)).to_have_count(2)
            expect(container.card_left_image(i)).to_be_visible()
            expect(container.card_right_image(i)).to_be_visible()
            car_characteristics = container.car_info_texts(i)
            expect(car_characteristics).to_have_count(5)


            # собираем данные
            title = container.card_title(i).inner_text()
            price = container.card_price(i).inner_text()
            card_id = container.card_id(i).inner_text()
            city = container.card_city(i).inner_text()
            bidders = container.bidders_text(i).inner_text()

            for j in range(car_characteristics.count()):
                expect(car_characteristics.nth(j)).to_be_visible()

            expect(container.card_id(i)).to_be_visible()
            expect(container.card_city(i)).to_be_visible()
            expect(container.bidders_icon(i)).to_be_visible()
            expect(container.bidders_text(i)).to_contain_text("участник")

            car_characteristics = container.car_info_texts(i)
            info_list = [car_characteristics.nth(j).inner_text() for j in range(car_characteristics.count())]

            card_data = json.dumps({
                "Марка, модель, год": title,
                "Начальная стоимость": price,
                "Идентификатор лота": card_id,
                "Город": city,
                "Участники": bidders,
                "Информация об авто": info_list
            }, ensure_ascii=False, indent=2)

            allure.attach(
                card_data,
                name=f"Карточка {i + 1} (JSON)",
                attachment_type=allure.attachment_type.JSON
            )



@allure.title("Проверка навигации слайдера")
def test_preview_lots_navigation(landing, page):
    slider = landing.preview_lots
    cards = slider.cards()
    cards.first.scroll_into_view_if_needed()

    def assert_classes(active, next_, prev=None):
        expect(cards.nth(active)).to_have_class(re.compile("active"))
        expect(cards.nth(next_)).to_have_class(re.compile("next"))

        if prev is not None:
            expect(cards.nth(prev)).to_have_class(re.compile("prev"))
        else:
            for i in range(cards.count()):
                expect(cards.nth(i)).not_to_have_class(re.compile("prev"))

    # стартовое состояние
    with step(page, "Проверка стартового состояния"):
        assert_classes(active=0, next_=1)

    # после 1 клика
    with step(page, "Проверка после одного клика"):
        slider.next_button().click()
        assert_classes(active=1, next_=2, prev=0)

    # после 2 клика
    with step(page, "Проверка после второго клика"):
        slider.next_button().click()
        assert_classes(active=2, next_=3, prev=1)

    # назад
    with step(page, "Проверка клика назад"):
        slider.prev_button().click()
        assert_classes(active=1, next_=2, prev=0)

@allure.title("Проверка заголовка в блоке Проверяем каждый лот")
def test_docs_title(landing, page):
    title = landing.docs.title()

    with step(page, "Проверка отображения заголовка"):
        expect(title).to_be_visible()
        expect(title).to_contain_text("Проверяем каждый лот")

@allure.title("Проверка карточек отчетов")
def test_docs_cards(landing, page):
    docs = landing.docs

    with step(page, "Проверка количества карточек"):
        expect(docs.cards()).to_have_count(3)

    count = docs.cards().count()

    for i in range(count):
        with step(page, "Проверка наличия карточек в виде ссылок"):
            card = docs.card(i)

            expect(card).to_be_visible()
            expect(card.locator("a")).to_be_visible()
            expect(card.locator("a")).to_be_enabled()

    expected_card_title = [
        "Пример акта осмотра",
        "Отчёт по базам РК",
        "Отчёт по базам РФ"
    ]

    expected_card_description = [
        "Техническое состояние кузова и салона",
        "История владения, обременения и совладельцы",
        "Проверка на обременения, залоги и угоны"
    ]

    for i, (title, description) in enumerate(zip(expected_card_title, expected_card_description)):
        # title
        with step(page, "Проверка заголовка карточки"):
            card_title = docs.card_title(i)
            expect(card_title).to_be_visible()
            expect(card_title).to_have_text(title)

        # description
        with step(page, "Проверка описания карточки"):
            card_description = docs.card_description(i)
            expect(card_description).to_be_visible()
            expect(card_description).to_have_text(description)

        # image
        with step(page, "Проверка картинки карточки"):
            card_image = docs.card_image(i)
            expect(card_image).to_be_visible()




@allure.title("Проверка перехода на отчеты")
def test_docs_cards_click(landing, page):
    docs = landing.docs

    expected_urls = [
        "ACT.pdf",
        "REPORT_RK.pdf",
        "REPORT_RF.pdf"
    ]

    for i, expected_part in enumerate(expected_urls):

        with step(page, f"Клик по карточке {expected_part}"):

            card_link = docs.card_link(i)
            card_link.wait_for(state="visible")
            card_link.scroll_into_view_if_needed()

            href = card_link.get_attribute("href")

            with step(page, "Проверка URL"):
                assert href is not None, f"Ссылка на карточке {i} не найдена"
                assert expected_part in href, f"Ожидали '{expected_part}' в '{href}'"


@allure.title("Проверка заголовка в FAQ блоке")
def test_faq_title(landing, page):
    title = landing.faq.title()

    with step(page, "Проверка отображения заголовка"):
        expect(title).to_be_visible()
        expect(title).to_have_text("Популярные вопросы")


@allure.title("Проверка FAQ блока: вопросы и ответы")
def test_faq_block(landing, page):
    faq = landing.faq
    faq_items = FAQData.ITEMS

    with step(page, "Проверяем количество FAQ элементов"):
        expect(faq.items()).to_have_count(len(faq_items))

    for i, item in enumerate(faq_items):
        with step(page, f"Проверка текста вопроса #{i + 1}", screenshot=False):
            faq.item(i).scroll_into_view_if_needed()
            expect(faq.question(i)).to_have_text(item["question"])

        with step(page, f"Открываем вопрос #{i + 1} и проверяем ответ"):
            faq.item(i).scroll_into_view_if_needed()
            faq.item(i).click()
            answer = item["answer"]
            if isinstance(answer, list):
                for text in answer:
                    expect(faq.answer(i)).to_contain_text(text)
            else:
                expect(faq.answer(i)).to_have_text(answer)
