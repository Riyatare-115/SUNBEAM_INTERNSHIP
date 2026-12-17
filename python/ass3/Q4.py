
length=int(input("enter length:"))
print(f"length={length}")
breadth=int(input("enter breadth:"))
print(f"breadth={breadth}")
def area():
    print(f"area of rectangle={length * breadth}")
def perimeter():
    print(f"perimeter of rectangle={2*(length + breadth)}")
area()
perimeter()