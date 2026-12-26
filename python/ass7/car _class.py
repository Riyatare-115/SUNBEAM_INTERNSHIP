#Q2.Create a class Car with attributes: brand and model.Add a method to display car details


class Car:
    def __init__(self, Brand: str, Model:int):
        self.Brand = Brand
        self.Model = Model
    def print_details(self):
        print(f"Brand: {self.Brand}")
        print(f"Model: {self.Model}")

p1 = Car("Tata", 2024)
p1.print_details()