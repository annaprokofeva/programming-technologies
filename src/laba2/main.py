from abc import ABC, abstractmethod


class GameObject:
    def __init__(self, id, name, x, y):
        self._id = id
        self._name = name
        self._x = x
        self._y = y

    def getId(self):
        return self._id

    def getName(self):
        return self._name

    def getX(self):
        return self._x

    def getY(self):
        return self._y


class Unit(GameObject):
    def __init__(self, id, name, x, y, hp):
        super().__init__(id, name, x, y)
        self._hp = max(0, hp)

    def isAlive(self):
        return self._hp > 0

    def getHp(self):
        return self._hp

    def receiveDamage(self, damage):
        self._hp = max(0, self._hp - max(0, damage))


class Attacker(ABC):
    @abstractmethod
    def attack(self, unit):
        pass


class Moveable(ABC):
    @abstractmethod
    def move(self, x, y):
        pass


class Archer(Unit, Attacker, Moveable):
    def attack(self, unit):
        if self.isAlive():
            unit.receiveDamage(20)

    def move(self, x, y):
        if self.isAlive():
            self._x = x
            self._y = y


class Building(GameObject):
    def __init__(self, id, name, x, y, built):
        super().__init__(id, name, x, y)
        self._built = built

    def isBuilt(self):
        return self._built


class Fort(Building, Attacker):
    def attack(self, unit):
        if self.isBuilt():
            unit.receiveDamage(40)


class MobileHouse(Building, Moveable):
    def move(self, x, y):
        if self.isBuilt():
            self._x = x
            self._y = y


if __name__ == "__main__":
    archer = Archer(1, "Лучник", 0, 0, 100)
    enemy = Archer(2, "Противник", 5, 5, 100)
    fort = Fort(3, "Крепость", 2, 2, True)
    house = MobileHouse(4, "Дом на колесах", 1, 1, True)

    print("ID лучника:", archer.getId())
    print("Имя:", archer.getName())
    print("Здоровье противника:", enemy.getHp())

    archer.attack(enemy)
    print("После атаки лучника:", enemy.getHp())

    fort.attack(enemy)
    print("После атаки крепости:", enemy.getHp())

    fort.attack(enemy)
    print("Противник жив:", enemy.isAlive())

    archer.move(3, 4)
    print("Координаты лучника:", archer.getX(), archer.getY())

    house.move(7, 8)
    print("Координаты дома:", house.getX(), house.getY())

    print("Крепость построена:", fort.isBuilt())