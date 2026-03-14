from src.domain.interfaces.login_page_port import LoginPagePort


class OpenLoginPageUseCase:
    """
    Caso de uso encargado de abrir la página de login.

    Este caso de uso pertenece a la capa Application
    y representa una acción del usuario dentro del sistema.
    """

    def __init__(self, login_page: LoginPagePort):
        """
        Constructor del caso de uso.

        Parameters
        ----------
        login_page : LoginPagePort
            Interfaz que define las operaciones disponibles
            para interactuar con la página de login.
        """

        # guardamos la implementación concreta de la página
        self.login_page = login_page

    def execute(self) -> None:
        """
        Ejecuta la acción de abrir la página de login.
        """

        # invoca el método open definido en la interfaz
        self.login_page.open()