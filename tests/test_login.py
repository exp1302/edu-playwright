from faker import Faker
from playwright.sync_api import Page

fake = Faker()
USERNAME = fake.first_name().lower()
PASSWORD = fake.password()

def test_login_page(page: Page):
    is_loading_class = 'login-submit-button is-loading'
    err_message = 'Invalid login or password.'

    page.goto("http://metalmekid.duckdns.org:5000/")
    login_button = page.get_by_test_id('nav-login')
    login_button.click()
    login = page.get_by_test_id('login-username')
    login.fill(USERNAME)
    password = page.get_by_test_id('login-password')
    password.fill(PASSWORD)
    confirm_button = page.get_by_test_id('login-submit')
    confirm_button.click()
    assert confirm_button.get_attribute('class') == is_loading_class, 'Индикатор загрузки не отображается'
    assert page.get_by_text(err_message, exact=True).inner_text() == err_message, 'Сообщение о ошибке не появляется'
