from .base_page import BasePage
from playwright.sync_api import expect
import allure

class MainPage(BasePage):

    @allure.step("Check navigation menu visible")
    def check_navigation_menu_visible(self):
        menu_selectors = [
            "nav",
            ".t450__menu", 
            ".t-menu",
            "[data-menu='yes']"
        ]
        
        for selector in menu_selectors:
            if self.page.locator(selector).count() > 0:
                print(f"Found menu element: {selector}")
                expect(self.page.locator(selector).first).to_be_attached()
                return
        
        assert False, "Navigation menu not found on page"

    @allure.step("Click on About Us section")
    def click_about_us(self):
        original_url = self.get_current_url()
        self.page.get_by_role("link", name="[ О нас ]").click()
        self.wait_for_url_change(original_url)

    @allure.step("Click on Services section")
    def click_services(self):
        original_url = self.get_current_url()
        self.page.get_by_role("link", name="[ Услуги ]").click()
        self.wait_for_url_change(original_url)

    @allure.step("Click on Projects section")
    def click_projects(self):
        original_url = self.get_current_url()
        self.page.get_by_role("link", name="[ Проекты ]").click()
        self.wait_for_url_change(original_url)

    @allure.step("Click on Reviews section")
    def click_reviews(self):
        original_url = self.get_current_url()
        self.page.get_by_role("link", name="[ Отзывы ]").click()
        self.wait_for_url_change(original_url)

    @allure.step("Click on Contacts section")
    def click_contacts(self):
        original_url = self.get_current_url()
        self.page.get_by_role("link", name="[ Контакты ]").click()
        self.wait_for_url_change(original_url)

    @allure.step("Check URL pattern")
    def check_url_pattern(self, pattern):
        expect(self.page).to_have_url(pattern)
        self.take_screenshot(f"url_check_{pattern}")

    @allure.step("Check page title")
    def check_page_title_contains(self, text):
        expect(self.page).to_have_title(text)

    @allure.step("Click on Choose Specialist button")
    def click_choose_specialist(self):
        self.page.get_by_role("link", name="Выбрать специалиста").click()

    @allure.step("Click on Details button")
    def click_details(self):
        self.page.get_by_role("link", name="Подробнее").click()

    # ДОБАВЛЯЕМ НОВЫЙ МЕТОД СЮДА ↓
    @allure.step("Check URL contains pattern")
    def check_url_contains(self, pattern):
        current_url = self.get_current_url()
        assert pattern in current_url, f"URL '{current_url}' does not contain '{pattern}'"
        self.take_screenshot(f"url_contains_{pattern}")
        return True