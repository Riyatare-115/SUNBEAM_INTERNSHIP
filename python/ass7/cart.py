#Q17.Create a class Item with name and price.Create a class Cartthat contains multiple items.Add a method to calculate total price

class Item:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class Cart:
    def __init__(self, items):
        self.items = items

    def calculate_total(self):
        total = 0
        for item in self.items:
            total = total + item.price

        print("Total Price:", total)



i1 = Item("Book", 200)
i2 = Item("Pen", 20)
i3 = Item("Bag", 500)


c1 = Cart([i1, i2, i3])

c1.calculate_total()