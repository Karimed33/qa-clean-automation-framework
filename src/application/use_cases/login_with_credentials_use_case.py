from src.domain.interfaces.login_page_port import LoginPagePort
from src.domain.models.credentials import Credentials


class LoginWithCredentialsUseCase:
    """
    Caso de uso encargado de realizar el login.

    Representa la acción del usuario
    "iniciar sesión en el sistema".
    """

    def __init__(self, login_page: LoginPagePort):
        """
        Constructor del caso de uso.

        Parameters
        ----------
        login_page : LoginPagePort
            Interfaz de la página de login.
        """

        # guardamos la implementación de la página
        self.login_page = login_page

    def execute(self, credentials: Credentials) -> None:
        """
        Ejecuta el proceso de login.

        Parameters
        ----------
        credentials : Credentials
            Objeto que contiene usuario y contraseña.
        """

        # delegamos la acción a la página de login
        self.login_page.login(credentials)