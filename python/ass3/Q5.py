num1=int(input("Enter num 1 ="))
print(f"num1={num1}")
num2=int(input("Enter num 2 ="))
print(f"num2={num2}")
num3=int(input("Enter num 3 ="))
print(f"num3={num3}")
def max():
 if(num1>num3):
    print(f"{num1}is greater")
 elif(num2>num3):
    print(f"{num2} is greater")
 else:
    print(f"{num3}is greater")

max()