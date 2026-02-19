import allure
import pytest
from selenium.webdriver.common.by import By

from tests.base_test import BaseTest


class TestLogin(BaseTest):

    @allure.story("User Registration")
    @allure.title("TC-004: Register with Valid Data")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description(
        "Verify that a new user can successfully register by filling all required fields with valid data.")
    def test_register(self):
        with allure.step("Navigate to Registration screen"):
            self.login_page.click_register_main_screen()

        with allure.step("Fill registration form"):
            self.login_page.fill_info("yossi", "sibo", "yossi@gmail.com", "amdox", "1212323", "1212323")

        with allure.step("Submit registration"):
            self.login_page.btn_register_second_screen()

        with allure.step("Verify registration success message"):
            msg = self.login_page.register_complete_msg()
            assert "Your registration completed" in msg

    @pytest.mark.parametrize("firstname, lastname, email, comp, password,"
                             " confirm_password, field_to_check, expected_error", [

        # 1. בדיקת שם פרטי חסר
        ("", "sibo", "yossi@test.com","amdox", "123456", "123456", "first_name", "First name is required."),

        # 2. בדיקת שם משפחה חסר
        ("yossi", "", "yossi@test.com","amdox", "123456", "123456", "last_name", "Last name is required."),

        # 3. בדיקת מייל לא תקין
        ("yossi", "sibo", "invalid-email","amdox", "123456", "123456", "email", "Please enter a valid email address."),

        # 4. בדיקת מייל חסר
        ("yossi", "sibo", "","amdox", "123456", "123456", "email", "Email is required."),

        # 5. בדיקת סיסמה חסרה
        ("yossi", "sibo", "yossi@test.com","amdox", "", "", "confirm_password", "Password is required."),

        # 6. בדיקת אישור סיסמה לא תואם
        ("yossi", "sibo", "yossi@test.com","amdox", "123456", "654321", "confirm_password",
         "The password and confirmation password do not match.")
    ])

    @allure.severity(allure.severity_level.CRITICAL)  # דרגת חשיבות
    @allure.feature("Registration")  # שם הפיצ'ר
    @allure.story("Negative Registration Test")  # סיפור המשתמש
    def test_register_all_fields_validation(self, firstname, lastname, email,comp, password, confirm_password,
        field_to_check, expected_error):

        self.login_page.click_register_main_screen()
        self.login_page.fill_info(firstname, lastname, email, comp, password, confirm_password)
        self.login_page.btn_register_second_screen()
        actual_error = self.login_page.get_field_error(field_to_check)
        assert expected_error == actual_error

    @allure.story("Successful Login")
    @allure.title("TC-001: Login with Valid Credentials")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.description("Verify that a registered user can log in successfully and see the Logout button.")

    def test_login_with_valid_data(self):
        self.login_page.login_btn()
        self.login_page.fill_login_info("siboyossi@gmail.com","6Qj@@4d7nLpLePf")
        assert self.login_page.is_logout_button_displayed() == True, "ההתחברות נכשלה - כפתור Logout לא מופיע"

    @allure.severity(allure.severity_level.BLOCKER)
    @allure.feature("Login")
    @allure.story("Negative Login Tests - Validation Messages")
    # תיקון: שם הפרמטר הרביעי שונה מ-test_type ל-field_to_check כדי להתאים לשימוש בפונקציה
    @pytest.mark.parametrize("email, pwd, expected_result, field_to_check", [

        # TC-003: מייל וססמה חסרים - השגיאה מופיעה מתחת לשדה האימייל
        ("", "", "Please enter your email", "email_field"),
        #
        # TC-004: מייל לא תקין - השגיאה מופיעה מתחת לשדה האימייל
        ("abcdef", "123456", "Please enter a valid email address.", "email_field"),
        #
        # # תרחיש: אימייל לא קיים - השגיאה מופיעה בסיכום הכללי (Summary)
        ("non_existent@test.com", "123456",
         "Login was unsuccessful. Please correct the errors and try again.\nNo customer account found", "summary")
    ])

    def test_login_ddt(self, email, pwd, expected_result, field_to_check):
        self.login_page.login_btn()
        self.login_page.fill_login_info(email, pwd)
        # לחיצה על כפתור הלוגין חסרה כדי להפעיל את השגיאות
        self.login_page.click_submit_login()

        with allure.step(f"בדיקת הודעת שגיאה בשדה: {field_to_check}"):
            error_msg = self.login_page.get_login_error(field_to_check)
            assert expected_result in error_msg, f"Expected {expected_result} but got {error_msg}"

    @allure.story("Logout Logic")
    @allure.title("TC-002: User Logout Verification")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.description("Verify that a logged-in user can log out and the 'Login' link reappears.")
    def test_logout(self):
     with allure.step("Login to the system first"):
        self.login_page.login_btn()
        self.login_page.fill_login_info("siboyossi@gmail.com", "6Qj@@4d7nLpLePf")
        self.login_page.click_submit_login()
        is_logged_out = self.login_page.is_login_button_displayed()
        assert is_logged_out is True, "המשתמש לא התנתק בהצלחה - כפתור Login לא הופיע"

