#Q7. Write a program to count how many odd numbers are present in a list.
def odd():
    list_of_integers={1,2,3,4,5}
    count=0
    for i in ( list_of_integers):
     if (i)%2!=0:        
            count=count+1
    print(f"count of odd number is:{count}")
        
odd()