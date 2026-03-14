class Settings:
    """
    Clase de configuración global del framework.

    Centraliza variables de configuración que pueden
    ser utilizadas por diferentes componentes del sistema.
    """

    # URL base de la aplicación que será utilizada en los tests
    BASE_URL = "https://practicetestautomation.com/practice-test-login/"

    # indica si el navegador se ejecuta en modo headless
    # True  -> no se abre ventana
    # False -> se abre el navegador visible
    HEADLESS = False

    # navegador a utilizar en las pruebas
    BROWSER = "chromium"