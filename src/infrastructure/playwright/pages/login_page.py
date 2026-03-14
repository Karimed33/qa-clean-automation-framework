from playwright.sync_api import Page
from src.domain.interfaces.login_page_port import LoginPagePort
from src.domain.models.credentials import Credentials
from src.infrastructure.config.settings import Settings


class LoginPage(LoginPagePort):
    """
    Implementación concreta del LoginPagePort usando Playwright.

    Esta clase pertenece a la capa de infraestructura y se encarga
    de interactuar directamente con la interfaz web.
    """

    def __init__(self, page: Page):
        """
        Constructor de la página de login.

        Parameters
        ----------
        page : Page
            Instancia de Playwright Page que representa
            la pestaña del navegador.
        """

        # guardamos la instancia del navegador
        self.page = page

        # locator del input username
        self.username_input = page.locator("#username")

        # locator del input password
        self.password_input = page.locator("#password")

        # locator del botón submit
        self.submit_button = page.locator("#submit")

        # locator del mensaje de login exitoso
        self.success_message = page.locator(".post-title")

        # locator del botón logout
        self.logout_button = page.get_by_role("link", name="Log out")

    def open(self) -> None:
        """
        Abre la página de login.
        """

        # navega hacia la URL definida en Settings
        self.page.goto(Settings.BASE_URL)

    def login(self, credentials: Credentials) -> None:
        """
        Realiza el login utilizando credenciales.

        Parameters
        ----------
        credentials : Credentials
            Objeto que contiene username y password.
        """

        # escribe el username
        self.username_input.fill(credentials.username)

        # escribe el password
        self.password_input.fill(credentials.password)

        # hace click en el botón login
        self.submit_button.click()

    def is_success_message_visible(self) -> bool:
        """
        Verifica si el mensaje de login exitoso es visible.

        Returns
        -------
        bool
        """

        return self.success_message.is_visible()