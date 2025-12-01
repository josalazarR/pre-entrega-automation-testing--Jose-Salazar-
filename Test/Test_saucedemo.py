import pytest
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils.funciones_auxiliares import (
    login_saucedemo, get_driver, logout_saucedemo, add_to_cart_by_name,
    get_cart_count, go_to_cart, proceed_to_checkout, fill_checkout_info,
    continue_checkout, finish_purchase
)
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
import time


@pytest.fixture
def driver():
    """Fixture que proporciona un driver Chrome limpio para cada prueba."""
    driver = get_driver()
    yield driver
    driver.quit()


class TestLogin:
    """Casos de prueba para autenticación."""
    
    def test_01_login_exitoso(self, driver):
        """Test 1: Validar login exitoso con credenciales válidas."""
        login_saucedemo(driver)
        
        # Verificar que se alcanzó la página de inventario
        assert driver.current_url == "https://www.saucedemo.com/inventory.html"
        
        # Verificar que el logo de la aplicación está visible
        logo = driver.find_element(By.CLASS_NAME, "app_logo")
        assert logo.is_displayed()
        assert logo.text == "Swag Labs"
        
        driver.save_screenshot("01_login_exitoso.png")

    def test_login_invalido(self, driver):
    #Login con credenciales inválidas muestra mensaje de error y no permite entrar."""
    # Ir a la página de login
        driver.get("https://www.saucedemo.com/")
        wait = WebDriverWait(driver, 10)

    # Enviar credenciales inválidas
        wait.until(EC.visibility_of_element_located((By.NAME, "user-name"))).send_keys("usuario_invalido")
        driver.find_element(By.NAME, "password").send_keys("contrasena_incorrecta")
        driver.find_element(By.ID, "login-button").click()

    # Esperar y verificar que aparece el contenedor de error
        error_el = wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, "[data-test='error']")))
        assert error_el.is_displayed(), "No se mostró el mensaje de error esperado"
    # Validar parte del texto (sea permisivo a pequeñas variaciones)
        assert "Epic sadface" in error_el.text or "do not match" in error_el.text

    # Verificar que seguimos en la página de login (URL no cambió)
        assert driver.current_url == "https://www.saucedemo.com/", "Se navegó fuera de la página de login con credenciales inválidas"

    # Captura para debugging
        driver.save_screenshot("login_invalido.png")


class TestInventario:
    """Casos de prueba para la página de inventario/catálogo."""
    
    def test_02_inventario_productos_visibles(self, driver):
        """Test 2: Validar que el catálogo muestra 6 productos."""
        login_saucedemo(driver)
        wait = WebDriverWait(driver, 10)
        
        # Esperar a que se carguen todos los productos
        productos = wait.until(
            EC.presence_of_all_elements_located((By.CLASS_NAME, "inventory_item"))
        )
        
        # Validar que hay exactamente 6 productos
        assert len(productos) == 6, f"Se esperaban 6 productos, se encontraron {len(productos)}"
        
        # Validar que el encabezado "Products" está presente
        titulo = driver.find_element(By.CLASS_NAME, "title")
        assert "Products" in titulo.text
        
        driver.save_screenshot("02_inventario_productos.png")
    
    
    def test_04_precio_primer_producto(self, driver):
        """Test 4: Validar que el primer producto tiene el precio correcto ($29.99)."""
        login_saucedemo(driver)
        wait = WebDriverWait(driver, 10)
        
        # Esperar a los productos
        productos = wait.until(
            EC.presence_of_all_elements_located((By.CLASS_NAME, "inventory_item"))
        )
        
        # Obtener el precio del primer producto
        precio = productos[0].find_element(By.CLASS_NAME, "inventory_item_price").text.strip()
        
        # Validar que el precio es $29.99
        assert "$29.99" in precio, f"Precio inesperado: {precio}"
        
        driver.save_screenshot("04_precio_producto.png")


class TestCarrito:
    """Casos de prueba para el carrito de compras."""
    
    def test_05_agregar_producto_carrito(self, driver):
        """Test 5: Validar que se puede agregar un producto al carrito."""
        login_saucedemo(driver)
        wait = WebDriverWait(driver, 10)
        
        # Esperar a los productos
        wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "inventory_item")))
        
        # Agregar el primer producto (Sauce Labs Backpack) al carrito
        add_to_cart_by_name(driver, "Sauce Labs Backpack")
        
        # Validar que el contador del carrito muestra 1 item
        cart_count = get_cart_count(driver)
        assert cart_count == 1, f"Se esperaba 1 item en el carrito, se encontraron {cart_count}"
        
        driver.save_screenshot("05_agregar_carrito.png")
    
    def test_06_ver_carrito_y_validar_producto(self, driver):
        """Test 6: Validar que el producto agregado aparece en el carrito."""
        login_saucedemo(driver)
        wait = WebDriverWait(driver, 10)
        
        # Esperar a los productos
        wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "inventory_item")))
        
        # Agregar producto al carrito
        add_to_cart_by_name(driver, "Test.allTheThings() T-Shirt (Red)")
        
        # Ir al carrito
        go_to_cart(driver)
        
        # Validar que estamos en la página del carrito
        assert "https://www.saucedemo.com/cart.html" in driver.current_url
        
        # Validar que el producto está en el carrito
        items_carrito = driver.find_elements(By.CLASS_NAME, "cart_item")
        assert len(items_carrito) == 1, f"Se esperaba 1 item en el carrito, se encontraron {len(items_carrito)}"
        
        driver.save_screenshot("06_carrito_view.png")


class TestCheckout:
    """Casos de prueba para el flujo de checkout."""
    
    def test_07_checkout_completo(self, driver):
        """Test 7: Validar flujo completo de checkout (agregar, pagar, confirmar)."""
        login_saucedemo(driver)
        wait = WebDriverWait(driver, 10)
        
        # Esperar a los productos y agregar uno
        wait.until(EC.presence_of_all_elements_located((By.CLASS_NAME, "inventory_item")))
        add_to_cart_by_name(driver, "Sauce Labs Bike Light")
        
        # Ir al carrito
        go_to_cart(driver)
        assert "cart.html" in driver.current_url
        
        # Proceder al checkout
        proceed_to_checkout(driver)
        assert "checkout-step-one" in driver.current_url
        
        # Rellenar información de envío
        fill_checkout_info(driver, "Jose", "Salazar", "12345")
        
        # Continuar al resumen
        continue_checkout(driver)
        assert "checkout-step-two" in driver.current_url
        
        # Validar que el total está visible
        total_label = wait.until(
            EC.visibility_of_element_located((By.CLASS_NAME, "summary_total_label"))
        )
        assert total_label.is_displayed()
        
        # Completar la compra
        finish_purchase(driver)
        assert "checkout-complete" in driver.current_url
        
        # Validar mensaje de confirmación
        confirmation = driver.find_element(By.CLASS_NAME, "complete-header")
        assert "Thank you" in confirmation.text
        
        driver.save_screenshot("07_checkout_completo.png")
  