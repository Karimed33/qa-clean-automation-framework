@home
Feature: Navegación al Home luego del login

  Scenario: El usuario inicia sesión y accede al Home correctamente
    Given el usuario abre la pantalla de login
    When inicia sesión con credenciales válidas
    And hace click en Home
    Then visualiza el mensaje Hello en la página Home