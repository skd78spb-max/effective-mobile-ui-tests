from playwright.sync_api import Page, expect
import allure

class BasePage:
    def __init__(self, page: Page):
        self.page = page
        self.base_url = "https://effective-mobile.ru"

    def navigate(self):
        with allure.step(f"Переход на страницу {self.base_url}"):
            self.page.goto(self.base_url)

    def get_current_url(self):
        return self.page.url

    def wait_for_url_change(self, original_url, timeout=5000):
        self.page.wait_for_function(f"window.location.href !== '{original_url}'", timeout=timeout)

    def take_screenshot(self, name):
        allure.attach(
            self.page.screenshot(),
            name=name,
            attachment_type=allure.attachment_type.PNG
        )