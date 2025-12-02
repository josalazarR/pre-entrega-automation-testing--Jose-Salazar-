from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

USER_INPUT = (By.ID, "user-name")
PASSWORD_INPUT = (By.ID, "password")
LOGIN_BTN = (By.ID, "login-button")
ERROR_BANNER = (By.CSS_SELECTOR, "[data-test='error']")

class LoginPage:
    def __init__(self, driver, base_url="https://www.saucedemo.com/"):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.base_url = base_url

    def open(self):
        self.driver.get(self.base_url)
        return self

    def login(self, username, password):
        self.wait.until(EC.visibility_of_element_located(USER_INPUT)).clear()
        self.driver.find_element(*USER_INPUT).send_keys(username)
        self.driver.find_element(*PASSWORD_INPUT).send_keys(password)
        self.driver.find_element(*LOGIN_BTN).click()

    def get_error_text(self):
        el = self.wait.until(EC.visibility_of_element_located(ERROR_BANNER))
        return el.text

    def is_error_visible(self):
        try:
            return self.wait.until(EC.visibility_of_element_located(ERROR_BANNER)).is_displayed()
        except:
            return False
    
    