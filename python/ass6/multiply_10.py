#Q3.
#Use map()
#to multiply each element of a list by 10


def fun():
    number1= [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    s=lambda n:n*10
    square_list=list(map(s,number1))
    print(f"number={number1}")
    print(f"multiplication is:{square_list}")

fun()