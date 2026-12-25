#8. Tuple Creation - 

#Create a tuple containing 10 numbers. -
#Display the first and last elements. 
#Display the tuple in reverse order. 
#Find its length.

def fun1():
    tp1=(10,20,30,40,50,60,70,80,90,11)
    n1=tp1[0]
    print(f"1st element is{n1}")
    n2=tp1[9]
    print(f"1st element is{n2}")
    rev=tp1[::-1]
    print(f"reverse no is:{rev}")
    n=len(tp1)
    print(f" length is:{n}")
fun1()