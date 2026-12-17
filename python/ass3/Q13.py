def digit():
    num=int(input("Enter the number :"))
    count=0
    n=num
    while n>0:
        n=(n//10)
        count=count+1

    return count

result=digit()
print(f"Number of digits = {result}")

