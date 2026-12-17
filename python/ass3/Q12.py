num=int(input("Enter side 1 :"))
def factorial(num):
    fact=1
    i=1
    for num in range (1,num+1,1):
     fact*=i
     i+=1
    print(f"factorial={fact}")

factorial(num)
