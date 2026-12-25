#Q15.Use filter()
 #to extract positive numbers from a list
def fun1():
    list1=[1,2,3,4,-1,-2,5]
    num=lambda n:n>0
    ele=list(filter(num,list1))
    print(f"list={list1}")
    print(f"positive no are={ele}")
fun1()