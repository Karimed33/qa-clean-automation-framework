from abc import ABC, abstractmethod


class HomePagePort(ABC):

    @abstractmethod
    def click_home(self) -> None:
        pass

    @abstractmethod
    def is_hello_message_visible(self) -> bool:
        pass

    @abstractmethod
    def get_hello_message(self) -> str:
        pass