"""
Test cases para JSONPlaceholder API - Endpoint /posts
Cubre métodos HTTP: GET, POST, DELETE
"""
import pytest
from tests_api.api_client import APIClient


class TestPostsEndpoints:
    """Suite de pruebas para el endpoint /posts de JSONPlaceholder."""
    
    @pytest.fixture
    def api_client(self):
        """Proporciona un cliente API para las pruebas."""
        client = APIClient()
        yield client
        client.close()
    
    def test_get_all_posts(self, api_client):
        """
        Test 1: GET - Obtener todos los posts.
        Valida que la solicitud sea exitosa y devuelva una lista de posts.
        """
        # Ejecutar
        response = api_client.get("/posts")
        
        # Validar
        assert response.status_code == 200, f"Se esperaba 200, se obtuvo {response.status_code}"
        
        posts = response.json()
        assert isinstance(posts, list), "La respuesta debe ser una lista"
        assert len(posts) > 0, "La lista de posts no debe estar vacía"
        
        # Validar estructura del primer post
        first_post = posts[0]
        assert "userId" in first_post, "El post debe tener 'userId'"
        assert "id" in first_post, "El post debe tener 'id'"
        assert "title" in first_post, "El post debe tener 'title'"
        assert "body" in first_post, "El post debe tener 'body'"
        
        print(f"✓ Se obtuvieron {len(posts)} posts correctamente")
    
    def test_get_single_post(self, api_client):
        """
        Test 2: GET - Obtener un post específico por ID.
        Valida que la solicitud retorne el post correcto.
        """
        # Ejecutar
        post_id = 1
        response = api_client.get(f"/posts/{post_id}")
        
        # Validar
        assert response.status_code == 200, f"Se esperaba 200, se obtuvo {response.status_code}"
        
        post = response.json()
        assert isinstance(post, dict), "La respuesta debe ser un diccionario"
        assert post["id"] == post_id, f"El ID del post debe ser {post_id}"
        assert post["userId"] == 1, "El userId debe ser 1"
        assert len(post["title"]) > 0, "El título no debe estar vacío"
        
        print(f"✓ Post #{post_id} obtenido correctamente: {post['title'][:50]}...")
    
    def test_create_new_post(self, api_client):
        """
            Test 3: POST - Crear un nuevo post.
        Valida que se cree correctamente y se retorne con ID asignado.
        """
        # Datos del nuevo post
        new_post_data = {
            "title": "Test Post - Automation Testing",
            "body": "Este es un post de prueba creado mediante automatización.",
            "userId": 1
        }
        
        # Ejecutar
        response = api_client.post("/posts", new_post_data)
        
        # Validar
        assert response.status_code == 201, f"Se esperaba 201, se obtuvo {response.status_code}"
        
        created_post = response.json()
        assert "id" in created_post, "La respuesta debe contener un 'id'"
        assert created_post["title"] == new_post_data["title"], "El título debe coincidir"
        assert created_post["body"] == new_post_data["body"], "El body debe coincidir"
        assert created_post["userId"] == new_post_data["userId"], "El userId debe coincidir"
        
        created_id = created_post["id"]
        print(f"✓ Post creado exitosamente con ID: {created_id}")
    
    def test_delete_post(self, api_client):
        """
        Test 4: DELETE - Eliminar un post existente.
        Valida que la solicitud de eliminación sea exitosa.
        """
        # Eliminar un post existente
        post_id = 5
        response = api_client.delete(f"/posts/{post_id}")
        
        # Validar
        assert response.status_code == 200, f"Se esperaba 200, se obtuvo {response.status_code}"
        
        # En JSONPlaceholder, la respuesta es un objeto vacío {} tras DELETE
        deleted_post = response.json()
        assert isinstance(deleted_post, dict), "La respuesta debe ser un diccionario"
        
        print(f"✓ Post #{post_id} eliminado correctamente")
    
    def test_get_posts_by_user_id(self, api_client):
        """
        Test 5: GET con parámetros - Obtener posts de un usuario específico.
        Valida que el filtro por userId funcione correctamente.
        """
        # Obtener posts del usuario 1
        user_id = 1
        response = api_client.get("/posts", params={"userId": user_id})
        
        # Validar
        assert response.status_code == 200, f"Se esperaba 200, se obtuvo {response.status_code}"
        
        posts = response.json()
        assert isinstance(posts, list), "La respuesta debe ser una lista"
        assert len(posts) > 0, "Debe haber al menos un post para el usuario"
        
        # Verificar que todos los posts pertenecen al usuario solicitado
        for post in posts:
            assert post["userId"] == user_id, f"El post debe pertenecer al usuario {user_id}"
        
        print(f"✓ Se obtuvieron {len(posts)} posts del usuario {user_id}")
