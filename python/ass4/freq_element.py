#Q10. Write a program to count the frequency of a given element in a list
def freq():
    list=[1,2,3,4,5,1,1,2,3,4,5]
    count=0
    #num=int(input("enter no:"))
    for i in list:
  
     if i==1:
            count+=1
    print(f"frequency of 1 is:{count}")
freq()
