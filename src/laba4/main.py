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
class Check:
    def __init__(self, next_handler=None):
        self.next_handler = next_handler

    def validate(self, order):
        raise NotImplementedError

    def handle(self, order):
        error = self.validate(order)

        if error:
            return error

        if self.next_handler:
            return self.next_handler.handle(order)

        return "Заказ принят"


class StockCheck(Check):
    def validate(self, order):
        if not order["in_stock"]:
            return "Товара нет в наличии"


class PaymentCheck(Check):
    def validate(self, order):
        if not order["paid"]:
            return "Заказ не оплачен"


class AddressCheck(Check):
    def validate(self, order):
        if not order["address"]:
            return "Адрес не указан"


# Iterator 
class ReversePhotoIterator:
    def __init__(self, photos):
        self.photos = photos
        self.index = len(photos) - 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.index < 0:
            raise StopIteration

        photo = self.photos[self.index]
        self.index -= 1
        return photo


class PhotoAlbum:
    def __init__(self, photos):
        self.photos = photos

    def __iter__(self):
        return ReversePhotoIterator(self.photos)


# Проверка

if __name__ == "__main__":
    print("Strategy:")
    Order(CardPayment()).pay(1000)
    Order(CashPayment()).pay(500)

    print("\nChain of Responsibility:")
    chain = StockCheck(PaymentCheck(AddressCheck()))

    print(chain.handle({
        "in_stock": True,
        "paid": True,
        "address": "Москва"
    }))

    print(chain.handle({
        "in_stock": True,
        "paid": False,
        "address": "Москва"
    }))

    print("\nIterator:")
    album = PhotoAlbum(["Фото 1", "Фото 2", "Фото 3"])

    for photo in album:
        print(photo)