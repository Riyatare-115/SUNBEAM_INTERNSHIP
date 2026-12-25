#Use 
#map()
#to convert a list of integers into a list of strings.

def fun():
    number1= [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    s=lambda n:str(n)
    square_list=list(map(s,number1))
    print(f"number={number1}")
    print(f"string is:{square_list}")

fun()