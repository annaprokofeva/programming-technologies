# Strategy 
class CardPayment:
    def pay(self, amount):
        print(f"Оплата картой: {amount} руб.")


class CashPayment:
    def pay(self, amount):
        print(f"Оплата наличными: {amount} руб.")


class Order:
    def __init__(self, strategy):
        self.strategy = strategy

    def pay(self, amount):
        self.strategy.pay(amount)


# Chain of Responsibility
class Handler:
    def __init__(self, level, next_handler=None):
        self.level = level
        self.next_handler = next_handler

    def handle(self, request):
        if request == self.level:
            print(f"Запрос обработан: {self.level}")
        elif self.next_handler:
            self.next_handler.handle(request)
        else:
            print("Запрос не обработан")


# Iterator 
class BookIterator:
    def __init__(self, books):
        self.books = books
        self.index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= len(self.books):
            raise StopIteration

        book = self.books[self.index]
        self.index += 1
        return book


class Library:
    def __init__(self, books):
        self.books = books

    def __iter__(self):
        return BookIterator(self.books)


# Проверка работы паттернов
if __name__ == "__main__":
    print("Strategy:")
    Order(CardPayment()).pay(1000)
    Order(CashPayment()).pay(500)

    print("\nChain of Responsibility:")
    chain = Handler("Оператор",
                    Handler("Менеджер",
                            Handler("Директор")))

    chain.handle("Менеджер")
    chain.handle("Директор")
    chain.handle("Клиент")

    print("\nIterator:")
    library = Library(["Война и мир",
                       "Мастер и Маргарита",
                       "Преступление и наказание"])

    for book in library:
        print(book)