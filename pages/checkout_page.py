from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

FIRST = (By.ID, "first-name")
LAST = (By.ID, "last-name")
POSTAL = (By.ID, "postal-code")
CONTINUE = (By.ID, "continue")
FINISH = (By.ID, "finish")
SUMMARY_TOTAL = (By.CLASS_NAME, "summary_total_label")

class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def fill_info(self, first, last, postal):
        self.wait.until(EC.visibility_of_element_located(FIRST)).send_keys(first)
        self.driver.find_element(*LAST).send_keys(last)
        self.driver.find_element(*POSTAL).send_keys(postal)

    def continue_(self):
        self.wait.until(EC.element_to_be_clickable(CONTINUE)).click()

    def finish(self):
        self.wait.until(EC.element_to_be_clickable(FINISH)).click()

    def total_visible(self):
        return self.wait.until(EC.visibility_of_element_located(SUMMARY_TOTAL)).is_displayed()