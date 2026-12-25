#Q10.Given a list of prices, use map()
 #to apply a 10% discount to each price

def fun1():
    list1=[1,2,3,4,5]
    salary=lambda n:n+(n*(0.10))
    ele=list(map(salary,list1))
    print(f"list={list1}")
    print(f"10% discount to each price={ele}")
fun1()