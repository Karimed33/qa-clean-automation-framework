from playwright.sync_api import Page
from src.domain.interfaces.home_page_port import HomePagePort


class HomePage(HomePagePort):
    def __init__(self, page: Page):
        self.page = page
        self.home_button = page.locator("#menu-item-43 a")
        self.hello_message = page.locator("text=Hello")

    def click_home(self) -> None:
        self.home_button.click()

    def is_hello_message_visible(self) -> bool:
        return self.hello_message.is_visible()

    def get_hello_message(self) -> str:
        return self.hello_message.inner_text().strip()