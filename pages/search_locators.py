

from selenium.webdriver.common.by import By

class SearchLocators:
    PRODUCT_TITLES = (By.CSS_SELECTOR, ".product-title a")
    PRODUCT_PRICES = (By.CSS_SELECTOR, ".actual-price")
    SORT_DROPDOWN = (By.ID, "products-orderby")
    NO_RESULTS_MSG = (By.CLASS_NAME, "no-result")
    # לוקייטור כללי לטווח מחירים (בהתאם למבנה ה-Sidebar ב-nopCommerce)
    PRICE_FILTER_LINK = (By.XPATH, "//ul[@class='price-range-selector']//a[contains(text(), '{0}')]")

    PRICE_SLIDER_LEFT = (By.CSS_SELECTOR, "#price-range-slider span:nth-child(2)")
    PRICE_SLIDER_RIGHT = (By.CSS_SELECTOR, "#price-range-slider span:nth-child(3)")
    PRICE_DISPLAY_FROM = (By.CSS_SELECTOR, ".selected-price-range .from")
    PRICE_DISPLAY_TO = (By.CSS_SELECTOR, ".selected-price-range .to")