#Q11.Create a class Engine with attribute power
#  Create a class Car that has an Engine object.Display car and engine details

class engine:
    def __init__(self, power):
        self.power=power

class car(engine):
    def __init__(self,brand,engine):
     super().__init__(engine)
     self.brand=brand
     self.engine=engine
    def print_detais(self):

        print(f"power is:{self.power}")
        print(f"brand is:{self.brand}")
        print(f"engine is:{self.engine}")  
c=engine(20)
c=car("tata",500)
c.print_detais()
