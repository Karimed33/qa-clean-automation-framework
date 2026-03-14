from playwright.sync_api import sync_playwright
from src.infrastructure.config.settings import Settings


class BrowserManager:
    """
    Clase responsable de gestionar el ciclo de vida del navegador.

    Esta clase se encarga de:
    - iniciar Playwright
    - abrir el navegador
    - crear una nueva página
    - cerrar todos los recursos al finalizar el test
    """

    def __init__(self):
        """
        Constructor de la clase.

        Inicializa las variables que representarán
        las instancias de Playwright, el navegador
        y la página.
        """

        # instancia principal de Playwright
        self.playwright = None

        # instancia del navegador
        self.browser = None

        # instancia de la pestaña del navegador
        self.page = None

    def start(self):
        """
        Inicia Playwright y abre una nueva página del navegador.

        Returns
        -------
        Page
            Retorna el objeto Page de Playwright
            que representa la pestaña activa del navegador.
        """

        # inicia el motor de Playwright
        self.playwright = sync_playwright().start()

        # abre el navegador Chromium usando la configuración definida
        self.browser = self.playwright.chromium.launch(headless=Settings.HEADLESS)

        # crea una nueva pestaña del navegador
        self.page = self.browser.new_page()

        # retorna la página para que pueda ser utilizada por los tests
        return self.page

    def stop(self):
        """
        Cierra todos los recursos del navegador.

        Este método se ejecuta al finalizar cada escenario
        para evitar dejar procesos abiertos.
        """

        # si existe una página abierta la cerramos
        if self.page:
            self.page.close()

        # si el navegador está abierto lo cerramos
        if self.browser:
            self.browser.close()

        # finalmente detenemos Playwright
        if self.playwright:
            self.playwright.stop()