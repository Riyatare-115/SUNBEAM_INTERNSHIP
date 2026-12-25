#Q9.Use map()
#to calculate the cube of each number in a list
def fun1():
    list1=[1,2,3,4,5]
    add=lambda n:n**3
    ele=list(map(add,list1))
    print(f"list={list1}")
    print(f"cube of numbers are={ele}")
fun1()