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

        self.page = page

        # locators login
        self.username_input = page.locator("#username")
        self.password_input = page.locator("#password")
        self.submit_button = page.locator("#submit")

        # locators resultado login
        self.success_message = page.locator(".post-title")
        self.logout_button = page.get_by_role("link", name="Log out")

    def open(self) -> None:
        """
        Abre la página de login.
        """
        self.page.goto(Settings.BASE_URL)

    def login(self, credentials: Credentials) -> None:
        """
        Realiza el login utilizando credenciales.
        """
        self.username_input.fill(credentials.username)
        self.password_input.fill(credentials.password)
        self.submit_button.click()

    def is_success_message_visible(self) -> bool:
        """
        Verifica si el mensaje de login exitoso es visible.
        """
        try:
            self.success_message.wait_for(state="visible", timeout=5000)
            return True
        except:
            return False

    def get_success_message(self) -> str:
        """
        Obtiene el texto del mensaje de login exitoso.
        """
        return self.success_message.inner_text().strip()

    def is_logout_button_visible(self) -> bool:
        """
        Verifica si el botón de logout está visible.
        """
        return self.logout_button.is_visible()