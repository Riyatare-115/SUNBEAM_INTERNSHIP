# Write a program to find the largest element in a list without using max() function:
def largest_no():
 
     list=[1,2,3,4,5]
     largest=list[0]
     for i in range(0,5,1):
        if largest>list[i]:
         max=largest

        else:
            largest=list[i] 
     print(f"the largest no. is: {largest}")
largest_no()