from src.domain.interfaces.home_page_port import HomePagePort


class ClickHomeUseCase:
    def __init__(self, home_page: HomePagePort):
        self.home_page = home_page

    def execute(self) -> None:
        self.home_page.click_home()