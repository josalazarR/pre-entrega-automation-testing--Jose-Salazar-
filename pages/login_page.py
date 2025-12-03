from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.logger_setup import LoggerSetup
from utils.log_decorators import log_step

USER_INPUT = (By.ID, "user-name")
PASSWORD_INPUT = (By.ID, "password")
LOGIN_BTN = (By.ID, "login-button")
ERROR_BANNER = (By.CSS_SELECTOR, "[data-test='error']")

class LoginPage:
    def __init__(self, driver, base_url="https://www.saucedemo.com/"):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)
        self.base_url = base_url
        self.logger = LoggerSetup.setup_logger(__name__)

    @log_step()
    def open(self):
        self.logger.info(f"Accediendo a: {self.base_url}")
        self.driver.get(self.base_url)
        self.logger.debug(f"Página cargada: {self.driver.current_url}")
        return self

    @log_step()
    def login(self, username, password):
        self.logger.info(f"Iniciando login con usuario: {username}")
        self.wait.until(EC.visibility_of_element_located(USER_INPUT)).clear()
        self.logger.debug(f"Campo de usuario limpiado")
        self.driver.find_element(*USER_INPUT).send_keys(username)
        self.logger.debug(f"Usuario ingresado: {username}")
        self.driver.find_element(*PASSWORD_INPUT).send_keys(password)
        self.logger.debug(f"Contraseña ingresada")
        self.driver.find_element(*LOGIN_BTN).click()
        self.logger.info(f"Botón de login clickeado")

    @log_step()
    def get_error_text(self):
        self.logger.info("Obteniendo texto de error")
        el = self.wait.until(EC.visibility_of_element_located(ERROR_BANNER))
        error_text = el.text
        self.logger.warning(f"Error encontrado: {error_text}")
        return error_text

    @log_step()
    def is_error_visible(self):
        try:
            is_visible = self.wait.until(EC.visibility_of_element_located(ERROR_BANNER)).is_displayed()
            self.logger.warning(f"Error visible en página: {is_visible}")
            return is_visible
        except Exception as e:
            self.logger.debug(f"Error no visible: {e}")
            return False
    
    