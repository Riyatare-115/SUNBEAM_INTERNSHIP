#Q14.Given a list of strings, use filter()
#to keep only strings with length greater than 4

def fun1():
    list1=["riya","prajkta","arya"]
    num=lambda n:len(n)>4
    ele=list(filter(num,list1))
    print(f"list={list1}")
    print(f"strings with length greater than 4={ele}")
fun1()