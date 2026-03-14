from abc import ABC, abstractmethod
from src.domain.models.credentials import Credentials


class LoginPagePort(ABC):
    """
    Interfaz del dominio que define el contrato para interactuar
    con una página de login.

    Esta interfaz establece qué operaciones debe poder realizar
    cualquier implementación concreta de una página de login.

    El dominio define QUÉ se puede hacer,
    pero no CÓMO se implementa.

    De esta forma el dominio no depende de tecnologías
    específicas como Playwright o Selenium.
    """

    @abstractmethod
    def open(self) -> None:
        """
        Abre la página de login.
        """
        pass

    @abstractmethod
    def login(self, credentials: Credentials) -> None:
        """
        Realiza el proceso de login utilizando credenciales.

        Parameters
        ----------
        credentials : Credentials
            Objeto que contiene usuario y contraseña.
        """
        pass

    @abstractmethod
    def is_success_message_visible(self) -> bool:
        """
        Verifica si el mensaje de login exitoso es visible.

        Returns
        -------
        bool
        """
        pass

    @abstractmethod
    def get_success_message(self) -> str:
        """
        Obtiene el texto del mensaje de login exitoso.

        Returns
        -------
        str
        """
        pass

    @abstractmethod
    def is_logout_button_visible(self) -> bool:
        """
        Verifica si el botón de logout está visible.

        Returns
        -------
        bool
        """
        pass