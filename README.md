El proyecto de automatización de pruebas utiliza Selenium para interactuar con la aplicación web SauceDemo. El archivo principal `Test_PE.py` contiene la lógica de prueba, mientras que `funciones_auxiliares.py` se reserva para funciones que puedan ser reutilizadas en múltiples pruebas.
Las tecnologías utilizasdas en este proyecto incluyen Python, Selenium, pytest y GitHub.
Instrucciones de instalación y ejecución:
1. Clonar el repositorio:
   ```bash
   git clone <URL_DEL_REPOSITORIO>
   cd <NOMBRE_DEL_REPOSITORIO>
   ```
2. Crear un entorno virtual (opcional pero recomendado):
   ```bash
   python -m venv venv
   source venv/bin/activate  # En Linux/Mac
   venv\Scripts\activate  # En Windows
   ```
3. Instalar las dependencias:
   ```bash
   pip install -r requirements.txt
   ```  
4. Ejecutar las pruebas:
   ```bash
    pytest Test_PE.py
    ```
