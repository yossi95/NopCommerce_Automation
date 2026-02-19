
import allure
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from pages.base_page import BasePage
from pages.search_locators import SearchLocators

class SearchResultsPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    @allure.step("Get name of the first product in results")
    def get_first_result_name(self):
        titles = self.driver.find_elements(*SearchLocators.PRODUCT_TITLES)
        self.move_to_element(SearchLocators.PRODUCT_TITLES)
        return titles[0].text if titles else ""

    @allure.step("Get all product names from the current results page")
    def get_all_product_names(self):
        titles = self.driver.find_elements(*SearchLocators.PRODUCT_TITLES)
        self.move_to_element(SearchLocators.PRODUCT_TITLES)
        return [el.text for el in titles]

    @allure.step("Extract and convert all product prices to floats")
    def get_all_product_prices(self):
        price_elements = self.driver.find_elements(*SearchLocators.PRODUCT_PRICES)
        prices = []
        for el in price_elements:
            # ניקוי הטקסט מסימני מטבע ($, €, ₪) ופסיקים כדי להפוך למספר
            clean_price = el.text.replace('$', '').replace('€', '').replace('₪', '').replace(',', '').strip()
            prices.append(float(clean_price))
        return prices

    @allure.step("Apply sort order: {sort_text}")
    def sort_by_text(self, sort_text):
        dropdown_element = self.driver.find_element(*SearchLocators.SORT_DROPDOWN)
        select = Select(dropdown_element)
        select.select_by_visible_text(sort_text)
        # המתנה קצרה לרענון התוצאות (AJAX)
        self.wait_until_invisible((By.CLASS_NAME, "ajax-loading-block-window"))

    @allure.step("Get 'No Results' message text")
    def get_no_results_message(self):
        return self.get_text(SearchLocators.NO_RESULTS_MSG)

    @allure.step("Apply price filter via URL: {min_p} - {max_p}")
    def apply_price_filter(self, min_p, max_p):
        # הזרקת הטווח לכתובת ה-URL (הכי יציב ללוגיקה)
        current_url = self.driver.current_url
        separator = "&" if "?" in current_url else "?"
        filtered_url = f"{current_url}{separator}price={min_p}-{max_p}"

        self.driver.get(filtered_url)
        self.wait_until_invisible((By.CLASS_NAME, "ajax-loading-block-window"))

    @allure.step("Verify slider UI matches the filtered range")
    def get_slider_ui_range(self):
        # שליפת הערכים שהסליידר מציג פיזית למשתמש (מופיע ב-DevTools שלך)
        from_val = self.get_text(SearchLocators.PRICE_DISPLAY_FROM)
        to_val = self.get_text(SearchLocators.PRICE_DISPLAY_TO)
        return int(from_val), int(to_val)