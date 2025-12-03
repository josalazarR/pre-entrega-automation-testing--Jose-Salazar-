import pytest
import requests


@pytest.fixture
def api_session():
    """
    Fixture que proporciona una sesión HTTP reutilizable.
    Configura la URL base y headers por defecto.
    """
    session = requests.Session()
    session.base_url = "https://jsonplaceholder.typicode.com"
    session.headers.update({
        "Content-Type": "application/json",
        "Accept": "application/json"
    })
    yield session
    session.close()


@pytest.fixture
def base_url():
    """URL base de la API JSONPlaceholder."""
    return "https://jsonplaceholder.typicode.com"
