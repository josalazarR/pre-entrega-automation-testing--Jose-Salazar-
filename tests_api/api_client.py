"""
APIClient - Encapsulates API interactions following POM principles.
Similar to Page Objects but for API endpoints.
"""
import requests
from typing import Dict, Any, Optional


class APIClient:
    """
    Cliente para interactuar con la API JSONPlaceholder.
    Encapsula lógica de requests (GET, POST, DELETE, etc).
    """
    
    def __init__(self, base_url: str = "https://jsonplaceholder.typicode.com"):
        self.base_url = base_url
        self.session = requests.Session()
        self.last_response = None
    
    def get(self, endpoint: str, params: Optional[Dict] = None) -> requests.Response:
        """
        Realiza un GET request.
        
        Args:
            endpoint: Ruta relativa (ej: '/posts/1')
            params: Parámetros de query opcionales
            
        Returns:
            requests.Response object
        """
        url = f"{self.base_url}{endpoint}"
        response = self.session.get(url, params=params)
        self.last_response = response
        return response
    
    def post(self, endpoint: str, data: Dict[str, Any]) -> requests.Response:
        """
        Realiza un POST request.
        
        Args:
            endpoint: Ruta relativa (ej: '/posts')
            data: Cuerpo del request (diccionario)
            
        Returns:
            requests.Response object
        """
        url = f"{self.base_url}{endpoint}"
        response = self.session.post(url, json=data)
        self.last_response = response
        return response
    
    def delete(self, endpoint: str) -> requests.Response:
        """
        Realiza un DELETE request.
        
        Args:
            endpoint: Ruta relativa (ej: '/posts/1')
            
        Returns:
            requests.Response object
        """
        url = f"{self.base_url}{endpoint}"
        response = self.session.delete(url)
        self.last_response = response
        return response
    
    def put(self, endpoint: str, data: Dict[str, Any]) -> requests.Response:
        """
        Realiza un PUT request.
        
        Args:
            endpoint: Ruta relativa (ej: '/posts/1')
            data: Cuerpo del request (diccionario)
            
        Returns:
            requests.Response object
        """
        url = f"{self.base_url}{endpoint}"
        response = self.session.put(url, json=data)
        self.last_response = response
        return response
    
    def close(self):
        """Cierra la sesión HTTP."""
        self.session.close()
