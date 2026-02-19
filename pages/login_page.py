import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.wait import WebDriverWait

from pages.base_page import BasePage
from pages.locators import Locators


class LoginPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.wait = WebDriverWait(driver, 10)

    def fill_info(self, username,lastname,email,company,password,confirm_password):
        self.fill_input(Locators.FIRST_NAME, username)
        self.fill_input(Locators.LAST_NAME, lastname)
        self.fill_input(Locators.EMAIL_REGISTER_FIELD, email)
        self.fill_input(Locators.COMPANY, company)
        self.fill_input(Locators.PASSWORD, password)
        self.fill_input(Locators.CONFIRM_PASSWORD, confirm_password)

    def click_register_main_screen(self):
        self.click(Locators.REGISTER_BTN_MAIN_SCREEN)

    def btn_register_second_screen(self):
        self.click(Locators.REGISTER_BTN)

    def register_complete_msg(self):
        return self.get_text(Locators.REGISTRATION_COMPLETED)

    def get_email_error(self):
        return self.get_text(Locators.EMAIL_FIELD_ERROR)

    def get_field_error(self, field_name):
        errors_map = {
            "first_name": Locators.FIRST_NAME_ERROR,
            "last_name": Locators.LAST_NAME_ERROR,
            "email": Locators.EMAIL_FIELD_ERROR,
             "company": Locators.COMPANY,
            "password": Locators.PASSWORD_ERROR,
            "confirm_password": Locators.CONFIRM_PASSWORD_ERROR
        }
        return self.get_text(errors_map[field_name])

    def login_btn(self):
        return self.click(Locators.LOGIN_BTN)

    def fill_login_info(self,email,password):
        self.fill_input(Locators.LOGIN_EMAIL_FIELD, email)
        self.fill_input(Locators.LOGIN_PASS_FIELD, password)



    def get_login_error(self, error_type):
        login_errors = {
            "summary": Locators.ERROR_LOGIN_MSG,  # הודעה אדומה למעלה
            "email_field": Locators.LOGIN_EMAIL_FIELD_ERROR  # שגיאת ולידציה של השדה
        }
        return self.get_text(login_errors[error_type])

    def click_submit_login(self):
        self.click(Locators.SUBMIT_BTN)

    def is_logout_button_displayed(self):
        try:
            # שימוש ב-Wait כדי לתת לדף זמן להיטען אחרי הלחיצה
            return self.wait_for_element(Locators.LOGOUT_LINK).is_displayed()
        except:
            return False

    def is_login_button_displayed(self):

            # שימוש ב-Wait כדי לתת לדף זמן להיטען אחרי הלחיצה
            return self.wait_for_element(Locators.LOGOUT_BTN).is_displayed()
