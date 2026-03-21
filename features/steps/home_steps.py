from behave import when, then


@when('hace click en Home')
def step_click_home(context):
    context.click_home_use_case.execute()


@then('visualiza el mensaje Hello en la página Home')
def step_verify_hello(context):
    result = context.verify_home_message_use_case.execute()

    assert result["hello_visible"], "No se visualiza el mensaje Hello en la página."
    assert "Hello" in result["hello_text"], (
        f"Se esperaba encontrar 'Hello' pero se obtuvo: {result['hello_text']}"
    )