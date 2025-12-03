import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from selenium.webdriver.common.by import By

class TestInventario:
    """Casos de prueba para la página de inventario/catálogo."""
    
    def test_02_inventario_productos_visibles(self, driver):
        """Test 2: Validar que el catálogo muestra 6 productos."""
        login = LoginPage(driver)
        login.open()
        login.login("standard_user", "secret_sauce")
        inv = InventoryPage(driver)

        # Esperar a que se carguen todos los productos
        productos = inv.list_products()
        
        # Validar que hay exactamente 6 productos
        assert len(productos) == 6, f"Se esperaban 6 productos, se encontraron {len(productos)}"
        
        # Validar que el encabezado "Products" está presente
        titulo = inv.get_title()
        assert "Products" in titulo
        
        driver.save_screenshot("screenshots/02_inventario_productos.png")
    
    
    def test_04_precio_primer_producto(self, driver):
        """Test 4: Validar que el primer producto tiene el precio correcto ($29.99)."""
        login = LoginPage(driver)
        login.open()
        login.login("standard_user", "secret_sauce")
        inv = InventoryPage(driver)
        precio = inv.first_product_price()
        
        # Validar que el precio es $29.99
        assert "$29.99" in precio, f"Precio inesperado: {precio}"
        
        driver.save_screenshot("screenshots/04_precio_producto.png")