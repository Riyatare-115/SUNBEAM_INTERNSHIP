#Q16.Use filter()
 #to remove empty strings from a list
def fun1():
    list1=["riya","siya","","piya"]
    even=lambda str1:len(str1)>0
    ele=list(filter(even,list1))
    print(f"list={list1}")
    print(f"remove empty strings from a list={ele}")
fun1()