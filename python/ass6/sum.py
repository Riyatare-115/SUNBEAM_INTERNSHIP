#Given two lists of numbers, use map()
#to create a new list containing the sum of corresponding elements

n=[1,2,3,4,5]
list1=[1,2,3,4,5]
l=lambda n1,n2:n1+n2
s=list(map(l,n,list1))
print(F"n={n},list1={list1}")
print(f"sum is{s}")