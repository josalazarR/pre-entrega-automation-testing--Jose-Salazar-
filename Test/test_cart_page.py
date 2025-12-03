import pytest
from pages.login_page import LoginPage
from pages.cart_page import CartPage  
from pages.inventory_page import InventoryPage
from selenium.webdriver.common.by import By

class TestCarrito:
    """Casos de prueba para el carrito de compras."""
    
    def test_05_agregar_producto_carrito(self, driver):
        """Test 5: Validar que se puede agregar un producto al carrito."""
        login = LoginPage(driver)
        login.open()
        login.login("standard_user", "secret_sauce")
        inv = InventoryPage(driver)
        inv.add_to_cart_by_name("Sauce Labs Backpack")

        # El badge del carrito está en la UI; obtener su valor
        badges = driver.find_elements(By.CLASS_NAME, "shopping_cart_badge")
        cart_count = int(badges[0].text) if badges else 0
        assert cart_count == 1, f"Se esperaba 1 item en el carrito, se encontraron {cart_count}"
        
        driver.save_screenshot("screenshots/05_agregar_carrito.png")
    
    def test_06_ver_carrito_y_validar_producto(self, driver):
        """Test 6: Validar que el producto agregado aparece en el carrito."""
        login = LoginPage(driver)
        login.open()
        login.login("standard_user", "secret_sauce")
        inv = InventoryPage(driver)

        # Usar un producto conocido y estable para evitar fallos por nombres
        inv.add_to_cart_by_name("Sauce Labs Backpack")

        cart = CartPage(driver)
        cart.ir_al_carrito()
        # Validar que estamos en la página del carrito
        assert "https://www.saucedemo.com/cart.html" in driver.current_url

        # Validar que el producto está en el carrito
        items_carrito = cart.contar_items()
        assert items_carrito == 1, f"Se esperaba 1 item en el carrito, se encontraron {items_carrito}"
        
        driver.save_screenshot("screenshots/06_carrito_view.png")