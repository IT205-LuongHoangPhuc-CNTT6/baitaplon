from abc import ABC, abstractmethod

class BaseEntity(ABC):
    @abstractmethod
    def show_info(self):
        pass

class Book(BaseEntity):
    def __init__(self, book_id, title, author, quantity):
        self.id = book_id
        self.title = title
        self.author = author
        self.__quantity = quantity

    def get_quantity(self):
        return self.__quantity

    def set_quantity(self, quantity):
        if quantity < 0:
            raise Exception("Số lượng âm")
        self.__quantity = quantity

    def show_info(self):
        return f"{self.id} | {self.title} | {self.author} | {self.__quantity}"