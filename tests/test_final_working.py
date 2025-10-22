import pytest
import allure
from playwright.sync_api import Page
from pages.main_page import MainPage

@allure.epic("Effective Mobile - Final Working Tests")
@allure.feature("Simple URL Navigation")
class TestFinalWorking:

    @pytest.fixture(autouse=True)
    def setup(self, page: Page):
        self.main_page = MainPage(page)
        self.main_page.navigate()
        yield

    def test_about_us_navigation(self):
        """Test navigation to About Us section"""
        print("Testing About Us navigation...")
        self.main_page.click_about_us()
        self.main_page.check_url_contains("#about")
        print("✅ About Us navigation test PASSED!")

    def test_services_navigation(self):
        """Test navigation to Services section"""
        print("Testing Services navigation...")
        self.main_page.click_services()
        self.main_page.check_url_contains("#moreinfo")
        print("✅ Services navigation test PASSED!")

    def test_projects_navigation(self):
        """Test navigation to Projects section"""
        print("Testing Projects navigation...")
        self.main_page.click_projects()
        self.main_page.check_url_contains("#cases")
        print("✅ Projects navigation test PASSED!")

    def test_contacts_navigation(self):
        """Test navigation to Contacts section"""
        print("Testing Contacts navigation...")
        self.main_page.click_contacts()
        self.main_page.check_url_contains("#contacts")
        print("✅ Contacts navigation test PASSED!")

    def test_complete_navigation_flow(self):
        """Test complete navigation flow through all sections"""
        print("Starting complete navigation test...")
        
        # Test About Us
        self.main_page.navigate()
        self.main_page.click_about_us()
        self.main_page.check_url_contains("#about")
        print("✓ About Us OK")
        
        # Test Services
        self.main_page.navigate()
        self.main_page.click_services()
        self.main_page.check_url_contains("#moreinfo")
        print("✓ Services OK")
        
        # Test Projects
        self.main_page.navigate()
        self.main_page.click_projects()
        self.main_page.check_url_contains("#cases")
        print("✓ Projects OK")
        
        # Test Contacts
        self.main_page.navigate()
        self.main_page.click_contacts()
        self.main_page.check_url_contains("#contacts")
        print("✓ Contacts OK")
        
        print("🎉 ALL NAVIGATION TESTS COMPLETED SUCCESSFULLY!")