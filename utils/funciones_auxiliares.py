from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import os
import datetime


URL = "https://www.saucedemo.com/"
USERNAME = "standard_user"
PASSWORD = "secret_sauce"
INVENTORY_URL = "https://www.saucedemo.com/inventory.html"
CART_URL = "https://www.saucedemo.com/cart.html"
CHECKOUT_URL = "https://www.saucedemo.com/checkout-step-one.html"

def get_driver():
    """Crea y devuelve un driver Chrome configurado con opciones de bloqueo de popups."""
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
    driver = webdriver.Chrome(service=service, options=options)
    driver.maximize_window()
    driver.implicitly_wait(5)

    return driver


def login_saucedemo(driver):
    """Realiza login en SauceDemo con credenciales por defecto."""
    driver.get(URL)
    wait = WebDriverWait(driver, 10)
    
    # Ingresar credenciales
    wait.until(EC.visibility_of_element_located((By.NAME, "user-name"))).send_keys(USERNAME)
    driver.find_element(By.NAME, "password").send_keys(PASSWORD)
    driver.find_element(By.ID, "login-button").click()
    
    # Esperar a que la URL cambie a inventory
    wait.until(EC.url_to_be(INVENTORY_URL))


def logout_saucedemo(driver):
    """Realiza logout desde la página de inventario."""
    wait = WebDriverWait(driver, 10)
    # Abrir menú hamburguesa
    menu_btn = wait.until(EC.element_to_be_clickable((By.ID, "react-burger-menu-btn")))
    menu_btn.click()
    # Hacer clic en Logout
    logout_btn = wait.until(EC.element_to_be_clickable((By.ID, "logout_sidebar_link")))
    logout_btn.click()
    # Esperar a volver a login
    wait.until(EC.url_to_be(URL))


def add_to_cart_by_name(driver, product_name):
    """Añade un producto al carrito por su nombre (p.ej. 'Sauce Labs Backpack')."""
    wait = WebDriverWait(driver, 10)
    # Encontrar el producto por su nombre
    product = None
    items = driver.find_elements(By.CLASS_NAME, "inventory_item")
    available_names = []
    for item in items:
        name = item.find_element(By.CLASS_NAME, "inventory_item_name").text.strip()
        available_names.append(name)
        if name == product_name:
            product = item
            break
    
    if not product:
        # Mensaje más informativo para depuración
        raise ValueError(
            f"Producto '{product_name}' no encontrado. Nombres disponibles: {available_names}"
        )
    
    # Añadir al carrito
    btn = product.find_element(By.TAG_NAME, "button")
    btn.click()
    time.sleep(0.5)


def get_cart_count(driver):
    """Devuelve el número de items en el carrito."""
    try:
        badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
        return int(badge.text)
    except:
        return 0


def go_to_cart(driver):
    """Navega a la página del carrito."""
    wait = WebDriverWait(driver, 10)
    # El enlace clicable al carrito tiene la clase 'shopping_cart_link'
    cart_link = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "shopping_cart_link")))
    cart_link.click()
    wait.until(EC.url_to_be(CART_URL))


def proceed_to_checkout(driver):
    """Continúa al checkout desde la página del carrito."""
    wait = WebDriverWait(driver, 10)
    checkout_btn = wait.until(EC.element_to_be_clickable((By.ID, "checkout")))
    checkout_btn.click()
    wait.until(EC.url_to_be(CHECKOUT_URL))


def fill_checkout_info(driver, first_name, last_name, postal_code):
    """Completa la información de checkout."""
    wait = WebDriverWait(driver, 10)
    
    first_name_input = wait.until(EC.visibility_of_element_located((By.ID, "first-name")))
    first_name_input.send_keys(first_name)
    
    last_name_input = driver.find_element(By.ID, "last-name")
    last_name_input.send_keys(last_name)
    
    postal_input = driver.find_element(By.ID, "postal-code")
    postal_input.send_keys(postal_code)


def continue_checkout(driver):
    """Continúa con el checkout después de rellenar info."""
    wait = WebDriverWait(driver, 10)
    continue_btn = wait.until(EC.element_to_be_clickable((By.ID, "continue")))
    continue_btn.click()
    wait.until(EC.url_contains("/checkout-step-two"))


def finish_purchase(driver):
    """Completa la compra en la página final."""
    wait = WebDriverWait(driver, 10)
    finish_btn = wait.until(EC.element_to_be_clickable((By.ID, "finish")))
    finish_btn.click()
    wait.until(EC.url_contains("/checkout-complete"))


def save_screenshot(driver, test_name: str = None, folder: str = "screenshots") -> str:
    """Guarda una captura con nombre que incluye el test (opcional) y la fecha/hora.

    Args:
        driver: WebDriver
        test_name: nombre del test o etiqueta a incluir en el archivo
        folder: carpeta donde guardar la captura

    Returns:
        Ruta del archivo guardado
    """
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_name = test_name.replace(" ", "_") if test_name else "test"
    filename = f"{safe_name}_{ts}.png"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, filename)
    try:
        driver.save_screenshot(path)
    except Exception:
        # No interrumpir si falla la captura
        path = ""
    return path
    

