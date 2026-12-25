#Q13.Use filter()
#to extract numbers greater than 50 from a list.


def fun1():
    list1=[1,2,50,65,1,32,5,7,0]
    num=lambda n:n>50
    ele=list(filter(num,list1))
    print(f"list={list1}")
    print(f"number greater than 50={ele}")
fun1()