#Q4.Create a class Circle with radius.Add a method to calculate the area


class circle:
    def __init__(self, radius:float):
        self.radius= radius
       

    def print_details(self):
        print(f"radius is: {self.radius}")
       

    def calculate_area(self):
        print(f"area of circle is: {3.14*self.radius * self.radius}")


p1 = circle(20)
p1.print_details()
p1.calculate_area()