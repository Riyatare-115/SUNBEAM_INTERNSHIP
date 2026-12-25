#Q7.Use map()
#to convert a list of strings to uppercase


def fun():
    number1= ["riya","siya","sima"]
    s=lambda n:n.upper()
    square_list=list(map(s,number1))
    print(f"number={number1}")
    print(f"list in uppercase:{square_list}")

fun()