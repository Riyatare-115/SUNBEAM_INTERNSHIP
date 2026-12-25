#Q4.Given a list of temperatures in Celsius, use map()to convert them to Fahrenheit.
#Formula: F = (C × 9/5) + 32


C=[10,20,30,40]
f=lambda n:n * 9/5+ 32
n=list(map(f,C))
print(f"number={C}")
print(f"farenheit:{n}")