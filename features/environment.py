from src.application.use_cases.click_home_use_case import ClickHomeUseCase
from src.application.use_cases.verify_home_message_use_case import VerifyHomeMessageUseCase
from src.infrastructure.playwright.browser.browser_manager import BrowserManager
from src.infrastructure.playwright.pages.home_page import HomePage
from src.infrastructure.playwright.pages.login_page import LoginPage
from src.application.use_cases.open_login_page_use_case import OpenLoginPageUseCase
from src.application.use_cases.login_with_credentials_use_case import LoginWithCredentialsUseCase
from src.application.use_cases.verify_successful_login_use_case import VerifySuccessfulLoginUseCase


def before_scenario(context, scenario):
    context.browser_manager = BrowserManager()
    page = context.browser_manager.start()

    login_page = LoginPage(page)
    home_page = HomePage(page)

    context.open_login_page_use_case = OpenLoginPageUseCase(login_page)
    context.login_with_credentials_use_case = LoginWithCredentialsUseCase(login_page)
    context.verify_successful_login_use_case = VerifySuccessfulLoginUseCase(login_page)

    context.click_home_use_case = ClickHomeUseCase(home_page)
    context.verify_home_message_use_case = VerifyHomeMessageUseCase(home_page)


def after_scenario(context, scenario):
    context.browser_manager.stop()