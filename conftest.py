import datetime
import time
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from utils.funciones_auxiliares import get_driver




@pytest.fixture(scope="function")
def driver():
    """Fixture que proporciona un driver Chrome limpio para cada prueba."""
    driver = get_driver()
    yield driver    
    time.sleep(1)
    driver.quit()



@pytest.hookimpl(hookwrapper=True, tryfirst=True)
def pytest_runtest_makereport(item, call):
    """Hook para tomar captura automática cuando una prueba falle.

    Guarda la captura en `screenshots/{testname}_{YYYYmmdd_HHMMSS}.png`.
    """
    outcome = yield
    rep = outcome.get_result()

    # Solo cuando la fase 'call' ha terminado (la ejecución de la prueba)
    if rep.when == "call" and rep.failed:
        # Intentar obtener el fixture 'driver' de la prueba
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
            # Mostrar la ruta en la salida de pytest para facilitar diagnóstico
            print(f"\n[pytest] Screenshot saved: {path}")
        except Exception as e:
            print(f"\n[pytest] Failed to save screenshot: {e}")


