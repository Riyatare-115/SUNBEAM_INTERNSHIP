#Q17.Given a list of numbers, use filter()
 #to keep only multiples of 5

def fun1():
    list1=[1,2,3,4,5,10,15,20]
    add=lambda n:n%5==0
    ele=list(filter(add,list1))
    print(f"list={list1}")
    print(f" multiples of 5={ele}")
fun1()