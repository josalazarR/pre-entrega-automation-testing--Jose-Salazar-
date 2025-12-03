import pytest
from selenium.webdriver.chrome.webdriver import WebDriver
from pages.login_page import LoginPage
from pages.cart_page import CartPage  
from pages.inventory_page import InventoryPage
from pages.checkout_page import CheckoutPage
from selenium.webdriver.common.by import By

class TestCheckoutPage:
    """Casos de prueba para la página de checkout."""
    
    def test_07_proceso_checkout_completo(self, driver: WebDriver):
        """Test 7: Validar el proceso completo de checkout."""
        login = LoginPage(driver)
        login.open()
        login.login("standard_user", "secret_sauce")
        inv = InventoryPage(driver)

        # Usar un producto conocido y estable para evitar fallos por nombres
        inv.add_to_cart_by_name("Sauce Labs Backpack")

        cart = CartPage(driver)
        cart.ir_al_carrito()
        cart.click_checkout()

        checkout = CheckoutPage(driver)
        checkout.fill_info("Juan", "Perez", "P12345")
        checkout.continue_()
        assert "https://www.saucedemo.com/checkout-step-two.html" in driver.current_url

        # Validar que el total/resumen está visible
        assert checkout.total_visible(), "El total de resumen no está visible"

        # Finalizar pedido
        checkout.finish()
        
        # Validar que llegamos a la página de confirmación
        assert "https://www.saucedemo.com/checkout-complete.html" in driver.current_url
        
        driver.save_screenshot("screenshots/07_checkout_completo.png")