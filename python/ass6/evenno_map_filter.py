#Q18.From a list of numbers, use filter()to select even numbers, then use map()to square them

def fun8():
    numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    even= lambda num : num%2==0
    even_list=list(filter(even,numbers))
    print(f"Even List = {even_list}")

    square = lambda num : num**2
    square_list = list(map(square,even_list))
    print(f"Square of even numbers = {square_list}")
fun8()


print("-"*50)