from src.domain.interfaces.login_page_port import LoginPagePort


class VerifySuccessfulLoginUseCase:
    """
    Caso de uso encargado de verificar que el login fue exitoso.

    Este caso de uso obtiene información de la página
    para que luego los Steps realicen los asserts.
    """

    def __init__(self, login_page: LoginPagePort):
        """
        Constructor del caso de uso.

        Parameters
        ----------
        login_page : LoginPagePort
            Interfaz de la página de login.
        """

        # guardamos la referencia a la página
        self.login_page = login_page

    def execute(self) -> dict:
        """
        Obtiene el estado actual del login.

        Returns
        -------
        dict
            Diccionario con información del resultado del login.
        """

        # construimos un diccionario con los resultados
        return {

            # indica si el mensaje de éxito está visible
            "success_message_visible": self.login_page.is_success_message_visible(),

            # indica si el botón logout está visible
            "logout_button_visible": self.login_page.is_logout_button_visible(),

            # obtiene el texto del mensaje de éxito
            "success_message_text": self.login_page.get_success_message(),
        }