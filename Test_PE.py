from selenium import webdriver
from selenium.webdriver.common.by import By
import time 
from selenium.webdriver.support.ui import WebDriverWait
import pytest
from selenium.webdriver.support import expected_conditions as EC
import funciones_auxiliares

driver = webdriver.Chrome()
# webdriver llama al navegador que vamos a usar, en caso de otro navegador cambiar Chrome por el que se desee. EJM: driver = webdriver.Firefox()

driver.maximize_window() #maximiza la ventana del navegador

driver.get("https://www.saucedemo.com/")


mi_login = WebDriverWait(driver, 5).until(EC.visibility_of_all_elements_located((By.ID, 'user-name')))

user_name = driver.find_element(By.ID, "user-name")
user_name.send_keys("standard_user")

password = driver.find_element(By.ID, "password")
password.send_keys("secret_sauce")

login_button = driver.find_element(By.ID, "login-button")
login_button.click()

WebDriverWait(driver, 10).until(EC.url_to_be("https://www.saucedemo.com/inventory.html"))

assert driver.current_url == "https://www.saucedemo.com/inventory.html"


input()

            
#     try:
    
#         driver.get("www.saucedemo.com ")
#         print("Página cargada:", driver.title)

#         my_image = WebDriverWait(driver, 10).until(EC.visibility_of_all_elements_located((By.ID, 'the_slow_image')))
        
#         # Wait for the page to load and the element to be present
#         wait = WebDriverWait(driver, 10)
#         element = wait.until(lambda d: d.find_element(By.ID, "pe-element-id"))

#         time.sleep(10)
        
#     #     # Perform actions on the element (e.g., click, input text)
#     #     element.click()
        
#     #     # Additional test assertions can be added here
#     #     assert "Expected Text" in driver.page_source
        
#     finally:
#         input("Presiona Enter para cerrar el navegador...")