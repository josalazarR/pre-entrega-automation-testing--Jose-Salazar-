# Suite de Pruebas UI para SauceDemo

Suite completa de pruebas de automatización para el sitio demo **SauceDemo** usando Selenium, pytest y Python.

## 📋 Casos de Prueba Implementados (7 tests)

### 1. **Test Login Exitoso**
- Valida que el usuario puede autenticarse con credenciales válidas
- Verifica que se accede correctamente a la página de inventario
- Comprueba que el logo "Swag Labs" es visible

### 2. **Test Inventario - Productos Visibles**
- Valida que se muestran exactamente 6 productos
- Verifica que el encabezado "Products" está presente

### 3. **Test Filtro de Productos**
- Valida que el selector de filtrado está visible
- Comprueba que hay opciones disponibles en el filtro

### 4. **Test Precio del Primer Producto**
- Valida que el primer producto tiene un precio de $29.99
- Extrae y verifica el texto del precio correctamente

### 5. **Test Agregar Producto al Carrito**
- Agrega un producto ("Sauce Labs Backpack") al carrito
- Valida que el contador del carrito muestra 1 item

### 6. **Test Ver Carrito y Validar Producto**
- Navega a la página del carrito
- Verifica que el producto agregado aparece en el carrito

### 7. **Test Checkout Completo (Flujo E2E)**
- Agrega un producto al carrito
- Completa toda la información de checkout
- Verifica que la compra se completó exitosamente con mensaje de confirmación

---

## 🛠️ Requisitos Previos

- **Python 3.10+** instalado
- **Chrome** navegador instalado (WebDriver se descarga automáticamente)
- Conexión a Internet

---

## 📦 Instalación

### 1. Crear entorno virtual (recomendado)
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### 2. Instalar dependencias
```powershell
pip install -r requirements.txt
```

---

## ▶️ Ejecutar Pruebas

### Ejecutar todas las pruebas
```powershell
pytest -v
```

### Ejecutar prueba específica
```powershell
pytest -v Test/Test_saucedemo.py::TestLogin::test_01_login_exitoso
```

### Ejecutar todas las pruebas de una clase
```powershell
pytest -v Test/Test_saucedemo.py::TestCheckout
```

### Generar reporte HTML
```powershell
pytest --html=report.html --self-contained-html
```

### Ejecutar con más verbosidad y capturas
```powershell
pytest -v -s Test/Test_saucedemo.py
```

---

## 📁 Estructura del Proyecto

```
pre-entrega-automation-testing-Jose-Salazar-/
├── Test/
│   └── Test_saucedemo.py          # Suite de 7 casos de prueba
├── utils/
│   └── funciones_auxiliares.py    # Funciones helper y fixtures
├── .github/
│   └── copilot-instructions.md    # Instrucciones para IA
├── requirements.txt               # Dependencias Python
└── README.md                       # Este archivo
```

---

## 🔑 Credenciales de Prueba (SauceDemo)

```
Usuario: standard_user
Contraseña: secret_sauce
```

---

## 📊 Funciones Helper Disponibles

- `get_driver()` - Crea driver Chrome configurado
- `login_saucedemo(driver)` - Realiza login automático
- `logout_saucedemo(driver)` - Realiza logout
- `add_to_cart_by_name(driver, product_name)` - Agrega producto por nombre
- `get_cart_count(driver)` - Obtiene cantidad de items en carrito
- `go_to_cart(driver)` - Navega a página del carrito
- `proceed_to_checkout(driver)` - Avanza a checkout
- `fill_checkout_info(driver, first, last, postal)` - Completa info de envío
- `continue_checkout(driver)` - Continúa al resumen
- `finish_purchase(driver)` - Finaliza la compra

---

## 🎯 Técnicas de Testing Utilizadas

- ✅ **Explicit Waits** - WebDriverWait con Expected Conditions
- ✅ **Page Object Pattern** - Funciones helper reutilizables
- ✅ **Fixtures** - Setup/teardown automático por pytest
- ✅ **Assertions robustas** - Mensajes claros en fallos
- ✅ **Screenshots** - Capturas para debugging
- ✅ **E2E Testing** - Flujo completo de compra

---

## 🐛 Troubleshooting

### Error: "ChromeDriver no encontrado"
WebDriver Manager lo descarga automáticamente. Si falla, asegúrate de tener conexión a Internet.

### Error: "Elemento no encontrado"
Las pruebas usan `WebDriverWait` con timeouts. Si falla, puede ser que:
- La página tarda en cargar (aumenta timeout en wait)
- El selector CSS/ID cambió en SauceDemo
- El navegador no está maximizado

### Error: "Puerto en uso"
Si Chrome/ChromeDriver están activos, ciérralos y reintenta.

---

## 📝 Notas Importantes

- Cada prueba es **independiente** (crea su propio driver)
- Se generan **screenshots automáticos** en cada test
- El fixture `driver()` usa `scope="function"` (nuevo driver por test)
- Se usan **esperas explícitas** para evitar flakiness

---

## 📋 Sistema de Logging Automatizado

Se ha implementado un **sistema de logging completo** que registra automáticamente todos los pasos clave durante la ejecución:

### Características
- ✅ **Logging automático** en Page Objects con decorador `@log_step()`
- ✅ **Logs en archivo y consola** simultáneamente
- ✅ **Rotación automática** de archivos (10 MB máximo)
- ✅ **Niveles**: DEBUG, INFO, WARNING, ERROR
- ✅ **Trazabilidad completa** con timestamps y líneas de código

### Archivos de Logging
```
logs/
└── test_execution_20251203.log  # Se crea automáticamente cada día
```

### Uso en Page Objects
```python
from utils.logger_setup import LoggerSetup
from utils.log_decorators import log_step

class LoginPage:
    def __init__(self, driver):
        self.logger = LoggerSetup.setup_logger(__name__)
    
    @log_step()
    def login(self, username, password):
        self.logger.info(f"Ingresando usuario: {username}")
        # ... código ...
```

### Ejemplo de Salida en Logs
```
2025-12-03 11:42:53 - pytest - INFO - [driver:20] - Configurando WebDriver Chrome
2025-12-03 11:42:58 - utils.log_decorators - INFO - [wrapper:26] - Iniciando: LoginPage.login('standard_user', 'secret_sauce')
2025-12-03 11:42:58 - pages.login_page - INFO - [login:28] - Iniciando login con usuario: standard_user
2025-12-03 11:42:59 - pytest - INFO - [pytest_runtest_makereport:58] - [PASÓ] test_01_login_exitoso
```

**Ver más detalles:** `LOGGING_GUIDE.md` y `LOGGING_IMPLEMENTATION.md`

---

- [ ] Integración con CI/CD (GitHub Actions)
- [ ] Reportes más detallados
- [ ] Pruebas con múltiples navegadores
- [ ] Data-driven testing (pytest parametrize)
- [ ] Pruebas de performance

---

**Autor:** Jose Salazar  
**Última actualización:** Noviembre 2025



