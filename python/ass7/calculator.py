#Create a class Calculatorwith methods:
#add(a, b)
#subtract(a, b)
#multiply(a, b)
#divide(a, b)

class calculator:
    def __init__(self,a:int,b:int):
        self.a=a
        self.b=b
    

    def add(self,a,b):
        print(f"add: {(a+b)}")
      
    def sub(self,a,b):
         print(f"sub: {(a-b)}")
       
    def mult(self,a,b):
       print(f"mult: {(a*b)}")
    def div(self,a,b):
        print(f"div: {(a/b)}")

    
p1 = calculator(10,20)
p1.add(p1.a,p1.b)
p1.sub(p1.a,p1.b)
p1.mult(p1.a,p1.b)
p1.div(p1.a,p1.b)


