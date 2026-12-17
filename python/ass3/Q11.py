num=int(input("Enter num :"))


def digit(num):
    sum=0
    i=1
    
    for num in range(1,num+1,1): 
     sum=sum+num
     i+=1
    print(f"sum={sum}")
     


digit(num)