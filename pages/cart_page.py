from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

CART_ITEMS = (By.CLASS_NAME, "cart_item")
CHECKOUT_BTN = (By.ID, "checkout")
CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
ITEMS_NAME = (By.CLASS_NAME, "inventory_item_name")
CONTINUE_sHOPPING_BTN = (By.ID, "continue-shopping")

class CartPage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def ir_al_carrito(self):
        self.driver.find_element(*CART_LINK).click()
        from pages.cart_page import CartPage
        return CartPage(self.driver)
        

    def contar_items(self):
        try:
            return len(self.driver.find_elements(*CART_ITEMS))
        except:
            return 0
        
    def obtener_nombres_items(self):
        items = self.driver.find_elements(*ITEMS_NAME)
        nombres = [item.text.strip() for item in items]
        return nombres
    
    def continuar_compras(self):
        self.driver.find_element(*CONTINUE_sHOPPING_BTN).click()
        from pages.inventory_page import InventoryPage
        return InventoryPage(self.driver)

    def click_checkout(self):
        self.wait.until(EC.element_to_be_clickable(CHECKOUT_BTN)).click()