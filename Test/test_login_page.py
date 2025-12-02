import pytest
import sys
import os
import datetime

# Añadir la carpeta raíz del proyecto al path para importar módulos
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from pages.login_page import LoginPage
from selenium.webdriver.common.by import By

class TestLogin:
    """Casos de prueba para autenticación."""
    
    def test_01_login_exitoso(self, driver):
        """Test 1: Validar login exitoso con credenciales válidas."""
        login = LoginPage(driver)
        login.open()
        login.login("standard_user", "secret_sauce")
        
        # Verificar que se alcanzó la página de inventario
        assert driver.current_url == "https://www.saucedemo.com/inventory.html"
        
        # Verificar que el logo de la aplicación está visible
        logo = driver.find_element(By.CLASS_NAME, "app_logo")
        assert logo.is_displayed()
        assert logo.text == "Swag Labs"
        
        driver.save_screenshot("screenshots/01_login_exitoso.png")

    def test_login_invalido(self, driver):
        # Login negativo usando Page Object
        login = LoginPage(driver)
        login.open()
        login.login("usuario_invalido", "contrasena_incorrecta")

        assert login.is_error_visible(), "No se mostró el mensaje de error esperado"
        text = login.get_error_text()
        assert "Epic sadface" in text or "do not match" in text
        # Asegurar que seguimos en la página de login
        assert driver.current_url == "https://www.saucedemo.com/"

        # Guardar una captura con fecha y hora en la carpeta `screenshots/`
        ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        folder = os.path.join(os.getcwd(), "screenshots")
        os.makedirs(folder, exist_ok=True)
        path = os.path.join(folder, f"login_invalido_{ts}.png")
        driver.save_screenshot(path)