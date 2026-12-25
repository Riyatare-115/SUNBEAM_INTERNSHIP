#Q8.Use map()
#to add 5 to every element in a list
def fun1():
    list1=[1,2,3,4,5]
    add=lambda n:n+5
    ele=list(map(add,list1))
    print(f"list={list1}")
    print(f"addition is={ele}")
fun1()

