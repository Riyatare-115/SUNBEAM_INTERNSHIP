#Q5.Use map()
#to find the length of each string in a list of names


def fun():
    number1= ["riya","siya","sima"]
    s=lambda n:len(n)
    square_list=list(map(s,number1))
    print(f"number={number1}")
    print(f"length of string is:{square_list}")

fun()