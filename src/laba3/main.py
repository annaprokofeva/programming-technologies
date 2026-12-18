# Singleton
class TicketCounter:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.number = 0
        return cls._instance

    def next_ticket(self):
        self.number += 1
        return self.number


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
class ModernChair:
    def show(self):
        print("Современный стул")


class ModernTable:
    def show(self):
        print("Современный стол")


class ClassicChair:
    def show(self):
        print("Классический стул")


class ClassicTable:
    def show(self):
        print("Классический стол")


class FurnitureFactory:
    def create_chair(self):
        raise NotImplementedError

    def create_table(self):
        raise NotImplementedError


class ModernFactory(FurnitureFactory):
    def create_chair(self):
        return ModernChair()

    def create_table(self):
        return ModernTable()


class ClassicFactory(FurnitureFactory):
    def create_chair(self):
        return ClassicChair()

    def create_table(self):
        return ClassicTable()


# Builder 
class Computer:
    def __init__(self, processor, ram, storage):
        self.processor = processor
        self.ram = ram
        self.storage = storage

    def show(self):
        print(self.processor, self.ram, self.storage)


class ComputerBuilder:
    def __init__(self):
        self.processor = None
        self.ram = None
        self.storage = None

    def set_processor(self, processor):
        self.processor = processor
        return self

    def set_ram(self, ram):
        self.ram = ram
        return self

    def set_storage(self, storage):
        self.storage = storage
        return self

    def build(self):
        if not all([self.processor, self.ram, self.storage]):
            raise ValueError("Компьютер не собран")

        return Computer(self.processor, self.ram, self.storage)


# Проверка

if __name__ == "__main__":
    print("Singleton:")
    first = TicketCounter()
    second = TicketCounter()
    print(first is second)
    print(first.next_ticket())
    print(second.next_ticket())

    print("\nFactory Method:")
    CarFactory().deliver()
    BicycleFactory().deliver()

    print("\nAbstract Factory:")
    for factory in (ModernFactory(), ClassicFactory()):
        factory.create_chair().show()
        factory.create_table().show()

    print("\nBuilder:")
    computer = (ComputerBuilder()
                .set_processor("Intel Core i5")
                .set_ram("16 GB")
                .set_storage("SSD 512 GB")
                .build())
    computer.show()