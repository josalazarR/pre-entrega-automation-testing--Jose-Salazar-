from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time 
from selenium.webdriver.common.keys import Keys

servicio = Service(ChromeDriverManager().install())

driver = webdriver.Chrome(service=servicio)


driver.maximize_window() #maximiza la ventana del navegador
driver.get("https://www.saucedemo.com/")


user_name = driver.find_element(By.ID, "user-name")
user_name.send_keys("standard_user")

password = driver.find_element(By.ID, "password")
password.send_keys("secret_sauce")

login_button = driver.find_element(By.ID, "login-button")
login_button.click()

driver.save_screenshot("val_front_inv.png") # captura de pantalla de productos. Se valida que se haya ingresado a la página de inventario

assert driver.current_url == "https://www.saucedemo.com/inventory.html"


input()

            