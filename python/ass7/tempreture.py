#Q8.Create a class Temperature with a Celsius value.Add a method to convert it to Fahrenheit


class Temperature:
    def __init__(self, celcious:float):
        self.celcious= celcious
       

    def print_details(self):
        print(f"farenheit: {self.celcious}")
       

    def calculate_temp(self):
        print(f"temp in farenheight is:{(self.celcious*1.8)+32}")


p1 = Temperature(20)
p1.print_details()
p1.calculate_temp()