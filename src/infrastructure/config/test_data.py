from src.domain.models.credentials import Credentials


class TestData:
    """
    Clase que contiene datos de prueba reutilizables.

    Permite centralizar valores utilizados en los tests
    para evitar hardcodearlos en múltiples lugares.
    """

    # credenciales válidas para el login
    VALID_CREDENTIALS = Credentials(
        username="student",      # usuario válido
        password="Password123"   # contraseña válida
    )