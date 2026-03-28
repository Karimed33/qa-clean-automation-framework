Feature: Login

  Como usuario registrado
  Quiero iniciar sesión en la aplicación
  Para poder acceder al pagina
  @all
  Scenario: Login exitoso con credenciales válidas
     Given el usuario abre la pantalla de login
     When inicia sesión con credenciales válidas
     Then el acceso se realiza correctamente
