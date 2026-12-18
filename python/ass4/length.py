#Q2. Write a program to find the length of a list without using len() function.

def length_of_list():
    list_of_integers=[1,2,3,4,5]
    count=0
    for i in list_of_integers:
        count+=1
    print(f"length of list is {count}")

length_of_list()
