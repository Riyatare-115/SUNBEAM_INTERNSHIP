#Q3.Create a class Rectanglewith length and width.Add a method to calculate and return the area



class rectangle:
    def __init__(self, length: float, breadth: float):
        self.length = length
        self.breadth = breadth

    def print_details(self):
        print(f"length is: {self.length}")
        print(f"breadth is: {self.breadth}")

    def calculate_area(self):
        print(f"area of rectangle is: {self.length * self.breadth}")


p1 = rectangle(20, 20)
p1.print_details()
p1.calculate_area()