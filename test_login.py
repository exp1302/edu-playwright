from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    try:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto('http://metalmekid.duckdns.org:5000/')
        page.locator('xpath=/html/body/header/div/div[2]/a').click()
        page.get_by_test_id("login-username").fill("user")
        page.get_by_test_id("login-password").fill("password")
        page.get_by_test_id("login-submit").click()
        assert page.locator('span.button-spinner'), "абракадабра"
        assert page.get_by_text('Invalid login or password.', exact=True), "абракадабра"
    finally:
        browser.close()
