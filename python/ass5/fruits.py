#5. Create a set of fruits. Add three new fruits and remove two existing fruits.

def fun1():
    f={"mango","banana","appple","orange"}
    print(f"fruits={f}")
    f.add("papaya")
    print(f"fruits={f}")
    f.add("lemon")
    print(f"fruits={f}")
    f.add("dragonfruit")
    print(f"fruits={f}")
    f.remove("papaya",)
    print(f"fruits={f}")

fun1()