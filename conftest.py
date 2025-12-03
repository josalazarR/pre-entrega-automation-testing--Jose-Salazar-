import os
import datetime
import time
import pytest
import base64
import logging
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from utils.funciones_auxiliares import get_driver
from utils.logger_setup import LoggerSetup

# Configurar logger global para pytest
test_logger = LoggerSetup.setup_logger("pytest", level=logging.DEBUG)


@pytest.fixture(scope="function")
def driver():
    """Fixture que proporciona un driver Chrome limpio para cada prueba."""
    test_logger.info(f"Configurando WebDriver Chrome")
    driver = get_driver()
    test_logger.debug(f"Driver Chrome inicializado correctamente")
    yield driver    
    time.sleep(1)
    test_logger.debug(f"Cerrando WebDriver Chrome")
    driver.quit()


def encode_image_to_base64(image_path):
    """Convierte una imagen a base64 para embeber en HTML."""
    try:
        with open(image_path, "rb") as image_file:
            return base64.b64encode(image_file.read()).decode()
    except Exception as e:
        print(f"Error encoding image: {e}")
        return None


@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    """
    Hook para registrar resultado de pruebas y tomar captura automática en fallos.
    """
    outcome = yield
    rep = outcome.get_result()

    # Registrar inicio de fase
    if rep.when == "setup":
        test_logger.info(f"[SETUP] {item.name}")
    elif rep.when == "call":
        test_logger.info(f"[EJECUTANDO] {item.name}")
    elif rep.when == "teardown":
        test_logger.info(f"[TEARDOWN] {item.name}")

    # Registrar resultado de la prueba
    if rep.when == "call":
        if rep.passed:
            test_logger.info(f"[PASÓ] {item.name}")
        elif rep.failed:
            test_logger.error(f"[FALLÓ] {item.name}")
            
            # Captura automática en fallo
            driver = item.funcargs.get("driver")
            if driver is None:
                return

            ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            test_name = item.name
            folder = os.path.join(os.getcwd(), "screenshots")
            os.makedirs(folder, exist_ok=True)
            filename = f"{test_name}_{ts}.png"
            path = os.path.join(folder, filename)
            
            try:
                driver.save_screenshot(path)
                test_logger.warning(f"Screenshot guardada: {path}")
                
                # Embeber en reporte HTML
                if hasattr(rep, "extra"):
                    rep.extra = rep.extra if rep.extra is not None else []
                else:
                    rep.extra = []
                
                img_base64 = encode_image_to_base64(path)
                if img_base64:
                    html_image = f"""
                    <div style="margin: 15px 0; padding: 10px; background: #f5f5f5; border-left: 4px solid #d32f2f; border-radius: 3px;">
                        <h4 style="margin: 0 0 10px 0; color: #d32f2f;">📸 Screenshot en Fallo</h4>
                        <img src="data:image/png;base64,{img_base64}" 
                             style="max-width: 800px; max-height: 600px; border: 2px solid #ccc; border-radius: 5px; display: block;">
                        <p style="margin: 8px 0 0 0; font-size: 12px; color: #666;">
                            <strong>Archivo:</strong> {filename}
                        </p>
                    </div>
                    """
                    rep.extra.append(pytest.Item.from_parent(item, name="screenshot"))
                    rep.extra[-1]._content = html_image
                    
            except Exception as e:
                test_logger.error(f"No se pudo guardar screenshot: {e}", exc_info=True)


