#коли  замовляєш каву: спочатку обираєш еспресо, потім додаєш молоко, сироп і цукор, а в кінці бариста збирає з цього готовий напій
class Coffee:
    def __init__(self):
        self.parts = []

    def add_part(self, part):
        self.parts.append(part)

    def __str__(self):
        return "Кава: " + ", ".join(self.parts)


class BaristaBuilder:
    def __init__(self):
        self.reset()

    def reset(self):
        self.coffee = Coffee()

    def add_espresso(self):
        self.coffee.add_part("Еспресо")

    def add_milk(self):
        self.coffee.add_part("Молоко")

    def add_syrup(self):
        self.coffee.add_part("Сироп")

    def add_sugar(self):
        self.coffee.add_part("Цукор")

    def get_result(self):
        result = self.coffee
        self.reset()
        return result


class Director:
    def __init__(self, builder):
        self.builder = builder

    def make_simple_coffee(self):
        self.builder.reset()
        self.builder.add_espresso()

    def make_sweet_coffee(self):
        self.builder.reset()
        self.builder.add_espresso()
        self.builder.add_milk()
        self.builder.add_syrup()
        self.builder.add_sugar()

    def make_coffee_with_sugar(self):
        self.builder.reset()
        self.builder.add_espresso()
        self.builder.add_sugar()


barista = BaristaBuilder()
recept = Director(barista)

recept.make_simple_coffee()
coffee1 = barista.get_result()
print("Замовлення 1", coffee1)

recept.make_sweet_coffee()
coffee2 = barista.get_result()
print("Замовлення 2", coffee2)

recept.make_coffee_with_sugar()
coffee3 = barista.get_result()
print("Замовлення 3", coffee3)