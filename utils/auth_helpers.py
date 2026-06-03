from playwright.sync_api import expect


SUCCESS_CODE = "0000"
FAIL_CODE = "9999"


def open_auth_modal(landing, page=None, trigger=None):
    main = landing.main_block
    auth = landing.auth
    page = page or landing.page

    page.wait_for_load_state("domcontentloaded")

    button = trigger or main.button()
    expect(button).to_be_visible()
    expect(button).to_be_enabled()
    button.scroll_into_view_if_needed()

    for attempt in range(2):
        button.click()

        try:
            expect(auth.container()).to_be_visible(timeout=10000)
            return auth
        except AssertionError:
            if attempt == 1:
                raise
            page.wait_for_timeout(500)

    return auth


def go_to_verify(auth, phone):
    auth.enter_phone(phone)
    auth.next_button().click()

    expect(auth.verify_container()).to_be_visible()


def fill_code(auth, code):
    auth.enter_code(code)


def assert_code_inputs(auth, count: int = 4):
    expect(auth.verify_container()).to_be_visible()
    expect(auth.code_inputs()).to_have_count(count)

    for i in range(count):
        expect(auth.code_input(i)).to_be_visible()


def login_flow(landing, phone_number):
    auth = open_auth_modal(landing)
    go_to_verify(auth, phone_number)
    fill_code(auth, SUCCESS_CODE)

    return landing


def login_fail(landing, phone_number):
    auth = open_auth_modal(landing)
    go_to_verify(auth, phone_number)
    fill_code(auth, FAIL_CODE)

    return landing
