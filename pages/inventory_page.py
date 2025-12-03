from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from utils.logger_setup import LoggerSetup
from utils.log_decorators import log_step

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
        self.logger = LoggerSetup.setup_logger(__name__)
        
    @log_step()
    def titulo(self):
        es_inventory = "inventory.html" in self.driver.current_url
        self.logger.debug(f"URL es inventory: {es_inventory}")
        return es_inventory

    @log_step()
    def obtener_titulo(self):
        titulo = self.driver.find_element(*TITLE).text
        self.logger.info(f"Título de página: {titulo}")
        return titulo

    @log_step()
    def listar_productos(self):
        productos = self.wait.until(EC.presence_of_all_elements_located(PRODUCTS))
        self.logger.info(f"Se encontraron {len(productos)} productos")
        return productos

    @log_step()
    def agregar_al_carrito(self):
        elems = self.driver.find_elements(*ADD_BUTTON)
        if elems:
            self.logger.info(f"Agregando primer producto al carrito")
            elems[0].click()
        return self

    @log_step()
    def precio_primer_producto(self):
        items = self.listar_productos()
        precio = items[0].find_element(*PRODUCT_PRICE).text.strip()
        self.logger.debug(f"Precio primer producto: {precio}")
        return precio

    @log_step()
    def menu_visible(self):
        is_visible = self.wait.until(EC.visibility_of_element_located(MENU_BTN)).is_displayed()
        self.logger.debug(f"Menú visible: {is_visible}")
        return is_visible

   
    def is_open(self):
        return self.titulo()

    def get_title(self):
        return self.obtener_titulo()

    def list_products(self):
        return self.listar_productos()

    @log_step()
    def add_to_cart_by_name(self, product_name):
        self.logger.info(f"Buscando producto para agregar al carrito: {product_name}")
        items = self.list_products()
        for item in items:
            name = item.find_element(*PRODUCT_NAME).text.strip()
            if name == product_name:
                self.logger.debug(f"Producto encontrado: {product_name}")
                item.find_element(*ADD_BUTTON).click()
                self.logger.info(f"Producto '{product_name}' agregado al carrito")
                return True
        self.logger.warning(f"Producto '{product_name}' no encontrado")
        return False

    def first_product_price(self):
        return self.precio_primer_producto()

    def is_menu_visible(self):
        return self.menu_visible()