import time
from selenium.webdriver.support import expected_conditions as EC

from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait

from pages.base_page import BasePage
from pages.cart_locators import CartLocators


class ShoppingCartPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.wait = WebDriverWait(driver, 10)

    def search_product(self, product):
        self.fill_input(CartLocators.SEARCH_BOX, product)
        self.click(CartLocators.SEARCH_BTN)

    def get_name_of_product(self):
        self.move_to_element(CartLocators.PRODUCT_TITLE)
        return self.get_text(CartLocators.PRODUCT_TITLE)

    def click_product(self):
        self.move_to_element(CartLocators.PRODUCT_LINK)
        self.click(CartLocators.PRODUCT_LINK)
        time.sleep(3)

    def click_add_to_cart(self):
        self.move_to_element(CartLocators.ADD_TO_CART_BTN)
        self.click(CartLocators.ADD_TO_CART_BTN)

    def bar_msg(self):
        return self.get_text(CartLocators.BAR_NOTIFICATION)

    def cart_icon(self):
        self.wait_until_invisible(CartLocators.BAR_NOTIFICATION)
        self.click(CartLocators.ICON_CART)

    def quant_up_btn(self):
        self.click(CartLocators.QUANTITY_UP)

    def get_product_subtotal(self):
        return self.get_text(CartLocators.PRODUCT_SUBTOTAL)

    def remove_from_cart(self, num_to_remove):
        clicks_count = 0
        for i in range(num_to_remove):
            # חשוב: מביאים את הכפתורים מחדש בכל איטרציה כי הדף מתרענן
            buttons = self.driver.find_elements(*CartLocators.REMOVE_BUTTONS)

            if buttons:
                buttons[0].click()  # לוחץ על ה-X הראשון ברשימה
                clicks_count += 1

                # המתנה שהטעינה תסתיים כדי שהאייקון למעלה יתעדכן
                self.wait_until_invisible((By.CSS_SELECTOR, ".loading-mask"))
            else:
                break  # עוצר אם נגמרו הכפתורים בדף

        return clicks_count

    def get_number_of_cart_rows(self):
        """מחזיר את מספר שורות המוצרים הקיימות פיזית בטבלת העגלה"""
        # אנחנו משתמשים ב-find_elements כדי לקבל רשימה
        rows = self.driver.find_elements(*CartLocators.CART_ROWS)
        return len(rows)


    def get_row_total(self, row_index=0):
        """שולפת את המחיר הכולל של שורה ספציפית (מחיר * כמות)"""
        elements = self.driver.find_elements(*CartLocators.PRODUCT_SUBTOTALS)
        return self.clean_price(elements[row_index].text)

    def get_order_total(self):
        """שולפת את המחיר הסופי של כל העגלה (Total)"""
        element = self.driver.find_element(*CartLocators.ORDER_TOTAL)
        return self.clean_price(element.text)


    def click_checkout_btn(self):
        self.click(CartLocators.TERMS_CHECKBOX)
        self.click(CartLocators.CHECKOUT_BTN)

    def click_guest_checkout_btn(self):
        self.click(CartLocators.CHECKOUT_GUEST_BTN)

    def fill_checkout_billing_info(self, first_name, last_name, email, country, city, address, zip_code, phone):
        self.fill_input(CartLocators.FIRST_NAME, first_name)
        self.fill_input(CartLocators.LAST_NAME, last_name)
        self.fill_input(CartLocators.EMAIL, email)

        # בחירת מדינה מהרשימה
        self.select_by_text(CartLocators.COUNTRY_DROPDOWN, country)

        # מילוי שאר הפרטים
        self.fill_input(CartLocators.CITY, city)
        self.fill_input(CartLocators.ADDRESS_1, address)
        self.fill_input(CartLocators.ZIP_CODE, zip_code)
        self.fill_input(CartLocators.PHONE_NUMBER, phone)

    def select_by_text(self, locator, text):
        element = self.wait_for_element(locator)
        select = Select(element)
        select.select_by_visible_text(text)

    def get_cart_empty_msg(self):
        return self.get_text(CartLocators.CART_EMPTY_MSG)

    def get_cart_icon_count(self):
        text = self.get_text(CartLocators.CART_QTY_ICON)  # מחזיר לדוגמה "(3)"
        count = text.replace("(", "").replace(")", "")
        return int(count)

    def select_computers(self):
        self.click(CartLocators.COMPUTERS_LINK)
        self.click(CartLocators.NOTEBOOKS_CATEGORY)

        # שליפת כל הכפתורים בדף
        product_boxes = self.driver.find_elements(*CartLocators.PRODUCT_BOXES)
        for box in product_boxes[1:]:
           add_button=box.find_element(*CartLocators.ADD_TO_CART_BUTTONS)
           self.driver.execute_script("arguments[0].click();", add_button)
           add_button.click()

           self.wait_until_invisible((By.CSS_SELECTOR, ".ajax-products-busy"))

    def fill_estimate_shipping(self, country_name, zip_code):
        self.click(CartLocators.ESTIMATE_SHIPPING_BUTTON)

        country_dropdown = Select(self.driver.find_element(*CartLocators.COUNTRY_SELECT))
        country_dropdown.select_by_visible_text(country_name)
        zip_field = WebDriverWait(self.driver, 10).until(
        EC.element_to_be_clickable(CartLocators.ZIP_CODE_INPUT))
        zip_field.send_keys(zip_code)
        self.click(CartLocators.APPLY_SHIPPING_BUTTON)

    def change_currency(self, currency_name):
        # מציאת אלמנט ה-Select
        currency_dropdown_element = self.driver.find_element(*CartLocators.CURRENCY_SELECTOR)

        # שימוש ב-Select כדי לבחור לפי הטקסט הנראה לעין
        dropdown = Select(currency_dropdown_element)
        dropdown.select_by_visible_text(currency_name)

        # המתנה קצרה לרענון הדף (ב-nopCommerce החלפת מטבע מרעננת את הדף)
        self.wait_until_invisible((By.CSS_SELECTOR, ".ajax-loading-block-window"))

    def get_get_order_total_text(self):
        return
