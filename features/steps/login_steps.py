from behave import given, when, then
from src.infrastructure.config.test_data import TestData


@given("el usuario abre la pantalla de login")
def step_open_login(context):
    context.open_login_page_use_case.execute()

@given("inicia sesión con credenciales válidas")
@when("inicia sesión con credenciales válidas")
def step_login_with_valid_credentials(context):
    context.login_with_credentials_use_case.execute(TestData.VALID_CREDENTIALS)


@then("el acceso se realiza correctamente")
def step_verify_successful_login(context):
    result = context.verify_successful_login_use_case.execute()

    assert result["success_message_visible"], \
        "No se visualiza el mensaje de login exitoso."

    assert result["logout_button_visible"], \
        "No se visualiza el botón de logout."

    assert result["success_message_text"] == "Logged In Successfully", \
        f"Se esperaba 'Logged In Successfully' pero se obtuvo '{result['success_message_text']}'."