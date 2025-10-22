import pytest
from playwright.sync_api import sync_playwright
import allure

@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        yield browser
        browser.close()

@pytest.fixture(scope="function")
def page(browser):
    context = browser.new_context(
        viewport={'width': 1920, 'height': 1080},
        ignore_https_errors=True
    )
    page = context.new_page()
    
    # Обработка непредвиденных ошибок
    page.on("pageerror", lambda exception: 
        allure.attach(f"Page error: {exception}", name="Page Error", attachment_type=allure.attachment_type.TEXT))
    
    page.on("console", lambda msg: 
        allure.attach(f"Console: {msg.text}", name="Console", attachment_type=allure.attachment_type.TEXT))
    
    yield page
    context.close()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    
    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page:
            allure.attach(
                page.screenshot(),
                name="screenshot",
                attachment_type=allure.attachment_type.PNG
            )