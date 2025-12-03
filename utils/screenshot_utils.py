"""
Screenshot utilities para captura de pantallas en tests.
Soporta capturas automáticas en reportes HTML y manuales.
"""
import os
import datetime


def take_screenshot(driver, test_name: str, folder: str = "screenshots") -> str:
    """
    Captura pantalla del navegador y la guarda en archivo.
    
    Args:
        driver: Selenium WebDriver
        test_name: Nombre descriptivo de la captura
        folder: Carpeta donde guardar (default: screenshots)
        
    Returns:
        Ruta del archivo guardado
        
    Example:
        screenshot_path = take_screenshot(driver, "test_login_success")
        # Guarda en: screenshots/test_login_success_20251203_143522.png
    """
    os.makedirs(folder, exist_ok=True)
    
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{test_name}_{ts}.png"
    path = os.path.join(folder, filename)
    
    try:
        driver.save_screenshot(path)
        print(f"✓ Screenshot capturada: {path}")
        return path
    except Exception as e:
        print(f"✗ Error capturando screenshot: {e}")
        return None
