import pytest
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))) # Añade el directorio padre al path
from utils.funciones_auxiliares import login_saucedemo, get_driver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
import time




# Fixture para el driver
@pytest.fixture #(scope="session")
def driver():
    # Inicializa el driver
    driver = get_driver()
    yield driver #Se encarga de darle al navegador el driver
     #Cierra el navegador al finalizar la prueba
    driver.quit()

def test_login(driver):
    login_saucedemo(driver)
    # Navegar a la página de login de saucedemo.com
    # Se envian las credenciales y se hace clic en el botón de login
    # Validar que el login fue exitoso verificando la URL actual
    assert driver.current_url == "https://www.saucedemo.com/inventory.html" # Valida que se haya ingresado a la página de inventario

    driver.save_screenshot("val_front_inv.png") # captura de pantalla de productos. Se valida que se haya ingresado a la página de inventario.

    titulo = driver.find_element(By.CLASS_NAME, "app_logo").text # Obtiene el texto del elemento con la clase "app_logo"    
    assert titulo == "Swag Labs"  # Valida que el título de la página sea Swag Labs"


def test_catalogo(driver):
    login_saucedemo(driver)

    lista_productos = WebDriverWait(driver, 10).until(
        EC.visibility_of_all_elements_located((By.CLASS_NAME, "inventory_item")))
    assert len(lista_productos) == 6  # Valida que haya 6 productos en el catálogo

    titulo = driver.find_element(By.CLASS_NAME, "title").text
    assert "Products" in titulo  # Valida que el encabezado contenga la palabra "Products"

    driver.save_screenshot("val_front_catalogo.png")  # Captura de pantalla del catálogo de productos

    menu = WebDriverWait(driver, 10).until(
    EC.visibility_of_element_located((By.ID, "react-burger-menu-btn")))
    assert menu.is_displayed()  # Valida que el botón de menú esté visible

    filtro = driver.find_element(By.CLASS_NAME, "product_sort_container")
    assert filtro.is_displayed()  # Valida que el filtro de productos esté visible

    precio_primero = driver.find_element(By.CLASS_NAME, "inventory_item_price").text.strip()
    assert "29.99" in precio_primero # Valida que el precio del primer producto esté visible y sea correcto



def test_carrito(driver):
    login_saucedemo(driver)

    agregar_carrito = driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack").click()

    items_carrito = driver.find_element(By.CLASS_NAME, "shopping_cart_badge").text
    assert items_carrito == "1"  # Valida que el carrito tenga 1 ítem

    ingreso_carrito = driver.find_element(By.CLASS_NAME, "shopping_cart_link").click()
    assert driver.current_url == "https://www.saucedemo.com/cart.html"  # Valida que se haya ingresado a la página del carrito

    time.sleep(3)
    driver.save_screenshot("val_front_carrito.png")  # Captura de pantalla del carrito de compras

    driver.quit()
  