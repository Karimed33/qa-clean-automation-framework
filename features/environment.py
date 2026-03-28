import allure

from src.application.use_cases.click_home_use_case import ClickHomeUseCase
from src.application.use_cases.verify_home_message_use_case import VerifyHomeMessageUseCase
from src.infrastructure.playwright.browser.browser_manager import BrowserManager
from src.infrastructure.playwright.pages.home_page import HomePage
from src.infrastructure.playwright.pages.login_page import LoginPage
from src.application.use_cases.open_login_page_use_case import OpenLoginPageUseCase
from src.application.use_cases.login_with_credentials_use_case import LoginWithCredentialsUseCase
from src.application.use_cases.verify_successful_login_use_case import VerifySuccessfulLoginUseCase


def before_all(context):
    print("🔵 Inicio de ejecución")


def before_scenario(context, scenario):
    print(f"🚀 Ejecutando escenario: {scenario.name}")

    context.browser_manager = BrowserManager()
    page = context.browser_manager.start()
    context.page = page

    login_page = LoginPage(page)
    home_page = HomePage(page)

    context.open_login_page_use_case = OpenLoginPageUseCase(login_page)
    context.login_with_credentials_use_case = LoginWithCredentialsUseCase(login_page)
    context.verify_successful_login_use_case = VerifySuccessfulLoginUseCase(login_page)

    context.click_home_use_case = ClickHomeUseCase(home_page)
    context.verify_home_message_use_case = VerifyHomeMessageUseCase(home_page)


def after_step(context, step):
    if step.status == "failed":
        try:
            if hasattr(context, "page"):
                screenshot_bytes = context.page.screenshot(full_page=True)
                screenshot_name = f"{step.name.replace(' ', '_')}_FAILED.png"
                allure.attach(
                    screenshot_bytes,
                    name=screenshot_name,
                    attachment_type=allure.attachment_type.PNG
                )
                print(f"🔴📸 Paso fallido: {step.name} — captura adjunta")
        except Exception as e:
            print(f"⚠️ Error al capturar pantalla en fallo de paso: {e}")

    elif step.status == "passed":
        print(f"🟢 Paso OK: {step.name}")


def after_scenario(context, scenario):
    try:
        if scenario.status == "passed":
            if hasattr(context, "page"):
                screenshot_bytes = context.page.screenshot(full_page=True)
                screenshot_name = f"{scenario.name.replace(' ', '_')}_PASSED.png"
                allure.attach(
                    screenshot_bytes,
                    name=screenshot_name,
                    attachment_type=allure.attachment_type.PNG
                )

            allure.attach(
                f"Escenario OK: {scenario.name}",
                name="Resultado final",
                attachment_type=allure.attachment_type.TEXT
            )

    except Exception as e:
        print(f"⚠️ Error captura final: {e}")

    finally:
        context.browser_manager.stop()
        print(f"🧪 Fin de escenario: {scenario.name}")