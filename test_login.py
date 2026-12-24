from faker import Faker
from playwright.sync_api import sync_playwright

URL = 'http://metalmekid.duckdns.org:5000/'
fake = Faker()
USERNAME = fake.first_name().lower()
PASSWORD = fake.password()

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    is_loading_class = 'login-submit-button is-loading'
    err_message = 'Invalid login or password.'

    try:
        page = browser.new_page()
        page.goto(URL)
        login_button = page.get_by_role('link', name='Login')
        login_button.click()
        login = page.get_by_label('Login')
        login.fill(USERNAME)
        password = page.get_by_label('Password')
        password.fill(PASSWORD)
        confirm_button = page.get_by_test_id('login-submit')
        confirm_button.click()
        assert confirm_button.get_attribute('class') == is_loading_class, 'Индикатор загрузки не отображается'
        assert page.get_by_text(err_message, exact=True).inner_text() == err_message, 'Сообщение о ошибке не появляется'

    finally:
        browser.close()
