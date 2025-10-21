El proyecto de automatización de pruebas utiliza Selenium web driver para interactuar y efectuar pruebas en la página web SauceDemo. El archivo principal `Test_SauceDemo.py` contiene la lógica de prueba, mientras que `funciones_auxiliares.py` se reserva para funciones que puedan ser reutilizadas en múltiples pruebas.

Las tecnologías utilizasdas en este proyecto incluyen Python, Selenium web driver, pytest, GIT y GitHub.

las dependencias utilizadas en este proyecto son:
- selenium
- pytest
- webdriver-manager
- pytest-html (opcional, para reportes en HTML)

Para instalar las dependencias, puedes usar el siguiente comando pip:
pip install pytest
pip install selenium
pip install -U pytest (para acutalizar pytest)
pip install pytest-html
pip install webdriver-manager

Las pruebas se ejecutan utilizando pytest utilizando los siguientes comandos:
pytest -v
pytest --html=report.html (para generar un reporte en HTML)


