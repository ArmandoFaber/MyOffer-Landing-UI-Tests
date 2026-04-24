from playwright.sync_api import expect


def open_auth_modal(landing):
    main = landing.main_block
    auth = landing.auth

    main.button().click()
    expect(auth.container()).to_be_visible()

    return auth


def go_to_verify(auth, phone: str):
    auth.enter_phone(phone)
    auth.next_button().click()
    expect(auth.verify_container()).to_be_visible()


def fill_code(auth, code: str):
    auth.enter_code(code)

def assert_code_inputs(auth, count: int = 4):
    expect(auth.verify_container()).to_be_visible()
    expect(auth.code_inputs()).to_have_count(count)

    for i in range(count):
        expect(auth.code_input(i)).to_be_visible()

def login(landing, phone="77082510068", code="0000"):
    auth = open_auth_modal(landing)
    go_to_verify(auth, phone)
    fill_code(auth, code)
    return auth