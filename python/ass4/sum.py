#Q3. Write a program to find the sum of all elements in a list.
def sum_of_list():
    list_of_integers=[1,2,3,4,5]
    sum=0
    for i in range(len(list_of_integers)):
        sum+=list_of_integers[i]
    print(f"Sum of list is {sum}")

sum_of_list()