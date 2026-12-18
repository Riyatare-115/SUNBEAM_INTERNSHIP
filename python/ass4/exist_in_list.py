#Q9. Write a program to check whether a given number exists in a list.
def exist():
    list_of_integers={1,2,3,4,5}
    num=int(input("enter number:"))
    for i in list_of_integers:
        if i == num:
            bool=True
           
        else:     
            bool=False  
    if bool:
        print(f"Number {num} exists in the list")
    else:
        print(f"Number {num} does not exist in the list")
exist()