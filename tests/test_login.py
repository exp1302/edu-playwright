from faker import Faker
from playwright.sync_api import Page

fake = Faker()
USERNAME = fake.first_name().lower()
PASSWORD = fake.password()

def test_login_page(page: Page):
    page.goto("http://metalmekid.duckdns.org:5000/")
    login_button = page.get_by_test_id('nav-login')
    login_button.click()
    login = page.get_by_test_id('login-username')
    login.fill(USERNAME)
    password = page.get_by_test_id('login-password')
    password.fill(PASSWORD)
    confirm_button = page.get_by_test_id('login-submit')
    confirm_button.click()
    spinner = page.get_by_test_id('login-submit-spinner')
    err_message = page.get_by_test_id('login-error-inline')
    assert spinner.is_visible(), 'Индикатор загрузки не отображается'
    spinner.wait_for(state='hidden')
    assert err_message.inner_text() == 'Invalid login or password.', 'Сообщение о ошибке не появилось'

