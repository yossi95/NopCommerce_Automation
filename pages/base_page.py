import time

from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
from selenium.webdriver.common.action_chains import ActionChains


class BasePage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()
        time.sleep(2)

    def fill_input(self, locator, text):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)
        time.sleep(1)

    def get_text(self, locator):
        return self.driver.find_element(*locator).text

    def wait_for_element(self, locator, timeout=10):
        """
        מתודת עזר להמתנה עד שהאלמנט מופיע ב-DOM וניתן לזיהוי
        """
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )


    def move_to_element(self, locator):
        element = self.wait_for_element(locator)
        actions = ActionChains(self.driver)
        actions.move_to_element(element).perform()
        time.sleep(2)

    def wait_until_invisible(self, locator, timeout=10):
        """ממתין שהאלמנט ייעלם מהמסך לפני שממשיכים"""
        return self.wait.until(EC.invisibility_of_element_located(locator))

    def clean_price(self, price_text):
        """מנקה סימני מטבע ופסיקים והופכת למספר עשרוני"""
        # מסיר $, פסיקים ורווחים מיותרים
        cleaned = price_text.replace('$', '').replace(',', '').strip()
        return float(cleaned)