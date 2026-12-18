#Write a program to count positive and negative numbers in a list
def count():
    list={1,2,3,-4,-5}
    positive=0
    negative=0
    for i in (list):
        if (i)>0:
            positive+=1
        else:
            negative+=1
    print(f"count of positive numbers is:{positive}")
    print(f"count of negative numbers is:{negative}")
count()