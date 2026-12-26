#Q13.Create a class Address with city and state.Create a class Personthat has an Address object.Display person and address details.

class Address:
    def __init__(self, city, state):
        self.city = city
        self.state = state

    def display_address(self):
        print("City:", self.city)
        print("State:", self.state)


class Person:
    def __init__(self, name, address):
        self.name = name
        self.address = address

    def display_person(self):
        print("Person Name:", self.name)
        self.address.display_address()



a1 = Address("Kolhapur", "Maharashtra")


p1 = Person("Riya", a1)

p1.display_person()