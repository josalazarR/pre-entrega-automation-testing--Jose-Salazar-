from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

TITLE = (By.CLASS_NAME, "title")
PRODUCTS = (By.CLASS_NAME, "inventory_item")
PRODUCT_NAME = (By.CLASS_NAME, "inventory_item_name")
PRODUCT_PRICE = (By.CLASS_NAME, "inventory_item_price")
ADD_BUTTON = (By.TAG_NAME, "button")
CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
MENU_BTN = (By.ID, "react-burger-menu-btn")
FILTER = (By.CLASS_NAME, "product_sort_container")
LOGOUT_LINK = (By.ID, "logout_sidebar_link")

class InventoryPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def titulo(self):
        return "inventory.html" in self.driver.current_url

    def obtener_titulo(self):
        return self.driver.find_element(*self.TITLE).text

    def listar_productos(self):
        return self.wait.until(EC.presence_of_all_elements_located(PRODUCTS))

    def agregar_al_carrito(self):
        primer_boton = self.driver.find_element(*self.ADD_BUTTON)[0]
        primer_boton.click()
        return self
        
    def precio_primer_producto(self):
        items = self.listar_productos()
        return items[0].find_element(*PRODUCT_PRICE).text.strip()

    def menu_visible(self):
        return self.wait.until(EC.visibility_of_element_located(MENU_BTN)).is_displayed()