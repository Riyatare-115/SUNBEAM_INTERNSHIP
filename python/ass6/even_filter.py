#Q11.Use filter()
#to create a list of even numbers from a given list

def fun1():
    list1=[1,2,3,4,5]
    even=lambda n:n%2==0
    ele=list(filter(even,list1))
    print(f"list={list1}")
    print(f"cube of numbers are={ele}")
fun1()