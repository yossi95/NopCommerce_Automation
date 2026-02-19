import pytest
import allure
import undetected_chromedriver as uc
from selenium import webdriver
from allure_commons.types import AttachmentType
from pages.login_page import LoginPage
from pages.search_result_page import SearchResultsPage
from pages.shopping_cart_page import ShoppingCartPage

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call): # תיקון שם הפונקציה (בלי er)
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        try:
            # דרך בטוחה יותר לשלוף את הדרייבר מה-class
            cls = item.cls
            if cls and hasattr(cls, 'driver'):
                allure.attach(
                    cls.driver.get_screenshot_as_png(),
                    name="Failure_Screenshot",
                    attachment_type=AttachmentType.PNG
                )
        except Exception as e:
            print(f"Failed to take screenshot: {e}")

@pytest.fixture(scope="function", autouse=True)
def setup_driver(request):
    options = webdriver.ChromeOptions()
    options.add_argument("--disable-blink-features=AutomationControlled")

    # שים לב: version_main=143 חייב להתאים לגרסת הכרום שלך.
    # אם זה עדיין עושה בעיות, נסה להסיר את הפרמטר הזה.
    driver = uc.Chrome(options=options, version_main=143)

    driver.maximize_window()
    driver.get("https://demo.nopcommerce.com/")

    if request.cls is not None:
        request.cls.driver = driver
        request.cls.login_page = LoginPage(driver)
        request.cls.shopping_cart_page = ShoppingCartPage(driver)
        request.cls.search_result_page = SearchResultsPage(driver)

    yield
    driver.quit()