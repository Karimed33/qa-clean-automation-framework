from src.domain.interfaces.home_page_port import HomePagePort


class VerifyHomeMessageUseCase:
    def __init__(self, home_page: HomePagePort):
        self.home_page = home_page

    def execute(self) -> dict:
        return {
            "hello_visible": self.home_page.is_hello_message_visible(),
            "hello_text": self.home_page.get_hello_message()
        }