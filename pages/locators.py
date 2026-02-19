from selenium.webdriver.common.by import By


class Locators(object):

 FIRST_NAME=(By.CSS_SELECTOR, "#FirstName")
 LAST_NAME=(By.CSS_SELECTOR, "#LastName")
 EMAIL_REGISTER_FIELD=(By.CSS_SELECTOR, "#Email")
 COMPANY=(By.CSS_SELECTOR, "#Company")
 PASSWORD=(By.CSS_SELECTOR, "#Password")
 REGISTER_BTN_MAIN_SCREEN=(By.CSS_SELECTOR, ".ico-register")
 REGISTER_BTN=(By.CSS_SELECTOR, "#register-button")
 CONFIRM_PASSWORD=(By.CSS_SELECTOR, "#ConfirmPassword")
 REGISTRATION_COMPLETED=(By.CSS_SELECTOR, ".result")

 EMAIL_FIELD_ERROR=(By.CSS_SELECTOR, ".field-validation-error")
 FIRST_NAME_ERROR = (By.ID, "FirstName-error")
 LAST_NAME_ERROR = (By.ID, "LastName-error")
 PASSWORD_ERROR = (By.ID, "Password-error")
 CONFIRM_PASSWORD_ERROR = (By.ID, "ConfirmPassword-error")
 LOGIN_BTN=(By.CSS_SELECTOR, ".ico-login")
 LOGIN_EMAIL_FIELD=(By.CSS_SELECTOR, "#Email")
 LOGIN_PASS_FIELD=(By.CSS_SELECTOR, "#Password")
 SUBMIT_BTN=(By.CSS_SELECTOR, ".button-1.login-button")
 LOGOUT_LINK = (By.LINK_TEXT, "Log out")
 MY_ACCOUNT_LINK = (By.LINK_TEXT, "My account")

 ERROR_LOGIN_MSG = (By.CSS_SELECTOR, ".message-error.validation-summary-errors")
 LOGIN_EMAIL_FIELD_ERROR=(By.CSS_SELECTOR, "#Email-error")
 LOGOUT_BTN=(By.CSS_SELECTOR, ".ico-logout")

