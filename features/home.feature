Feature: Navegación al Home luego del login

  @home
  Scenario: El usuario inicia sesión y accede al Home correctamente
    Given el usuario abre la pantalla de login
    And inicia sesión con credenciales válidas
    When hace click en Home
    Then visualiza el mensaje Hello en la página Home