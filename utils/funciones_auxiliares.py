from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager

URL = "https://www.saucedemo.com/"
USERNAME = "standard_user"
PASSWORD = "secret_sauce"

def get_driver():
   options = Options()
   options.add_argument("--disable-notifications")
   options.add_argument("--disable-popup-blocking")
   options.add_argument("--disable-infobars")
   options.add_argument("--disable-password-manager-reauthentication")
   options.add_experimental_option("prefs", {
       "credentials_enable_service": False,
       "profile.password_manager_enabled": False
   })

   service = Service(ChromeDriverManager().install())
   driver = webdriver.Chrome(service=service)
   driver.maximize_window() # Maximiza la ventana del navegador

   driver.implicitly_wait(5)  # Espera implícita de 7 segundos. Normalmente se usa luego de instalación del driver

   return driver


def login_saucedemo(driver):

    driver.get(URL)

    # Ingresar credenciales
    WebDriverWait(driver, 5).until(EC.visibility_of_element_located((By.NAME, "user-name"))).send_keys(USERNAME) #espera explicita, generalmente se usa para funcionalidades criticas
    # driver.find_element(By.NAME, "user-name").send_keys(USERNAME)
    driver.find_element(By.NAME, "password").send_keys(PASSWORD)
    driver.find_element(By.ID, "login-button").click()

    #time.sleep(2)
    

