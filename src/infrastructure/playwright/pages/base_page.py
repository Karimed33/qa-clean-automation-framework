class BasePage:
    """
    Clase base para todas las páginas del sistema.

    Esta clase encapsula acciones genéricas que se pueden realizar
    en cualquier página web utilizando Playwright.

    Su objetivo es evitar duplicar código en las Page Objects
    y centralizar operaciones comunes como:
    - navegar
    - hacer click
    - escribir en inputs
    - obtener texto
    - verificar visibilidad de elementos
    """

    def __init__(self, page):
        """
        Constructor de la clase.

        Parameters
        ----------
        page : Page
            Objeto Page de Playwright que representa
            la pestaña actual del navegador.
        """

        # guardamos la instancia de Playwright Page
        # para poder usarla en todos los métodos de la clase
        self.page = page

    def navigate(self, url: str) -> None:
        """
        Navega a una URL específica.

        Parameters
        ----------
        url : str
            Dirección web a la cual queremos navegar.
        """

        # Playwright abre la URL indicada
        self.page.goto(url)

    def click(self, selector: str) -> None:
        """
        Realiza click en un elemento de la página.

        Parameters
        ----------
        selector : str
            Selector CSS que identifica al elemento.
        """

        # page.locator busca el elemento en el DOM
        # luego ejecuta la acción click sobre él
        self.page.locator(selector).click()

    def fill(self, selector: str, value: str) -> None:
        """
        Escribe texto dentro de un input.

        Parameters
        ----------
        selector : str
            Selector del campo input.
        value : str
            Texto que se desea escribir.
        """

        # Playwright ubica el input y escribe el valor indicado
        self.page.locator(selector).fill(value)

    def get_text(self, selector: str) -> str:
        """
        Obtiene el texto visible de un elemento.

        Parameters
        ----------
        selector : str
            Selector del elemento.

        Returns
        -------
        str
            Texto contenido dentro del elemento.
        """

        # inner_text devuelve el texto visible
        return self.page.locator(selector).inner_text()

    def is_visible(self, selector: str) -> bool:
        """
        Verifica si un elemento es visible en la página.

        Parameters
        ----------
        selector : str
            Selector del elemento.

        Returns
        -------
        bool
            True si el elemento está visible.
        """

        # is_visible retorna True o False
        return self.page.locator(selector).is_visible()

    def get_current_url(self) -> str:
        """
        Obtiene la URL actual del navegador.

        Returns
        -------
        str
            URL actual.
        """

        # page.url devuelve la URL actual
        return self.page.url