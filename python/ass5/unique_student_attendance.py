#4. Unique Student Attendance 
#• Create two sets representing students attending classes on Monday and Tuesday. 
#• Find students who attended both days. 
#• Find students who attended only Monday. 
#• Find students who attended only Tuesday.


def fun1():
    m={"ram","sham","sita","gita"}
    t={"sham","sita","gita","riya"}
    print(f"m={m}")
    print(f"t={t}")
    print(f"students who attended both days={m.intersection(t)}")

    print(f" students who attended only Monday={m.difference(t)}")
    print(f" students who attended only tuesday={t.difference(m)}")
fun1()