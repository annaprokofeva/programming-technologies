# Singleton
class Settings:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance


# Factory Method 
class Car:
    def move(self):
        print("Машина едет")


class Bicycle:
    def move(self):
        print("Велосипед едет")


class TransportFactory:
    def create_transport(self):
        raise NotImplementedError

    def deliver(self):
        transport = self.create_transport()
        transport.move()


class CarFactory(TransportFactory):
    def create_transport(self):
        return Car()


class BicycleFactory(TransportFactory):
    def create_transport(self):
        return Bicycle()


# Abstract Factory 
class WindowsButton:
    def draw(self):
        print("Кнопка Windows")


class WindowsCheckbox:
    def draw(self):
        print("Флажок Windows")


class MacButton:
    def draw(self):
        print("Кнопка Mac")


class MacCheckbox:
    def draw(self):
        print("Флажок Mac")


class GUIFactory:
    def create_button(self):
        raise NotImplementedError

    def create_checkbox(self):
        raise NotImplementedError


class WindowsFactory(GUIFactory):
    def create_button(self):
        return WindowsButton()

    def create_checkbox(self):
        return WindowsCheckbox()


class MacFactory(GUIFactory):
    def create_button(self):
        return MacButton()

    def create_checkbox(self):
        return MacCheckbox()


# Builder
class Pizza:
    def __init__(self):
        self.ingredients = []

    def show(self):
        print("Пицца:", ", ".join(self.ingredients))


class PizzaBuilder:
    def __init__(self):
        self.pizza = Pizza()

    def add_cheese(self):
        self.pizza.ingredients.append("сыр")
        return self

    def add_tomatoes(self):
        self.pizza.ingredients.append("помидоры")
        return self

    def build(self):
        result = self.pizza
        self.pizza = Pizza()
        return result


# Проверка работы паттернов
if __name__ == "__main__":
    print("Singleton:")
    s1 = Settings()
    s2 = Settings()
    print(s1 is s2)

    print("\nFactory Method:")
    CarFactory().deliver()
    BicycleFactory().deliver()

    print("\nAbstract Factory:")
    for factory in (WindowsFactory(), MacFactory()):
        factory.create_button().draw()
        factory.create_checkbox().draw()

    print("\nBuilder:")
    pizza = PizzaBuilder().add_cheese().add_tomatoes().build()
    pizza.show()