#Q1.Create a class Personwith attributes: name and age.Create an object and print its details



class person:
    def __init__(self, Name: str, Age: int):
        self.name = Name
        self.age = Age

    def print_details(self):
        print(f"name: {self.name}")
        print(f"age: {self.age}")

p1 = person("rita", 20)
p1.print_details()